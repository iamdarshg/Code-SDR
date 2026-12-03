"""Run independent two-net controlled route experiments. No board exports or mutations."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess

PAIRS = ("IF_HIGH", "IF_LOW", "LO2", "LO_LOW", "ADF_LO2", "LT_IN",
         "IF2", "IF2_F1", "IF2_F2", "IF2_F3", "IF2_F4", "IF2_LPF",
         "AD8351_IN", "AD8351_OUT", "ADC_VIN")

def build(b, stem):
    suffix = "_RAW" if stem == "ADF_LO2" else ""
    by_name = {n["name"]: n for n in b["nets"]}
    names = [stem + "_" + leg + suffix for leg in ("P", "N")]
    if any(n not in by_name for n in names):
        return None, "unknown nets"
    p, n = [by_name[name] for name in names]
    if any(len(leg["terminals"]) != 2 or any(t["layer"] != 0 for t in leg["terminals"]) for leg in (p, n)):
        return None, "not a two-terminal front pair"
    pair_ids = {p["id"], n["id"]}
    fixed_traces = [t for t in b["traces"] if t["layer"] == 0 and t["net"] not in pair_ids]
    nets = [dict(x, terminals=x["terminals"] if x["id"] in pair_ids else []) for x in b["nets"]]
    nid = max(x["id"] for x in nets) + 1
    tid = max(t["id"] for x in b["nets"] for t in x["terminals"]) + 1

    def obstacle(name, terminal):
        nonlocal nid
        nets.append({"id": nid, "name": name + str(nid), "terminals": [terminal]})
        nid += 1

    for net in b["nets"]:
        if net["id"] not in pair_ids:
            for t in net["terminals"]:
                if t["layer"] == 0:
                    obstacle("PAD_", t)
    for via in b["vias"]:
        if via["net"] not in pair_ids and via["top_layer"] <= 0 <= via["bottom_layer"]:
            obstacle("VIA_", {"id": tid, "layer": 0, "x_mm": via["x_mm"], "y_mm": via["y_mm"],
                "pad_w_mm": via["outer_mm"], "pad_h_mm": via["outer_mm"], "shape": "circle"})
            tid += 1
    # README/source rules are separate. These are conservative search parameters,
    # not a new production constraint or impedance calculation.
    return dict(b, layers=[b["layers"][0]], nets=nets, traces=fixed_traces, vias=[], planes=[],
        defaults=dict(b["defaults"], clearance_mm=.15, trace_width_mm=.20),
        diffpairs=[{"id":1,"name":stem,"p":p["id"],"n":n["id"],"gap_mm":.20,
                    "gap_tol_mm":.05,"width_mm":.20,"max_skew_mm":.25,
                    "via_policy":"paired","layers":[0]}]), None

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("board",type=Path); p.add_argument("router",type=Path); p.add_argument("out",type=Path)
    p.add_argument("--jobs", type=int, default=4)
    a = p.parse_args(); a.out.mkdir(exist_ok=True,parents=True)
    raw=a.board.read_bytes(); b=json.loads(raw)

    def one(stem):
        scene, why = build(b,stem)
        if scene is None:
            return {"pair":stem,"status":"NOT_APPLICABLE","reason":why}
        d=a.out/stem;d.mkdir(exist_ok=True)
        input=d/"scene.json"; report=d/"router.json"
        input.write_text(json.dumps(scene,separators=(",",":")))
        try:
            with (d/"router.log").open("w") as log:
                run=subprocess.run([str(a.router.resolve()),"route",str(input),"--threads","1","--timeout","22",
                    "--max-search-nodes","90000","--route-k","6","--max-epochs","1",
                    "--no-board-echo","--report",str(report)],stdout=log,stderr=subprocess.STDOUT,timeout=34)
            if not report.is_file():
                return {"pair":stem,"status":"NO_REPORT","exit":run.returncode}
            obj=json.loads(report.read_text())
            results=obj.get("diffpairs",obj.get("diffpair_results",obj.get("pairs",[])))
            return {"pair":stem,"status":"REPORTED","exit":run.returncode,"result_keys":list(obj),"pairs":results}
        except subprocess.TimeoutExpired:
            return {"pair":stem,"status":"PROCESS_TIMEOUT"}

    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        rows=list(ex.map(one,PAIRS))
    (a.out/"summary.json").write_text(json.dumps({"source_sha256":hashlib.sha256(raw).hexdigest(),
        "limits":"Front-only scratch view. Existing foreign front tracks/pads/vias retained. Planes omitted; global router violations not acceptance. No KiCad integration.", "results":rows},indent=2)+"\n")
    print(Counter(row["status"] for row in rows))
if __name__=="__main__":
    main()
