"""Four-layer trial: batch a local In2 ground-return corridor beside ADC_CLK.
Only trial directories are modified. Native DRC + power plane/return checks required.
"""
import argparse, hashlib, json, math, shutil
from pathlib import Path
import pcbnew as p

EXPECTED='ffb28b7b912e77b0107ced50eed04e60f3d6088302d6970592a4662a4e694150'
def capsule(a,z,r):
    direction=math.atan2(z.y-a.y,z.x-a.x)
    poly=p.SHAPE_POLY_SET()
    poly.NewOutline()
    for pt,start in [(z,direction-math.pi/2),(a,direction+math.pi/2)]:
        for n in range(9):
            theta=start+math.pi*n/8
            poly.Append(round(pt.x+r*math.cos(theta)),round(pt.y+r*math.sin(theta)))
    return poly

def main():
    x=argparse.ArgumentParser(description=__doc__)
    x.add_argument('board',type=Path);x.add_argument('out',type=Path)
    a=x.parse_args()
    sha=hashlib.sha256(a.board.read_bytes()).hexdigest()
    if sha!=EXPECTED:raise SystemExit("Wrong exact board")
    a.out.mkdir(parents=True,exist_ok=False)
    for width in (0.65,0.9,1.25,1.6,2.0):
        b=p.LoadBoard(str(a.board))
        if b.GetCopperLayerCount()!=4:raise ValueError("Expected original four layers")
        ts=[t for t in b.GetTracks() if type(t) is p.PCB_TRACK and t.GetLayer()==p.B_Cu and str(t.GetNetname())=='ADC_CLK']
        g=next(z for z in b.Zones() if z.GetLayer()==p.In1_Cu and str(z.GetNetname())=='GND')
        if abs(sum(p.ToMM(t.GetLength()) for t in ts)-30.852635)>0.05:
            raise RuntimeError("Unexpected length")
        poly=p.SHAPE_POLY_SET()
        for t in ts:
            polygon=capsule(t.GetStart(),t.GetEnd(),p.FromMM(width/2))
            poly.BooleanAdd(polygon)
        if not poly.OutlineCount():raise RuntimeError("Unexpected empty corridor")
        new=p.ZONE(b);new.CopyFrom(g)
        if new.m_Uuid.AsString()==g.m_Uuid.AsString():raise RuntimeError("Duplicate zone UUID")
        new.SetLayer(p.In2_Cu)
        new.SetAssignedPriority(3)
        new.SetOutline(poly)
        new.SetPadConnection(p.ZONE_CONNECTION_FULL)
        b.Add(new)
        stitches=sum(
            isinstance(v,p.PCB_VIA) and str(v.GetNetname())=='GND' and poly.Contains(v.GetPosition())
            for v in b.GetTracks())
        d=a.out/str(width);d.mkdir()
        for suffix in ('.kicad_pro','.kicad_dru'):
            f=a.board.with_suffix(suffix);shutil.copy2(f,d/f.name)
        p.SaveBoard(str(d/a.board.name),b)
        (d/'mapping.json').write_text(json.dumps(dict(source_sha=sha,nominal_corridor_width_mm=width,
            outlines=poly.OutlineCount(),existing_ground_vias_under_outline=stitches,fab_allowed=False),indent=2))
if __name__=='__main__':main()
