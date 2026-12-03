"""Build the Code-SDR PR #71 C6 placement prototype on a copy."""
import argparse, hashlib
from pathlib import Path
import pcbnew as p

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('source', type=Path)
parser.add_argument('output', type=Path)
args = parser.parse_args()
if args.output.resolve() == args.source.resolve() or args.output.exists():
    parser.error("output must be a new file distinct from source")
if hashlib.sha256(args.source.read_bytes()).hexdigest() != "ffb28b7b912e77b0107ced50eed04e60f3d6088302d6970592a4662a4e694150":
    parser.error("source must match the exact PR #71 candidate")
b=p.LoadBoard(str(args.source))
mm=p.FromMM
def xy(a):return tuple(round(p.ToMM(i),5) for i in (a.x,a.y))
def v(q):return p.VECTOR2I(*[mm(x) for x in q])
def pair(t):return frozenset((xy(t.GetStart()),xy(t.GetEnd())))
def tr(net,a,c,w,layer):
 t=p.PCB_TRACK(b);t.SetStart(v(a));t.SetEnd(v(c));t.SetWidth(mm(w));t.SetLayer(layer);t.SetNet(net);b.Add(t)
def via(net,q,diam,drill):
 t=p.PCB_VIA(b);t.SetViaType(p.VIATYPE_THROUGH);t.SetLayerPair(p.F_Cu,p.B_Cu);t.SetPosition(v(q));t.SetWidth(mm(diam));t.SetDrill(mm(drill));t.SetNet(net);b.Add(t)
c=next(f for f in b.GetFootprints() if f.GetReference()=='C6');c.Flip(c.GetPosition(),p.FLIP_DIRECTION_LEFT_RIGHT);c.SetPosition(v((10.8,80.9)))
assert [(x.GetNumber(),x.GetNetname(),xy(x.GetPosition()),x.IsOnLayer(p.B_Cu),x.IsOnLayer(p.F_Cu)) for x in c.Pads()]==[('1','VIN_FUSED',(11.75,80.9),True,False),('2','GND',(9.85,80.9),True,False)]
remove={'GND':[{(7.73,78.26),(7.78,78.31)},{(7.78,78.31),(7.78,78.53)},{(8.13,78.88),(9.7025,78.88)}],'VIN_FUSED':[{(6.1994,78.9039),(6.4394,79.1439)},{(6.4394,79.1439),(6.5194,79.1439)},{(9.33,82.46),(11.96,79.83)}]}
nets={}
for t in list(b.GetTracks()):
 n=t.GetNetname()
 if n not in remove:continue
 nets[n]=t.GetNet()
 if pair(t) in remove[n] or (isinstance(t,p.PCB_VIA) and xy(t.GetPosition()) in {(6.5194,79.1439),(6.5194,81.7839)}) or (t.GetLayer()==p.B_Cu and pair(t)=={(6.5194,79.1439),(6.5194,81.7839)}):b.Remove(t)
 elif n=='VIN_FUSED' and t.GetLayer()==p.F_Cu and pair(t)=={(6.5194,81.7839),(6.5637,81.8379)}:b.Remove(t)
g=nets['GND'];n=nets['VIN_FUSED']
g0=(8.6,78.88);n0=(10.9,80.89)
for a,c_ in [((8.13,78.88),g0),(g0,(9.7025,78.88))]:tr(g,a,c_,.5,p.F_Cu)
for a,c_ in [((9.33,82.46),n0),(n0,(11.96,79.83))]:tr(n,a,c_,.35,p.F_Cu)
via(g,g0,.45,.2);via(n,n0,.45,.2)
for a,c_ in [(g0,(8.6,79.65)),((8.6,79.65),(9.85,80.9))]:tr(g,a,c_,.5,p.B_Cu)
for a,c_ in [(n0,(11.74,80.89)),((11.74,80.89),(11.75,80.9))]:tr(n,a,c_,.35,p.B_Cu)
assert p.SaveBoard(str(args.output),b)
