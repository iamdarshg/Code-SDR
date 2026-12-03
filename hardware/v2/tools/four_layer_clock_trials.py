"""Isolated four-layer clock layer migration trials; only saved copies are modified.

Experiments preserve outline, footprint positions, reference-layer roles, through
vias, and trace widths. They are not releases. Native refill/DRC is required.
"""
import argparse, hashlib, json, shutil
from pathlib import Path
import pcbnew as p

EXPECTED='ffb28b7b912e77b0107ced50eed04e60f3d6088302d6970592a4662a4e694150'
TRIALS={
    "ref_in2":{("REF_100M_ADC",p.In1_Cu):p.In2_Cu},
    "ref_bottom":{("REF_100M_ADC",p.In1_Cu):p.B_Cu},
    "adc_in2":{("ADC_CLK",p.B_Cu):p.In2_Cu},
    "both_in2":{("REF_100M_ADC",p.In1_Cu):p.In2_Cu,("ADC_CLK",p.B_Cu):p.In2_Cu},
}
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args()
    sha=hashlib.sha256(a.source.read_bytes()).hexdigest()
    if sha!=EXPECTED:raise SystemExit("Wrong exact source")
    a.out.mkdir(parents=True,exist_ok=False)
    for name, changes in TRIALS.items():
        b=p.LoadBoard(str(a.source))
        if b.GetCopperLayerCount()!=4:raise RuntimeError("Expected four layers")
        count=0
        for item in b.GetTracks():
            if isinstance(item,p.PCB_VIA):continue
            dest=changes.get((str(item.GetNetname()),item.GetLayer()))
            if dest is not None:
                item.SetLayer(dest)
                count+=1
        if not count:raise RuntimeError("No clock segments")
        d=a.out/name;d.mkdir()
        for suffix in ('.kicad_pro','.kicad_dru'):
            f=a.source.with_suffix(suffix)
            shutil.copy2(f,d/f.name)
        p.SaveBoard(str(d/a.source.name),b)
        (d/'mapping.json').write_text(json.dumps(dict(source_sha=sha,track_moves=count,fab_allowed=False),indent=2))
if __name__=='__main__':main()
