"""Join isolated In2 clock ground to an existing PTH tie; no new drills or tracks."""
import argparse,hashlib,json,math,shutil
from pathlib import Path
import pcbnew as p
from four_layer_adc_return import capsule

def xy(v):return tuple(p.ToMM(v))
def v2(x,y):return p.VECTOR2I(p.FromMM(x),p.FromMM(y))
def select(b):
 g={z.GetLayer():z.GetFilledPolysList(z.GetLayer()) for z in b.Zones()
    if str(z.GetNetname())=='GND' and z.GetLayer() in (p.In1_Cu,p.In2_Cu)}
 ref,local=g[p.In1_Cu],g[p.In2_Cu]
 largest=max(range(ref.OutlineCount()),key=lambda i:abs(ref.COutline(i).Area()))
 vs=[v.GetPosition() for v in b.GetTracks() if isinstance(v,p.PCB_VIA) and str(v.GetNetname())=='GND'
     and v.TopLayer()==p.F_Cu and v.BottomLayer()==p.B_Cu and ref.Contains(v.GetPosition(),largest)]
 targets=[i for i in range(local.OutlineCount()) if not any(local.Contains(v,i) for v in vs)]
 # Prioritize the one target with largest projected impact, not tiny fragments.
 i=max(targets,key=lambda idx:abs(local.COutline(idx).Area()))
 bb=local.COutline(i).BBox();(x,y)=xy(bb.GetOrigin());w,h=xy(bb.GetSize())
 es=[v for v in vs if x-4<xy(v)[0]<x+w+4 and y-4<xy(v)[1]<y+h+4]
 options=[]
 for v in es:
  for xx in range(math.ceil(x*10),math.floor((x+w)*10)+1):
   for yy in range(math.ceil(y*10),math.floor((y+h)*10)+1):
    p0=v2(xx/10,yy/10)
    if not local.Contains(p0,i):continue
    d=math.dist(xy(v),xy(p0))
    if d <= 3.15:options.append((d,xy(v),xy(p0)))
 options.sort()
 picked=[]
 for d,v,p0 in options:
  if any(o==v and math.dist(p0,s)<.75 for _,o,s in picked):continue
  picked.append((d,v,p0))
  if len(picked)==12:break
 return picked

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('board',type=Path);ap.add_argument('out',type=Path);ap.add_argument('--sha',required=True)
 a=ap.parse_args()
 if hashlib.sha256(a.board.read_bytes()).hexdigest()!=a.sha:raise ValueError("exact candidate changed")
 b=p.LoadBoard(str(a.board)); picks=select(b)
 a.out.mkdir(parents=True,exist_ok=False)
 (a.out/'locations.json').write_text(json.dumps(picks,indent=2))
 for i,(dist,via,zone) in enumerate(picks):
  b=p.LoadBoard(str(a.board))
  g=next(z for z in b.Zones() if z.GetLayer()==p.In2_Cu and str(z.GetNetname())=='GND')
  shape=p.SHAPE_POLY_SET(g.Outline())
  shape.BooleanAdd(capsule(v2(*via),v2(*zone),p.FromMM(.33)))
  g.SetOutline(shape)
  d=a.out/f'{i:02d}';d.mkdir()
  for s in ('.kicad_pro','.kicad_dru'):shutil.copy2(a.board.with_suffix(s),d/a.board.with_suffix(s).name)
  p.SaveBoard(str(d/a.board.name),b)
  (d/'mapping.json').write_text(json.dumps(dict(existing_via_mm=via,island_mm=zone,fab_allowed=False),indent=2))
if __name__=='__main__': main()
