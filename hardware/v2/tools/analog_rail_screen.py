"""Standalone, exact-hash Code-SDR U4 engineering sensitivities."""
import argparse,hashlib,itertools,json,math
from pathlib import Path
import pcbnew as p

HASHES={
 "PR71":"ffb28b7b912e77b0107ced50eed04e60f3d6088302d6970592a4662a4e694150",
 "combined_four_layer":"12066f94eb6db7a1d5263a16ba6f2f8aed07282779c2f8f4385f3709f2ead2f4",
 "combined_with_existing_ground_tie":"d2ee2c2cbec976549328f105ba5170fe63882dd999175d9c4aad9ba88b97486a",
}
PARTS={
 "U4":("TPS7A8300ARGWT",{"1":"+3V3_ANA","3":"FB_ANA","12":"GND","13":"ANA_NR_SS","14":"VIN_FUSED","15":"VIN_FUSED","16":"VIN_FUSED","17":"VIN_FUSED","19":"+3V3_ANA","20":"+3V3_ANA"}),
 "R154":("30.3k_0.1%",{"1":"+3V3_ANA","2":"FB_ANA"}),
 "R155":("10k_0.1%",{"1":"FB_ANA","2":"GND"}),
 "C347":("100nF",{"1":"ANA_NR_SS","2":"GND"}),
 "C348":("10nF",{"1":"+3V3_ANA","2":"FB_ANA"}),
 "C12":("47uF_10V_X7R",{"1":"+3V3_ANA","2":"GND"}),
 "C1":("22uF",{"1":"VIN_FUSED","2":"GND"}),
 "FB1":("600R@100MHz_2A",{"1":"VIN_FUSED","2":"+5V_RF"}),
 "U40":("LMX2592RHAT",{"7":"+3V3_ANA"}),
 "U63":("LTC5548IUDB",{"9":"+3V3_ANA"}),
}
def validate(path):
 sha=hashlib.sha256(path.read_bytes()).hexdigest()
 if sha not in HASHES.values(): raise ValueError("unsupported PCB SHA256 "+sha)
 b=p.LoadBoard(str(path))
 if b.GetCopperLayerCount()!=4: raise ValueError("not four layers")
 for ref,(val,pinmap) in PARTS.items():
  fs=[f for f in b.GetFootprints() if f.GetReference()==ref]
  if len(fs)!=1 or fs[0].GetValue()!=val: raise ValueError(ref+" part mismatch")
  pads=fs[0].Pads()
  if not all({q.GetNetname() for q in pads if q.GetNumber()==n}=={net} for n,net in pinmap.items()): raise ValueError(ref+" pin mismatch")
 return b,sha
def vv(psrr_db,uv):
 return uv*10**(-psrr_db/20)
def pd(vin,vout,load,ignd):
 if vin<=vout: raise ValueError("no positive headroom")
 return (vin-vout)*load+vin*ignd
def result(b,sha):
 # TI TPS7A83A sect. 7.4–7.6 and sect. 8.3.4.2; ±1% already includes
 # device errors under its conditions, so no extra IFB term stacked on top.
 vref=.8; rt=30_300; rb=10_000; rtol=.001; acc=.01
 ideal=vref*(1+rt/rb)
 low=vref*(1-acc)*(1+rt*(1-rtol)/(rb*(1+rtol)))
 high=vref*(1+acc)*(1+rt*(1+rtol)/(rb*(1-rtol)))
 shelf=[dict(PSRR_assumed_dB=d,U4_input_ripple_urms=uv,U4_output_coupled_component_urms=vv(d,uv)) for d,uv in itertools.product((0,20,25,40,60),(100,1000,10000))]
 # These equations apply at actual U4 input, not at J1. No board response assumptions.
 budgets=[dict(out_target_urms=t,input_urms=uv,required_point_PSRR_dB=20*math.log10(uv/t)) for t,uv in itertools.product((10,100),(100,1000,10000))]
 thermal=[]
 for vin,i,ta,theta,ig in itertools.product((4.75,5,5.25),(.25,.53,.75,1.0),(25,55,85),(25,33.4,50,70),(.003,.005)):
  pw=pd(vin,ideal,i,ig)
  thermal.append(dict(VIN_V=vin,load_A=i,ambient_C=ta,effective_theta_K_per_W=theta,assumed_ignd_A=ig,loss_W=pw,scenario_Tj_C=ta+theta*pw,over_125_C=ta+theta*pw>125))
 tracks=[t for t in b.GetTracks() if isinstance(t,p.PCB_TRACK) and not isinstance(t,p.PCB_VIA) and t.GetNetname()=="+3V3_ANA"]
 a=max(tracks,key=lambda t:t.GetLength()/t.GetWidth())
 width,length=p.ToMM(a.GetWidth()),p.ToMM(a.GetLength())
 assert width==.15 and length==16.1055
 copper=[]
 for t,c,i in itertools.product((20,60,80,105),(25,35,45),(.12,.25,.53,.75)):
  R=1.724e-8*(1+.00393*(t-20))*length/(width*c*1e-6)
  copper.append(dict(temp_C=t,copper_um=c,hyp_segment_current_A=i,resistance_ohm=R,drop_mV=1000*i*R,
                     loss_mW=1000*i*i*R,consumes_typ_to_LMX_min_fraction=i*R/(ideal-3.15),
                     consumes_low_static_to_LMX_min_fraction=i*R/(low-3.15)))
 capstep=[dict(assumed_effective_C_uF=c,net_capacitor_load_during_step_A=i,sustain_us=us,
               ideal_capacitive_droop_mV=1000*i*us/c) for c,i,us in itertools.product((10,25,47),(.05,.1,.25),(1,10))]
 return dict(status="CONDITIONAL_SENSITIVITY_ONLY",pcb_sha256=sha,verified_parts=PARTS,
  LDO_DC=dict(nom_V=ideal,part_accuracy_and_resistor_ratio_only_low_V=low,part_accuracy_and_resistor_ratio_only_high_V=high,
              LMX2592_recommended_min_V=3.15,LMX2592_recommended_max_V=3.45,static_low_headroom_V=low-3.15),
  TI_distinct_test_references=dict(conditions="5.0 V output, 2 A, V_IN−V_OUT 0.4 V, NR/SS 100 nF, FF 10 nF, COUT 22 uF; not the board",
      PSRR_10_kHz_dB=40,PSRR_500_kHz_dB=25,typical_intrinsic_uVrms_10Hz_to_100kHz=7.7),
  ripple_transfer_at_U4_for_assumed_point_PSRR=shelf,ripple_budget_inversion_examples=budgets,
  thermal_scenarios=thermal,cap_only_unserved_step_sensitivity=capstep,
  In1_analog_segment=dict(start_mm=p.ToMM(a.GetStart()),end_mm=p.ToMM(a.GetEnd()),width_mm=width,length_mm=length),
  copper_sensitivity=copper,
  missing=["J1 source ripple spectrum/impedance and U4 input ripple, input filtering impedance, actual effective C12 and all decoupling capacitance ESR/ESL/placement ampacity",
           "point PSRR and output impedance over actual frequency/load/temperature and headroom, component/plane/via current distribution and spectrum",
           "confirmed board/enclosure heat-flow boundary and exact fitted load profile; measured U4/C12/U40 response, RF noise coupling"],
  exclusions=["No absolute or guaranteed board noise, spur, transient, current, minimum headroom, temperature or ampacity prediction",
              "No ADC/RF noise conversion; for thermal Tj assumes isolated lumped thermal path",
              "Cap calculation assumes regulator temporarily supplies none of specified incremental current; ignores ESR/ESL, loop response and other capacitances"])
def test():
 assert math.isclose(vv(40,1000),10) and math.isclose(vv(25,1000),56.23413251903491)
 assert vv(20,1000)>vv(40,1000)>vv(60,1000)
 assert pd(5,3.224,.75,.005)>pd(5,3.224,.53,.005)>0
 assert 10/25<10/10 and 20/math.sqrt(2)>0
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('board',type=Path); a=ap.parse_args()
 test()
 try: b,sha=validate(a.board)
 except ValueError as e: ap.error(str(e))
 print(json.dumps(result(b,sha),indent=2,allow_nan=False))
if __name__=="__main__":main()
