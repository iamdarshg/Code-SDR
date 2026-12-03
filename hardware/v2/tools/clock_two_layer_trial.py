"""Four-layer clock reroute scratch scene, using F and In2 without cutting In1 GND."""
import argparse,json
from pathlib import Path

def scene(b,names,width):
    remap={0:0,2:1}
    assert [b['layers'][i]['name'] for i in remap]==['F.Cu','In2.Cu']
    keep={n['id'] for n in b['nets'] if n['name'] in names}
    if len(keep)!=len(names):raise ValueError("selected net missing")
    nets=[]; nid=max(n['id'] for n in b['nets'])+1
    tid=max(p['id'] for n in b['nets'] for p in n['terminals'])+1
    def obs(label,t):
        nonlocal nid
        nets.append(dict(id=nid,name=label+str(nid),terminals=[t]))
        nid+=1
    for n in b['nets']:
        if n['id'] in keep:
            if any(t['layer']!=0 for t in n['terminals']):raise ValueError("unexpected terminal")
            nets.append(dict(n))
        else:
            nets.append(dict(n,terminals=[]))
            for t in n['terminals']:
                if t['layer'] in remap:obs('FIXED_PAD_',dict(t,layer=remap[t['layer']]))
    for v in b['vias']:
        if v['net'] in keep:continue
        for real,new in remap.items():
            if not v['top_layer']<=real<=v['bottom_layer']:continue
            obs('FIXED_VIA_',dict(id=tid,layer=new,x_mm=v['x_mm'],y_mm=v['y_mm'],
                pad_w_mm=v['outer_mm'],pad_h_mm=v['outer_mm'],shape='circle'))
            tid+=1
    tracks=[dict(t,layer=remap[t['layer']]) for t in b['traces'] if t['net'] not in keep and t['layer'] in remap]
    return dict(b,layers=[dict(b['layers'][l],id=n) for l,n in remap.items()],nets=nets,traces=tracks,
                vias=[],planes=[],defaults=dict(b['defaults'],clearance_mm=.15,trace_width_mm=width))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path);p.add_argument('nets',nargs='+')
    p.add_argument('--width',type=float,default=.18)
    a=p.parse_args()
    a.output.write_text(json.dumps(scene(json.loads(a.source.read_text()),a.nets,a.width),separators=(',',':')))
