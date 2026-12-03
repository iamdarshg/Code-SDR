"""Native RF trace inventory plus grounded-CPW and copper-resistance screens.

Read-only. Requires KiCad pcbnew and scipy. Nominal model is not a PCB stackup quote.
"""
import argparse, ast, collections, hashlib, json, math
from pathlib import Path
import pcbnew as p
from scipy.special import ellipk
from scipy.optimize import brentq

def impedance(w, s, h, er, t=0):
    if min(w,s,h) <= 0 or er <= 1 or t < 0:
        raise ValueError("Invalid cross section")
    k = w / (w + 2*s)
    kr = math.tanh(math.pi*w/(4*h)) / math.tanh(math.pi*(w+2*s)/(4*h))
    def elliptic_ratio(x):
        return ellipk(x*x)/ellipk(1-x*x)
    q, qr = elliptic_ratio(k), elliptic_ratio(kr)
    ee = 1 + (er-1)*qr/(q+qr)
    if t:
        delta = 1.25*t/math.pi*(1+math.log(4*math.pi*w/t))
        k2 = k + (1-k*k)*delta/(2*s)
        if not 0 < k2 < 1:
            raise ValueError("Cross section outside first-order thickness model")
        ee -= (0.7*(ee-1)*t/s)/(q+0.7*t/s)
        q = elliptic_ratio(k2)
    return 376.730313668/(2*(q+qr)*math.sqrt(ee)), ee

def q_static(kind):
    if kind == 'code-sdr':
        cases = [(h,er,t) for h in (.11,.13,.15) for er in (3.8,4.2,4.6) for t in (.025,.035,.045)]
        model=(.13,4.2,.035)
        input_width=.23
    else:
        cases=[(h,er,t) for h in (.13,.20,.30) for er in (3.8,4.2,4.6) for t in (.018,.035)]
        model=(.20,4.2,.035)
        input_width=.09
    results=[]
    for gap in (.15,.18,.20,.23):
        vals=[impedance(input_width,gap,*row)[0] for row in cases]
        z,ee=impedance(input_width,gap,*model)
        target=brentq(lambda w: impedance(w,gap,*model)[0]-50.,.08,1.)
        zr=[impedance(target,gap,*row)[0] for row in cases]
        results.append(dict(input_width_mm=input_width,gap_mm=gap,z_nominal_ohm=z,effective_dk=ee,
            z_scenario_minmax_ohm=[min(vals),max(vals)],width_for_nominal_50_mm=target,
            target_width_z_scenario_minmax_ohm=[min(zr),max(zr)]))
    return results

def analyze(path, kind, rf_file):
    b=p.LoadBoard(str(path)); layers=[p.F_Cu]+[getattr(p,f'In{i}_Cu') for i in range(1,b.GetCopperLayerCount()-1)]+[p.B_Cu]
    if kind == 'code-sdr':
        tree=ast.parse(rf_file.read_text())
        rf=next(ast.literal_eval(node.value) for node in tree.body if isinstance(node,ast.Assign)
                and any(isinstance(t,ast.Name) and t.id=='RF50_NETS' for t in node.targets))
    else:
        rf={str(n) for n in b.GetNetsByName().keys() if str(n).endswith(('/ANT','/ANT_RF','/HALOW_ANT','/HALOW_ANT_RF'))}
    ground=collections.defaultdict(list)
    for zone in b.Zones():
        if zone.GetNetname()=='GND':
            for l in zone.GetLayerSet().Seq():
                poly=zone.GetFilledPolysList(l)
                if poly.OutlineCount():
                    ground[l].append(poly)
    def under(l,x,y):
        point=p.VECTOR2I(round(x),round(y))
        return any(poly.Contains(point) for poly in ground[l])
    out={n:dict(layers=collections.Counter(),widths=collections.Counter(),vias=0,
                outer_tested_mm=0,adjacent_zone_center_mm=0,both_sides_sampled_mm=0,
                unmeasured_arc_mm=0,nonadjacent_plane_present_mm=0) for n in sorted(rf)}
    drills=collections.Counter()
    for item in b.GetTracks():
        n=item.GetNetname()
        if isinstance(item,p.PCB_VIA):
            drills[p.ToMM(item.GetDrillValue())]+=1
            if n in out: out[n]['vias']+=1
            continue
        if n not in out:continue
        r=out[n]; l=item.GetLayer(); width=p.ToMM(item.GetWidth()); length=p.ToMM(item.GetLength())
        r['layers'][b.GetLayerName(l)]+=length; r['widths'][width]+=length
        if l not in (p.F_Cu,p.B_Cu):
            continue
        if isinstance(item,p.PCB_ARC):
            r['unmeasured_arc_mm']+=length
            continue
        a,c=item.GetStart(),item.GetEnd(); dx=c.x-a.x; dy=c.y-a.y; d=math.hypot(dx,dy)
        if d==0: continue
        ref=layers[1] if l==p.F_Cu else layers[-2]
        deeper=layers[2] if l==p.F_Cu else layers[-3]
        count=max(1,math.ceil(length/.15)); share=length/count; shift=p.FromMM(width/2 + .23)
        r['outer_tested_mm']+=length
        for i in range(count):
            frac=(i+.5)/count; x=a.x+dx*frac;y=a.y+dy*frac
            ox=-dy/d*shift;oy=dx/d*shift
            # Same-layer fill at fixed points is a screening metric, not a gap
            # measurement or proof of fill island stitching/continuous edges.
            if under(ref,x,y):r['adjacent_zone_center_mm']+=share
            if under(deeper,x,y):r['nonadjacent_plane_present_mm']+=share
            if under(l,x+ox,y+oy) and under(l,x-ox,y-oy):r['both_sides_sampled_mm']+=share
    return dict(board_sha256=hashlib.sha256(path.read_bytes()).hexdigest(), drill_counts=drills,
                GND_zone_layers=[b.GetLayerName(l) for l,v in ground.items() if v],
                nets=out)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("profile",choices=["code-sdr","microarch"]);ap.add_argument("board",type=Path)
    ap.add_argument("--rf-source",type=Path);ap.add_argument("--out",required=True,type=Path)
    a=ap.parse_args()
    if a.profile=='code-sdr' and not a.rf_source:ap.error("--rf-source required")
    result=analyze(a.board,a.profile,a.rf_source)
    result['ideal_CPWG_scenarios']=q_static(a.profile)
    result['limits']=[
        "Ghione-Naldi quasi-static with first-order finite copper; nominal Code-SDR h=.13 mm Dk=4.2 t=.035 mm; Microarch h=.20 mm Dk=4.2 t=.035 mm hypothetical (no explicit stackup in run7).",
        "Ideal continuous grounded backside and wide side ground. No solder mask, trapezoid, launch, neckdowns, finite-ground, dispersion, dielectric loss, noise or EMI result.",
        "Filled-zone projection uses 0.15 mm centerline sampling and fixed points 0.23 mm beyond each track edge. Two-side samples are not a verified CPW gap or a stitch continuity check.",
        "Final width and gap require actual laminate, pressed dielectric, copper and fabricator solve/coupon. DC resistance cases are not thermal ratings."
    ]
    result['copper_35um_10mm_20C_milliohm']={str(w):1.724e-8*.01/(w*1e-3*35e-6)*1e3 for w in (.09,.10,.15,.20,.23,.25,.5,1)}
    a.out.write_text(json.dumps(result,indent=2)+"\n")
if __name__=="__main__":
    main()
