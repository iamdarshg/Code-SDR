"""Add local opposite-face ground return for REF_100M_ADC without moving tracks."""
import argparse,hashlib,json,shutil
from pathlib import Path
import pcbnew as p
from four_layer_adc_return import capsule

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('board',type=Path);a.add_argument('out',type=Path);a.add_argument('--expected',required=True)
    v=a.parse_args()
    if hashlib.sha256(v.board.read_bytes()).hexdigest()!=v.expected:raise ValueError("source hash changed")
    v.out.mkdir(parents=True,exist_ok=False)
    for w in (0.9,1.35,1.8,2.5):
        b=p.LoadBoard(str(v.board));assert b.GetCopperLayerCount()==4
        ts=[t for t in b.GetTracks() if type(t) is p.PCB_TRACK and t.GetLayer()==p.In1_Cu and str(t.GetNetname())=='REF_100M_ADC']
        assert abs(sum(p.ToMM(t.GetLength()) for t in ts)-82.066)<.05
        poly=p.SHAPE_POLY_SET()
        for t in ts:poly.BooleanAdd(capsule(t.GetStart(),t.GetEnd(),p.FromMM(w/2)))
        old=next(z for z in b.Zones() if str(z.GetNetname())=='GND' and z.GetLayer()==p.In1_Cu)
        new=p.ZONE(b);new.CopyFrom(old);new.SetLayer(p.F_Cu);new.SetAssignedPriority(3)
        new.SetOutline(poly);new.SetPadConnection(p.ZONE_CONNECTION_FULL)
        assert new.m_Uuid.AsString()!=old.m_Uuid.AsString()
        b.Add(new)
        d=v.out/str(w);d.mkdir()
        for suff in ('.kicad_pro','.kicad_dru'):
            f=v.board.with_suffix(suff);shutil.copy2(f,d/f.name)
        p.SaveBoard(str(d/v.board.name),b)
        (d/'mapping.json').write_text(json.dumps(dict(source_sha=v.expected,nominal_width_mm=w,fab_allowed=False)))
if __name__=='__main__':main()
