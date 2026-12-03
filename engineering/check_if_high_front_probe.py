import argparse
import hashlib
import json
from pathlib import Path
arg=argparse.ArgumentParser(description='Build the exact IF_HIGH front-layer scratch view')
arg.add_argument('imported_board',type=Path)
arg.add_argument('output',type=Path)
ns=arg.parse_args()
raw=ns.imported_board.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='84e814d0f6d4c4e9feb2f6a352a72c52858ff35fbb09c3bf199d1dc815e97c28', 'Use the exact native import of PR #71 from Copperline 5027616'
b=json.loads(raw)
keep={94,95}
used={n['id']:n for n in b['nets']}
assert used[94]['name']=='IF_HIGH_N' and used[95]['name']=='IF_HIGH_P'
# Scratch routing view. All unrelated F.Cu pad/trace geometry remains. Treat
# unrelated pads as singleton obstacles so this run cannot route other nets.
# Only front copper is eligible. Real zone fills remain in the native PCB and
# MUST be regenerated and examined if a native candidate is ever built.
unt=[dict(n,terminals=n['terminals'] if n['id'] in keep else []) for n in b['nets']]
next_net=max(used)+1
def obs(t,name):
    global next_net
    unt.append({'id':next_net,'name':name+'_'+str(next_net),'terminals':[t]})
    next_net+=1
for n in b['nets']:
    if n['id'] not in keep:
        for t in n['terminals']:
            if t.get('layer')==0:
                obs(t,'FIXED_PAD')
tid=10000
for v in b['vias']:
    if v['net'] in keep or v['top_layer']>0:continue
    obs({'id':tid,'layer':0,'x_mm':v['x_mm'],'y_mm':v['y_mm'],'pad_w_mm':v['outer_mm'],'pad_h_mm':v['outer_mm'],'shape':'circle'},'FIXED_VIA')
    tid+=1
b['nets']=unt
b['layers']=[b['layers'][0]]
b['traces']=[x for x in b['traces'] if x['layer']==0 and x['net'] not in keep]
b['vias']=[]
b['planes']=[]
b['defaults']['clearance_mm']=0.15
b['defaults']['trace_width_mm']=0.20
b['diffpairs']=[{'id':1,'name':'IF_HIGH','p':95,'n':94,'gap_mm':0.20,'gap_tol_mm':0.05,'width_mm':0.20,'max_skew_mm':0.75,'via_policy':'paired','layers':[0]}]
ns.output.write_text(json.dumps(b))
print('Only two true routed nets; F.Cu obstacles',len(b['traces']),len(unt)-len(used))
