"""Rank native isolated ADC-return candidates using geometrical adjacent-GND evidence."""
import argparse,collections,hashlib,json,math
from pathlib import Path
import pcbnew as p

def native(path):
    b=p.LoadBoard(str(path))
    if b.GetCopperLayerCount()!=4:raise ValueError("expected four layers")
    gp={z.GetLayer():z.GetFilledPolysList(z.GetLayer()) for z in b.Zones() if str(z.GetNetname())=='GND'}
    if p.In1_Cu not in gp:raise ValueError("no In1 ground")
    q=gp.get(p.In2_Cu)
    t0=0.;cov=0.;tied_cov=0.;gap_by=[]
    vs=[v for v in b.GetTracks() if isinstance(v,p.PCB_VIA) and str(v.GetNetname())=='GND' and
        v.TopLayer()==p.F_Cu and v.BottomLayer()==p.B_Cu and gp[p.In1_Cu].Contains(v.GetPosition())]
    tied=[] if q is None else [j for j in range(q.OutlineCount()) if any(q.Contains(v.GetPosition(),j) for v in vs)]
    for t in b.GetTracks():
        if type(t) is not p.PCB_TRACK or str(t.GetNetname())!='ADC_CLK' or t.GetLayer()!=p.B_Cu:continue
        a,c=t.GetStart(),t.GetEnd();le=p.ToMM(t.GetLength());t0+=le;n=max(1,math.ceil(le/.10))
        for j in range(n):
            g=(j+.5)/n;xy=p.VECTOR2I(round(a.x+(c.x-a.x)*g),round(a.y+(c.y-a.y)*g))
            if q is not None and q.Contains(xy):cov+=le/n
            if q is not None and any(q.Contains(xy,k) for k in tied):tied_cov+=le/n
            else:gap_by.append((p.ToMM(xy.x),p.ToMM(xy.y)))
    area={str(z.GetNetname()):z.GetFilledPolysList(p.In2_Cu).Area()/1e12 for z in b.Zones() if z.GetLayer()==p.In2_Cu}
    return dict(sha=hashlib.sha256(path.read_bytes()).hexdigest(),
                bottom_length=t0,projection_ground=cov,projection_directly_stitched=tied_cov,
                ground_islands=0 if q is None else q.OutlineCount(),directly_stitched_islands=len(tied),
                layer2_fill_area_mm2=area,unverified_ground_sample_count=len(gap_by),
                externally_visible_net_state="geometry only; no distributed return or rail power simulation")

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('baseline',type=Path);ap.add_argument('trials',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args(); rows=[]
    for f in a.trials.glob('*/drc.json'):
        x=json.loads(f.read_text());err=sum(z['severity']=='error' for z in x['violations'])
        if err or x['unconnected_items']:continue
        board=f.parent/a.baseline.name
        rows.append(dict(trial=f.parent.name,**json.loads((f.parent/'mapping.json').read_text()),**native(board)))
    rows.sort(key=lambda row:(-row['projection_directly_stitched'],-row['projection_ground'],row['trial']))
    a.out.write_text(json.dumps(dict(baseline=native(a.baseline),passing=rows),indent=2)+"\n")
    for i in rows[:5]:
        print(i['trial'],round(i['projection_directly_stitched'],3),round(i['projection_ground'],3),i['ground_islands'],i['directly_stitched_islands'],i.get('notch_mm',i.get('existing_via_mm')))
if __name__=='__main__':main()
