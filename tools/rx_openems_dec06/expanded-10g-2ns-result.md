# Expanded 10 GHz RX-only diagnostic, Dec 6–7

The previously interrupted whole-board geometry ran to its configured **2 ns / 47,680-step** boundary, using openEMS `fc00235` CPU with four threads. This is a completed time window, **not a converged receiver transfer**.

- Input SHA-256: `4ed7e6de989ee96d27a20f44e8648c2d81c8c52f8171c207963cd25f48c9458e`.
- Mesh: 375 × 319 × 50 = 5,981,250 cells; step 41.9463 fs; output interval 149 steps (6.25 ps).
- Independent start 20:52:27 UTC; clean exit 22:47:46 UTC, code 0. Time stepping: 2,178.94 s, 130.88 MCells/s average.
- Aggregate peak RAM 986,632,192 bytes against a 3,000,000,000-byte cap; swap disabled, no memory-limit or OOM events.
- Verified 52 finite, strictly time-ordered port voltage/current traces, 321 samples each. Both electric-field planes contain 321 finite frames; 304 ADC-plane and 320 RF-plane frames have nonzero data. No H fields were recorded.
- Final solver steady-state diagnostic was −12.96 dB. Two disjoint four-cycle windows ending at 1.6 and 2.0 ns changed the ADC differential voltage ratio by −0.715 dB and +22.80°, relative to the measured total voltage at J63. The U63 probe voltage ratios also changed materially. See the companion JSON for per-port values. These are not incident-power transfer functions.

No encoded-message sweep or next frequency was started. A settled transfer, incident-power normalization, and calibrated loaded mixer/ADC/noise model remain prerequisites for SNR or sensitivity. This checkpoint excludes raw waveforms and HDF5.
