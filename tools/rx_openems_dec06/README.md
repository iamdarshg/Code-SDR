# Code-SDR receive simulation checkpoint (2026-12-06)

## Verified transmission-line control
This is a 3 mm generic FR-4 fixture with 50 ohm termination, not a calibrated measurement of the actual board. The 100 ps at 10 GHz is a short CPU benchmark, not a converged transfer measurement. Under the same fixture inputs the CPU backend achieved 174.329 Mcells/s versus 114.556 for the multithreaded SSE engine; compared waveforms agreed to relative RMS 1.51e-7 or better.

For the separate ten-cycle fixture simulations, the 0.10 mm versus 0.075 mm meshes differed by 0.0873 dB and 0.088 degrees in the probe-ratio comparison. Reducing the 0.10 mm timestep to 0.7x shifted that ratio by about 0.0001 dB and 0.0013 degrees. The 0.15 mm case differed by about 0.365 dB and was not selected. These are fixture comparisons, not whole-board convergence.

For a Linux setup with the openEMS build providing the experimental CPU engine, start the cap-checked batch from this directory (use an output work copy). The ten-cycle case names are the corresponding directory names:
~~~
systemd-run --user --wait --property=MemoryMax=3000000000 --property=MemorySwapMax=0 --property=CPUQuota=400% bash ./run-line.sh baseline-cpu baseline-sse ten-coarse-cpu ten-medium-cpu ten-fine-cpu ten-medium-small-dt-recheck-cpu
~~~

## Whole board: inputs, not a result
The board XMLs and checksums capture the configured 10, 7, 5, 2.412 and 1 GHz RX runs. Run one case at a time using the same systemd memory/swap/CPU limits with bash path-to-case/run.sh. Raw field dumps and live logs are intentionally not tracked. Ten periods is the initial RF check, not an SNR or packet measurement. Validate transfer, reference, settling and bandwidth before using the response in a receiver co-simulation.

Use complete synthetic payloads at each input power and multiple noise realizations. Sweep and refine near threshold, account for loaded circuit transfer and ADC/noise, and report a sensitivity criterion with error rate and assumptions. 2.412 GHz is offline only, with synthetic legacy Wi-Fi frames. No RF transmission or live network traffic is needed. None of these inputs establishes a sensitivity result.
