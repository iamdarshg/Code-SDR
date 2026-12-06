# Expanded 10 GHz RX run: interrupted, not a transfer result

- Input SHA-256: 4ed7e6de989ee96d27a20f44e8648c2d81c8c52f8171c207963cd25f48c9458e.
- Run window: 2026-12-06 16:24:32 to 17:40:51 UTC. Planned 2 ns (20 carrier cycles). Last logged step: 1937 at 41.9463 fs per step, approximately 0.08125 ns. Solver stepping had run for about 2 min 19 s.
- Stop evidence: systemd recorded TERM during WSL shutdown, not the 90-minute timeout. Peak 986,677,248 bytes against 3 GB; memory max, oom and oom_kill counters all zero. The success label applies to the accepted service termination, not completed simulation.
- Windows logged subsequent WSL network teardown. It recorded no matching host sleep or restart in the checked System event window. What initiated the WSL shutdown is not established.
- Two partial E-field files were written (RF: 4,002,040 bytes; ADC: 360,736 bytes); not validated or included. No converged transfer, ADC/SNR or sensitivity result. No change to the frequency-sweep gates.
