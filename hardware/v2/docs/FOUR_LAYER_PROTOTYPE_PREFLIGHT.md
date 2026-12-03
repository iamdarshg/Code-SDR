# Code-SDR four-layer prototype preflight, 2026-12-03

**HOLD: no order files.** This read-only evidence covers the exact V2 routed PCB
from PR #71 commit `3bc2d383948723b0ca256ce39eadacb919fcb6d0`, SHA-256
`ffb28b7b912e77b0107ced50eed04e60f3d6088302d6970592a4662a4e694150`.
The nominal four-layer geometry passes KiCad 10.0.8 DRC (no errors/opens),
but that does not establish launch seating, return paths, impedance or the PCBA BOM.
Four layers are the prototype target; do not use the six-layer comparison as a release or quote.

## Four-layer changes in order of dependency

1. **Redraw all five SMA launches together.** The current signal copper extends
   beyond the straight outline. Merely to put the existing projection 0.20 mm
   inside requires 4.46 mm inward for J50/J60/J62/J63 or 2.72 mm for J61. Do not
   just move the component: seating, pin/fillet, adjacent TVS, ground tabs,
   both faces and the actual PCB thickness tolerance are separate constraints.
   The exact current Molex drawing governs at DC–6 GHz; keep the five parts held.
   The [Cinch 142-0791-801 drawing](https://www.cinch.com/media/drawings/products/rf-microwave/connectors/dr-ccs-john-142-0791-801.pdf)
   specifies 18 GHz and supplies a reference 0.062-in launch. It's not a drop-in:
   confirm connector closed-end gap against the **fabricated** thickness and
   adapt its 2-layer reference to the selected stack before use.
2. **Reserve the ADC clock escape and IF pair corridors before digital routing.**
   Today's clock is connected. However, REF_100M_ADC has 82.07 mm on In1.Cu,
   the intended ground reference, with none of that section directly adjacent
   to measured GND fill. ADC_CLK runs 30.85 mm on bottom with no adjacent GND
   fill (9.35 mm with no adjacent filled zone at all). Front routing is
   preferred; if a controlled alternative is used, demonstrate a continuous
   reference and a return transfer for every via. Rip up conflicting digital
   escapes and re-route them after the protected corridors, not before.
3. **Explicitly prove the local regulator loops and rail budget.** The buck SW
   legs are 6.89 and 13.64 mm. The longer one is a real routing detour, not
   itself an EMI verdict. U1's screened C1-to-regulator F.Cu polygon is
   11.04 mm² for that one candidate return, not a measured commutation loop.
   The U2 loop is unproven. Move the complete shared power cluster if needed,
   preserve Kelvin feedback and test all revised returns. Use actual fitted
   devices, verified currents and worst modes; 530 mA on +3V3_ANA is an
   illustrative load sensitivity, not a guaranteed worst case.
4. **Finish the PCBWay package on a single checked revision.** Refill copper,
   rerun native DRC and parity, one consistent Gerber/drill/centroid/BOM set,
   mark DNP explicitly and verify orderable parts. Request a controlled-impedance
   stack review/coupon, then verify actual noise floor, heating and receiver
   response on the prototype. No vendor quote or acceptance is implied.
   [PCBWay impedance guidance](https://www.pcbway.com/helpcenter/ordering_parameter_instruction/What_is_Impedance_Control_.html)
   and [assembly requirements](https://m.pcbway.com/assembly-file-requirements.html).

## Experiments and what they establish

| Native isolated trial | Errors | Opens |
|---|---:|---:|
| Exact four-layer baseline | 0 | 0 |
| REF_100M_ADC In1→In2, existing XY | 25 | 1 |
| REF_100M_ADC In1→bottom, existing XY | 65 | 0 |
| ADC_CLK bottom→In2, existing XY | 21 | 1 |
| Both changed to In2, existing XY | 46 | 2 |

The retained-copper runs of Copperline could not route the clock net(s) with
F.Cu only or F.Cu and In2.Cu. Six other eligible analog pairs did not
materialize; the seventh, ADC_VIN, failed legal materialization. Eight
nonliteral/front two-terminal pairs were skipped. These bounded experiments
are **not** a proof of impossibility; they justify selective local repacking
instead of changing one trace layer in place. Router scenes are disposable:
planes omitted and foreign pads treated as obstacles. No output from those
runs is suitable for native import as an accepted design.

For comparison only, an isolated six-layer geometry trial shifted 1,890
inner segments without changing XY coordinates and added a lower ground
plane. Native refill gave zero errors/opens; projected adjacent ground
coverage reached 80.54/82.07 mm for the clock reference and 29.25/30.85 mm
for the bottom ADC clock. The retained physical stackup declaration was
four-layer, so this **does not** represent a manufacturable six-layer model.
Analog skew, launch seating and RF route rules still failed or were unproven.

## Screening numbers, not production requirements

Code-SDR's nominal 0.23-mm outer RF track would be approximately **52.1 Ω**
with an ideal 0.18-mm coplanar ground gap, 0.13-mm dielectric (Dk 4.2),
and 35-µm finished copper. The geometry/material sweep gives **46.1–58.2 Ω**.
The trial width for nominal 50 Ω in that ideal example is **0.247 mm**.
None of the five sampled input routes had two-sided coplanar filled ground
at both test points 0.23 mm beyond the track edges, though all five had
adjacent In1 fill under their track centers. The current board must not
be described as measured CPWG. Mask, roughness, launches and finite
planes are excluded from the calculation.

At 80 °C and modeled 35 µm, the three known series J1→F1 segments total
4.93 mΩ and dissipate 31 mW at a hypothetical 2.5 A. A 33.1-mm × 0.25-mm
5 V trace models 80.6 mΩ, and a 16.1-mm × 0.15-mm analog feed 65.4 mΩ;
each is only one segment, not verified rail current or ampacity. An
illustrative 530 mA through U4 from 5 V to 3.3 V gives 0.90 W and ≈30 °C
on TI's JEDEC reference thermal environment. Not a simulation of this PCB.
The matched thermal reference at 290 K is ≈−174 dBm/Hz, not predicted
receiver noise. Review extracted return paths, effective biased capacitance
and actual component load/noise models before any stronger claim.
[TI regulator datasheet](https://www.ti.com/lit/ds/symlink/tps7a83a.pdf) and
[IPC-2152 scope](https://www.ipc.org/TOC/IPC-2152.pdf#page=5).

## Reproduce the read-only RF cross-section screen

From this repository, with KiCad Python and SciPy installed:

```sh
/usr/bin/python3 hardware/v2/tools/rf_cross_section_screen.py code-sdr \
 hardware/v2/Code-SDR-V2.kicad_pcb --rf-source hardware/v2/tools/export_rf50_dsn.py \
 --out /tmp/code-sdr-rf.json
```

Record the source hash from the generated JSON. The model follows
[Ghione–Naldi and the first-order thickness approximation](https://scikit-rf-official.readthedocs.io/en/latest/_modules/skrf/media/cpw.html).
Replace illustrative dimensions with a written actual stack and wrap the
outcome in a native DRC and independently checked first-article plan.
