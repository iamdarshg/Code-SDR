"""Native four-layer ADC clock two-net path extraction and timing sensitivity.
Model is lossless small-signal; no claim about IBIS edge/jitter/EMI."""
import argparse, hashlib, heapq, json, math
from collections import defaultdict
from pathlib import Path
import numpy as np
import pcbnew as p

NODES=(('U42','3'),('R31','1'),('R31','2'),('U20','D9'),('U21','2'))

def key(l,v): return (int(l),int(v.x),int(v.y))

def path(adj,start,end):
    d={start:0.}; prior={}
    q=[(0.,start)]
    while q:
        cost,v=heapq.heappop(q)
        if cost>d[v]+1e-10: continue
        if v==end: break
        for to,info in adj[v]:
            to_cost=cost+info['mm']+(.25 if info['kind']=='via' else 0)
            if to_cost < d.get(to,math.inf)-1e-10:
                d[to]=to_cost;prior[to]=(v,info);heapq.heappush(q,(to_cost,to))
    if end not in d: raise ValueError(f"Native endpoint graph has no route {start} -> {end}")
    edges=[]
    cur=end
    while cur!=start:
        from_,info=prior[cur];edges.append(dict(info,a=from_,b=cur));cur=from_
    return list(reversed(edges))

def extract(f):
    b=p.LoadBoard(str(f))
    assert b.GetCopperLayerCount()==4
    ly=[p.F_Cu,p.In1_Cu,p.In2_Cu,p.B_Cu]
    ground=defaultdict(list)
    for z in b.Zones():
        if str(z.GetNetname())=='GND':
            for l in z.GetLayerSet().Seq():ground[l].append(z.GetFilledPolysList(l))
    # Adjacent GND projection chooses the physically nearest configured
    # candidate ground face, not another plane across several dielectrics.
    adjacent={p.F_Cu:p.In1_Cu,p.In1_Cu:p.F_Cu,p.In2_Cu:p.In1_Cu,p.B_Cu:p.In2_Cu}
    graphs=defaultdict(lambda:defaultdict(list))
    through=[]
    radii={}
    def add(net,a,c,info):
        graphs[net][a].append((c,info));graphs[net][c].append((a,info))
    for t in b.GetTracks():
        net=str(t.GetNetname())
        if net not in ('REF_100M_ADC','ADC_CLK'):continue
        if isinstance(t,p.PCB_VIA):
            through.append((net,t))
            if (t.TopLayer(),t.BottomLayer()) != (ly[0],ly[-1]):
                raise ValueError('unexpected via stack')
            # Preserve transition layer identity without assigning a
            # calibrated via inductance or zero physical time in model.
            for n,l in enumerate(ly):
                for m in range(n+1,len(ly)):
                    mm=([0,.165,1.4,1.565][m]-[0,.165,1.4,1.565][n])
                    add(net,key(l,t.GetPosition()),key(ly[m],t.GetPosition()),dict(kind='via',mm=mm,ground_fraction=0))
            continue
        if isinstance(t,p.PCB_ARC):raise ValueError('unexpected arc in clock routes')
        l=t.GetLayer();a,c=t.GetStart(),t.GetEnd();mm=p.ToMM(t.GetLength())
        if mm<=1e-6: continue
        g=ground[adjacent[l]];count=max(1,math.ceil(mm/.1));covers=0
        for i in range(count):
            s=(i+.5)/count;point=p.VECTOR2I(round(a.x+(c.x-a.x)*s),round(a.y+(c.y-a.y)*s))
            covers+=any(q.Contains(point) for q in g)
        for point in (a,c):
            tag=(net,key(l,point))
            radii[tag]=max(radii.get(tag,0),t.GetWidth()/2)
        add(net,key(l,a),key(l,c),dict(kind='trace',mm=mm,width_mm=p.ToMM(t.GetWidth()),layer=str(b.GetLayerName(l)),
            ground_fraction=covers/count))
    for net,via in through:
        v=via.GetPosition()
        for layer in ly:
            k=key(layer,v)
            for e in list(graphs[net]):
                if e[0]!=k[0] or e==k or (net,e) not in radii:continue
                d=math.hypot(e[1]-k[1],e[2]-k[2])
                if d<=via.GetWidth(layer)/2+radii[(net,e)]:
                    add(net,k,e,dict(kind='pad',mm=p.ToMM(int(d)),ground_fraction=1))
    ends={}
    for ref,pin in NODES:
        f0=b.FindFootprintByReference(ref); pad=f0.FindPadByNumber(pin)
        net=str(pad.GetNetname()); k=key(f0.GetLayer(),pad.GetPosition()); graph=graphs[net]
        # Pads can join multiple on-layer segments not ending at exact center.
        for e in list(graph):
            if e[0]==k[0] and e != k:
                v=p.VECTOR2I(e[1],e[2])
                if pad.HitTest(v):
                    add(net,k,e,dict(kind='pad',mm=p.ToMM((v-pad.GetPosition()).EuclideanNorm()),ground_fraction=1))
        ends[(ref,pin)]=k
    ref=path(graphs['REF_100M_ADC'],ends[('U42','3')],ends[('R31','1')])
    u20=path(graphs['ADC_CLK'],ends[('R31','2')],ends[('U20','D9')])
    u21=path(graphs['ADC_CLK'],ends[('R31','2')],ends[('U21','2')])
    n=0
    for a,c in zip(u20,u21):
        if (a['a'],a['b'])!=(c['a'],c['b']): break
        n+=1
    limbs={'ref':ref,'trunk':u20[:n],'fpga':u20[n:],'adc':u21[n:]}
    return limbs

def solve(limbs,f,rout,c_ad,c_fpga,z_covered,z_uncovered,velocity):
    # Nodal admittance formulation; each line element keeps its known length.
    # A segment with part projection is partitioned uniformly for a bounded
    # sensitivity (not the real order of discontinuities or extracted Z0).
    nodes=['source','ref_in','ref_out','junction','fpga','adc']; matrix=np.zeros((6,6),complex)
    rhs=np.zeros(6,dtype=complex);matrix[0,0]=1/rout;rhs[0]=1/rout
    def q(i,j,a,b,c,d):
        matrix[i,i]+=a;matrix[i,j]+=b;matrix[j,i]+=c;matrix[j,j]+=d
    rr=1/33.;q(1,2,rr,-rr,-rr,rr)
    for limb,ni,nj in [('ref',0,1),('trunk',2,3),('fpga',3,4),('adc',3,5)]:
        m=np.eye(2,dtype=complex)
        for e in limbs[limb]:
            if not e['mm']:continue
            if e['kind']=='via':
                # Lossless assumed via series inductance per mil scenario.
                # Exact launch/reference transfer is not included in this model.
                n=2*math.pi*f*e['mm']*0.6e-9
                m=m@np.array([[1,1j*n],[0,1]])
            else:
                for frac,z in ((e['ground_fraction'],z_covered),(1-e['ground_fraction'],z_uncovered)):
                    length=e['mm']*frac
                    if length<1e-7:continue
                    x=2*math.pi*f*length/velocity
                    co=math.cos(x);si=math.sin(x);m=m@np.array([[co,1j*z*si],[1j/z*si,co]])
        A,B,C,D=m.ravel()
        if abs(B)<1e-10: # zero-length branch in topology
            B=complex(1e-10)
        q(ni,nj,D/B,(B*C-A*D)/B,-1/B,A/B)
    matrix[4,4]+=2j*math.pi*f*c_fpga;matrix[5,5]+=2j*math.pi*f*c_ad
    vs=np.linalg.solve(matrix,rhs)
    return dict(fpga=vs[4],adc=vs[5])

def summary(f):
    limbs=extract(f)
    rows={}
    for name,lr in limbs.items():
        rows[name]=dict(traces_mm=sum(e['mm'] for e in lr if e['kind']=='trace'),
             trace_adjacent_ground_mm=sum(e['mm']*e['ground_fraction'] for e in lr if e['kind']=='trace'),
             vias=sum(e['kind']=='via' for e in lr))
    scenarios={}
    for rz in (35,45,55):
        for cap in (2,6):
            for f0 in (100e6,300e6,500e6,900e6):
                rs=solve(limbs,f0,rz,cap*1e-12,cap*1e-12,50.,90.,165e9)
                scenarios[str((rz,cap,int(f0/1e6)))]={
                    k:dict(gain_db=20*math.log10(abs(v)),phase_deg=math.degrees(np.angle(v))) for k,v in rs.items()}
    return dict(board_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),paths=rows,stress=scenarios,
                limits=['50/90 ohm path segments, arbitrary bounded stress scenario, not measured or solved cross-sections.',
                        '0.6 nH/mm via parasitic, 165 mm/ns assumed propagation, 2/6 pF load sensitivity and 35/45/55 ohm source sweep around TI typical 45 ohm.',
                        'No IBIS nonlinear thresholds, via return mode, trace-to-trace crosstalk, humidity or plane cavity parameters. No true jitter/EMI/noise figure.',
                        'Frequency values are clock fundamental and edge content probes, not noise spectra. For uncorrected far-end reference, geometry cannot establish acceptable performance.'])

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('board',type=Path);ap.add_argument('out',type=Path);a=ap.parse_args()
    a.out.write_text(json.dumps(summary(a.board),indent=2)+"\n")
