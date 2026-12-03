# Code-SDR V2 power and thermal screening

**No validated board current budget yet.** Use the wiring below for planning,
not a supply rating, temperature guarantee, or fabrication approval. The
previous per-rail subtotals and 6.6 W estimate were not reconciled to the PCB.

## Rail topology

| Rail | Source and selected loads |
|---|---|
| `VIN_FUSED` | J1 nominal 5 V through F1; D1 is a shunt TVS, not a series element |
| `+5V_RF` | `VIN_FUSED` through FB1; includes U51 ADL5801 and U74 AD8351 |
| `+3V3_DIG` | U1 TLV62569 through L1; `SW_3V3` is the switch node |
| `+1V2_CORE` | U2 TLV62569 through L2; `SW_1V2` is the switch node |
| `+2V5_AUX` | U3 TLV75525 from `+3V3_DIG`; include this load at U1, without double-counting it in input power |
| `+3V3_ANA` | U4 TPS7A8300A from `VIN_FUSED`. Includes U40 LMX2592, U41 ADF4360-1, U63 LTC5548, and U73 LT5560, plus other analog loads |

Verified on the main PCB at `2bc3f26a594cbd6987dda518dc89c138eb122439`:
U41 pins 2/6/21/23, U63 pin 9, and U73 pins 2/7 are on `+3V3_ANA`,
**not** `+5V_RF`. The routed PR #71 candidate agrees on these assignments.

## U4 dissipation sensitivity

At 5.0 V input and 3.3 V output, the U4 pass element dissipates about
1.7 W per ampere of analog-rail load. The current values below are test
points, **not** operating bounds or a sum of simultaneously active parts.

| Assumed analog load | Pass-element loss | Rise using TI's RGW reference-board θJA (33.4 °C/W) |
|---:|---:|---:|
| 0.25 A | 0.425 W | 14.2 °C |
| 0.50 A | 0.850 W | 28.4 °C |
| 0.75 A | 1.275 W | 42.6 °C |

These figures exclude quiescent dissipation and nearby heat sources. The
reference-board thermal resistance is not a thermal model of this PCB or its
enclosure. As a scale check, TI lists 250 mA for the LMX2592 at one 6 GHz,
0 dBm output, and ADI cites 120 mA for the LTC5548 and characterizes the
bias-adjustable LT5560 at 10 mA. Those are device reference conditions, not
validated board-mode currents.

## Pre-order checks and first-article validation

- Before ordering, build a mode-by-mode rail load budget for startup, idle,
  and sustained receive with the exact firmware/FPGA build and Ethernet
  state. Establish one enabled receive path at a time. Include regulator
  efficiency and startup transients when sizing J1, the PTC and FB1. The
  PTC marking is not a supply current target.
- Check the `+3V3_ANA` setpoint, expected ripple and thermal margin against the actual
  fitted decoupling and board/enclosure conditions. Confirm C12's complete
  part number and effective output capacitance under 3.3 V bias, temperature,
  and tolerance, not just its 47 µF nominal marking. TI requires at least
  25 µF effective output capacitance for stability.
- Follow the [first-article validation plan](hardware/v2/FIRST_ARTICLE_VALIDATION.md)
  and log measured rail currents, temperatures, and ripple. Passing a
  screening calculation does not clear fabrication or performance gates.

Primary device references: [TPS7A83A](https://www.ti.com/lit/ds/symlink/tps7a83a.pdf),
[LMX2592](https://www.ti.com/product/LMX2592),
[LTC5548](https://www.analog.com/en/products/ltc5548.html), and
[LT5560](https://www.analog.com/en/products/lt5560.html).
