import cmath, json, math, pathlib, re, statistics, sys
root=pathlib.Path(sys.argv[1]); freq=1e10; width=4/freq
ports=['J63','U63_2','U63_3','U63_5','U63_11','U21_29','U21_30']
def trace(name):
    text=(root/(name+'_V')).read_text()
    dat=[tuple(map(float,r.split())) for r in text.splitlines() if r.strip() and not r.startswith('%')]
    assert all(len(r)==2 and all(map(math.isfinite,r)) for r in dat)
    assert all(a[0]<b[0] for a,b in zip(dat,dat[1:]))
    return dat
D={p:trace(p) for p in ports}; ts=min(v[-1][0] for v in D.values())
step=statistics.median(b[0]-a[0] for a,b in zip(D['J63'],D['J63'][1:]))
n=round(width/step); assert n>=16 and abs(n*step-width)<width*1e-5
def phasor(x,last):
    y=[r for r in x if r[0]<=last+step*1e-5][-n:]
    assert len(y)==n and abs(y[-1][0]-last)<step*1e-4
    return 2*sum(v*cmath.exp(-2j*math.pi*freq*t) for t,v in y)/n
last=float(ts); first=last-width
R={}
for name in ports+['ADC_DIFF']:
    vals=[]
    for end in [first,last]:
        ref=phasor(D['J63'],end)
        value=(phasor(D['U21_29'],end)-phasor(D['U21_30'],end)) if name=='ADC_DIFF' else phasor(D[name],end)
        vals.append(value/ref if abs(ref)>1e-15 else 0j)
    a,b=vals
    R[name]={'first_ratio':abs(a),'last_ratio':abs(b),
             'amplitude_change_db':20*math.log10(abs(b/a)) if a and b else None,
             'phase_change_deg':math.degrees(cmath.phase(b/a)) if a and b else None}
print(json.dumps({'frequency_hz':freq,'samples_per_window':n,'window_end_ns':[first*1e9,last*1e9],
                  'ratio_reference':'J63 total voltage, not incident power','ports':R},indent=2))
