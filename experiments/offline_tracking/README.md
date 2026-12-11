# Phase 0 public Off Line failure diagnostic

Base commit 96d9610c8ae4366cf608b24d2ba8538eb1417db5. Reuse its visible pixel detector and decision logic on its five failure seeds. The intervention fills at most five consecutive missing avatar positions using the last observation (initial prior x=256) plus signed 16 px per movement pulse. Both arms have the same 180 decisions of 100 ms, no learned model and no GPU. Test whether the patch improves at least four pairs with median gain >=10 HUD points. Stop otherwise.

Replay from this repository root using Python Playwright 1.62.0 and Chromium 156.0.8078.79 on PATH. Clone https://github.com/gllms/off-line and check out fa1636eda233cdb0bcd813e065448832477f9a0d. Serve its src directory with python -m http.server 8174 --bind 127.0.0.1 --directory /path/to/off-line/src. Then run:

    timeout 150 python experiments/offline_tracking/run.py

Each JSONL is one independent local invocation. Seed order 131,173,227,281,347. First run paired differences 0,0,-1,0,-1. Repeat 0,0,-1,0,0. All twenty games terminated before the cap. Same gate decision across repeats, individual trajectories can vary even with seeded randomness and emulated clock. Raw detector misses still occur. No evidence of improved performance and stop this patch. No official score or 31B performance measured.
