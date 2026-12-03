"""Create a KiCad 9-format UNFILLED four-layer clock-return layout study.

Does not alter existing PCB bytes (except preceding the final root delimiter).
Requires EXACT #71 source and a new output directory. Refill and validate on
the target KiCad version before inspecting the experimental ground geometry.
"""
import argparse,hashlib,json,re,shutil,uuid
from pathlib import Path

EXPECTED='ffb28b7b912e77b0107ced50eed04e60f3d6088302d6970592a4662a4e694150'

def build(raw,plan):
    if hashlib.sha256(raw).hexdigest()!=EXPECTED or plan['source_sha256']!=EXPECTED:
        raise ValueError("wrong exact input")
    if plan['release'] or [z['layer'] for z in plan['zones']]!=['F.Cu','In2.Cu']:
        raise ValueError("unexpected zone plan")
    s=raw.decode("utf-8")
    if not s.rstrip().endswith(')') or not re.search(r'\(version 20241229\)',s[:150]):
        raise ValueError("expected KiCad 9 board")
    start=s.rstrip()[:-1]
    for z in plan['zones']:
        if str(uuid.UUID(z['uuid']))!=z['uuid'] or z['uuid'] in s or z['net']!=71 or z['priority']!=3:
            raise ValueError("unsafe zone metadata")
        points=z["outline_nm"]
        if not 3<=len(points)<2000 or any(
            len(pt)!=2 or any(type(d) is not int or not -1000000<=d<=102000000 for d in pt)
            for pt in points):
            raise ValueError("unsafe coordinate set")
        block= ("\t(zone\n\t\t(net 71)\n\t\t(net_name \"GND\")\n"
                f"\t\t(layer \"{z['layer']}\")\n\t\t(uuid \"{z['uuid']}\")\n"
                "\t\t(hatch edge 0.5)\n\t\t(priority 3)\n\t\t(connect_pads yes (clearance 0.15))\n"
                "\t\t(min_thickness 0.12)\n\t\t(filled_areas_thickness no)\n"
                "\t\t(fill yes (thermal_gap 0.5) (thermal_bridge_width 0.5))\n\t\t(polygon (pts\n")
        block += "".join(f"\t\t\t(xy {x/1e6:.6f} {y/1e6:.6f})\n" for x,y in points)
        start += block+"\t\t))\n\t)\n"
    return (start+")\n").encode("utf-8")

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path);ap.add_argument('plan',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args()
    out=build(a.source.read_bytes(),json.loads(a.plan.read_text()))
    a.out.mkdir(parents=True,exist_ok=False)
    for ext in ('.kicad_pro','.kicad_dru','.kicad_sch'):
        f=a.source.with_suffix(ext)
        if f.exists():shutil.copy2(f,a.out/f.name)
    for rel in ('fp-lib-table','sym-lib-table','CodeSDR.kicad_sym'):
        f=a.source.parent/rel
        if f.is_file():shutil.copy2(f,a.out/rel)
    for rel in ('sheets','CodeSDR.pretty'):
        folder=a.source.parent/rel
        if folder.is_dir():shutil.copytree(folder,a.out/rel)
    (a.out/a.source.name).write_bytes(out)
    print("UNFILLED EXPERIMENT ONLY",hashlib.sha256(out).hexdigest())
if __name__=='__main__':main()
