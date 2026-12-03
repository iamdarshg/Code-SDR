"""Front-only clock repair experiment preserving other existing front-side copper.
Result is a scratch routing scene, NEVER an assembly candidate until native DRC/refill.
"""
import argparse,copy,json
from pathlib import Path

def build(b, names, width=.18):
    if b["layers"][0]["name"] != "F.Cu":raise ValueError("Unexpected layer order")
    keep={n["id"] for n in b["nets"] if n["name"] in names}
    if len(keep)!=len(names):raise ValueError("Some requested nets are missing")
    tracks=[x for x in b["traces"] if x["net"] not in keep and x["layer"]==0]
    nets=[]; nxt=max(x['id'] for x in b['nets'])+1
    tid=max(p['id'] for n in b['nets'] for p in n['terminals'])+1
    for net in b['nets']:
        if net['id'] in keep:
            if any(t['layer']!=0 for t in net['terminals']):raise ValueError("Unknown side")
            nets.append(dict(net,**{'class':'CLOCK_SCREEN'}))
        else:
            nets.append(dict(net,terminals=[]))
            for p in net['terminals']:
                if p['layer']==0:
                    nets.append(dict(id=nxt,name='FIXED_PAD_'+str(nxt),terminals=[p]))
                    nxt+=1
    for v in b['vias']:
        if v['net'] not in keep and v['top_layer'] <= 0 <= v['bottom_layer']:
            nets.append(dict(id=nxt,name='FIXED_VIA_'+str(nxt),terminals=[dict(id=tid,layer=0,
                x_mm=v['x_mm'],y_mm=v['y_mm'],pad_w_mm=v['outer_mm'],pad_h_mm=v['outer_mm'],shape='circle')]))
            tid+=1;nxt+=1
    return dict(b,layers=b['layers'][:1],traces=tracks,nets=nets,planes=[],vias=[],
                defaults=dict(b['defaults'],trace_width_mm=width,clearance_mm=.15))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path);p.add_argument('nets',nargs='+')
    a=p.parse_args()
    b=build(json.loads(a.source.read_text()),a.nets)
    a.output.write_text(json.dumps(b,separators=(',',':')))
