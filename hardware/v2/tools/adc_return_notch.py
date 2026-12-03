"""Variable-notch ground-return experiments; save only disposable copies."""
import argparse, hashlib, json, math, shutil
from pathlib import Path
import pcbnew as p
from four_layer_adc_return import capsule,EXPECTED

def disk(point,radius):
    poly=p.SHAPE_POLY_SET()
    poly.NewOutline()
    for i in range(24):
        angle=i*math.tau/24
        poly.Append(round(point.x+radius*math.cos(angle)),round(point.y+radius*math.sin(angle)))
    return poly

def layer_trial(path,out):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=EXPECTED:raise ValueError("source changed")
    out.mkdir(parents=True,exist_ok=False)
    b=p.LoadBoard(str(path)); ground=next(z for z in b.Zones() if z.GetLayer()==p.In1_Cu and str(z.GetNetname())=='GND')
    ts=[t for t in b.GetTracks() if type(t) is p.PCB_TRACK and t.GetLayer()==p.B_Cu and str(t.GetNetname())=='ADC_CLK']
    base=p.SHAPE_POLY_SET()
    pts=set()
    for t in ts:
        a,c=t.GetStart(),t.GetEnd()
        base.BooleanAdd(capsule(a,c,p.FromMM(0.625)))
        n=max(1,math.ceil(p.ToMM(t.GetLength())/.95))
        for i in range(n+1):
            f=i/n
            pts.add((round((a.x+f*(c.x-a.x))/100000)*100000,round((a.y+f*(c.y-a.y))/100000)*100000))
    for i,xy in enumerate(sorted(pts)):
        b=p.LoadBoard(str(path))
        ground=next(z for z in b.Zones() if z.GetLayer()==p.In1_Cu and str(z.GetNetname())=="GND")
        poly=p.SHAPE_POLY_SET(base)
        poly.BooleanSubtract(disk(p.VECTOR2I(*xy),p.FromMM(1.15)))
        z=p.ZONE(b);z.CopyFrom(ground);z.SetLayer(p.In2_Cu);z.SetAssignedPriority(3)
        z.SetPadConnection(p.ZONE_CONNECTION_FULL)
        z.SetOutline(poly);b.Add(z)
        d=out/f'{i:02d}';d.mkdir()
        (d/'mapping.json').write_text(json.dumps(dict(notch_mm=list(p.ToMM(p.VECTOR2I(*xy))),radius_mm=1.15,fab_allowed=False)))
        for suff in ('.kicad_pro','.kicad_dru'):shutil.copy2(path.with_suffix(suff),d/path.with_suffix(suff).name)
        p.SaveBoard(str(d/path.name),b)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();layer_trial(a.source,a.out)
