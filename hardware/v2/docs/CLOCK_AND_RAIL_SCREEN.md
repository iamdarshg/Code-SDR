# Code-SDR four-layer clock and rail screening

Exact current routed baseline: PR #71 PCB SHA-256 `ffb28b7b912e77b0107ced50eed04e60f3d6088302d6970592a4662a4e694150`.
Best ground-return experiment: `d2ee2c2cbec976549328f105ba5170fe63882dd999175d9c4aad9ba88b97486a`.
**Not PCBWay order files.** No changed traces, footprints, drills, outline, or
stackup. This experiment adds local ground fills and ties the third ADC-clock
In2 ground island to an existing GND through via. The bottom ADC clock now
overlaps 19.76/30.85 mm of existing-via-stitched ground vs 0/30.85 mm baseline.
The moved reference region is still only 30.56/82.07 mm directly tied by
existing vias to In1 ground regions. No assertion of uninterrupted RF return.

KiCad 10.0.8, original project/rules/schematic preserved: **0 DRC errors,
0 opens**; 215 warnings; native parity still emits 64 net conflicts and 199
symbol-field warnings. Neither the filleted pin-to-pad fit nor vendor
assembly acceptance was tested here. Project output remains experimental.

## Clock sensitivity, not a signal-integrity sign-off

The extracted same-net via/pad/track graph connects the U42-output → R31 →
ADC and FPGA chain. A lossless cascaded-line sensitivity keeps extracted
lengths, 33 Ω series resistance, and geometry-derived adjacent GND
projection. It uses **assumed** 50 Ω and 90 Ω sections, 165 mm/ns wave
velocity, 0.6 nH/mm via series parasitic, and 2–6 pF receive loads. The
driver sweeps 35/45/55 Ω around TI's 45 Ω typical reference.
[TI clock-buffer datasheet](https://www.ti.com/lit/ds/symlink/cdclvc1104.pdf)
documents 0.3–0.8 ns rise/fall at the specified loads, so 300 and 500 MHz
harmonic sensitivity matters even though the clock is 100 MHz.

| ADC transfer relative to source | Exact baseline | Local ground candidate |
|---|---:|---:|
| 100 MHz | −1.16 to +1.11 dB | −1.85 to +0.82 dB |
| 300 MHz | −10.47 to −0.87 dB | −10.03 to −1.71 dB |
| 500 MHz | −23.78 to −8.48 dB | −17.97 to −8.33 dB |

Extrema are over the stated scenarios, not confidence intervals. In the
45 Ω, 6 pF case, 500 MHz response changes from −23.43 to −17.54 dB, while
100 MHz changes from −0.33 to −0.98 dB. Better projected ground does not
prove lower receiver noise or a uniformly better transition. Real
impedance, ringing, jitter, shared-return coupling, and line termination
need controlled geometry and actual driver/receiver models or measurement.

## Power/thermal/noise sensitivity

The populated U4 divider (30.3 kΩ / 10 kΩ) gives **3.224 V nominal**. With
specified reference/resistor static tolerances, this example gives 3.187–3.261 V.
U40 LMX2592 on the rail recommends 3.15–3.45 V, U21 AD9215 AVDD pins 27/32
on the same rail recommend 2.7–3.3 V, for a 3.15–3.30 V overlap. Thus
the modeled static allowance is about **37 mV above the lower limit and
39 mV below the upper** before drop/ripple/overshoot. Do not simply raise
the rail to a nominal 3.3 V.
[TI LMX2592](https://www.ti.com/lit/ds/symlink/lmx2592.pdf) ·
[ADI AD9215](https://www.analog.com/media/en/technical-documentation/data-sheets/ad9215.pdf).

At model 35 µm and assumed 80 °C, the 16.1055 mm × 0.15 mm analog trace is
65.4 mΩ; if 0.25 A traversed it, drop would be 16.3 mV, and if 0.53 A,
34.6 mV. Branch/plane sharing is not established. At 5 V input with assumed
5 mA ground current and 85 °C ambient, using TI's JEDEC 33.4 °C/W reference
condition, 0.53 A models 0.966 W and ~117 °C; 0.75 A models 1.357 W and
~130 °C. This is not an enclosure or board thermal prediction.

For a hypothetical measured 1 mV RMS on U4 input, 40/25/20 dB of point
PSRR implies 10/56/100 µV RMS **coupled component only**. TI's cited
PSRR values are published at different voltage and load. Do not add
these example components and call them board noise. Verify actual
input ripple spectrum, exact capacitance and loop response, rail
currents/sharing and RF/clock coupling. C12 nominal 47 µF is not proof of
25 µF effective under bias. [TI regulator datasheet](https://www.ti.com/lit/ds/symlink/tps7a83a.pdf).

## Reproduce

On an isolated native copy with KiCad Python and NumPy:

```sh
/usr/bin/python3 hardware/v2/tools/native_clock_network.py BOARD.kicad_pcb clock-screen.json
/usr/bin/python3 hardware/v2/tools/analog_rail_screen.py BOARD.kicad_pcb > analog-screen.json
```

A connector that does not seat is a pre-order blocker regardless of
these results; actual RF gain/noise and temperature still need a first article.
