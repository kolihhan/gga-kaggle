# Phase 0 — 2026-12-09

## E0: scoring arithmetic
- Hypothesis: a minimal local helper can express the published arithmetic independently.
- Experiment: test clipping, interpolation (including decreasing objectives), equal weighting and invalid inputs.
- Evidence: 4/4 unittest tests passed (Python 3.12.16); no game or GPU used.
- Decision: usable arithmetic utility; no evidence of adapter fidelity or agent quality.

## E1: CPU explorer import/interface smoke
- Hypothesis: the retrieved public CPU baseline can execute its step loop without a GPU or organizer bundle.
- Experiment: use synthetic JPEGs and a mock observation for two 40-step sequences, including elapsed-time reset; stop on unhandled exception.
- Evidence: first run failed on missing mock field program_left_s; supplied zero in the mock only. Second run returned 80 actions (50 press_key, 20 sequence, 10 click) in 0.145s including synthetic image creation. External source unchanged. Its fallback Action implementation was used without official harness. No gameplay, reward or normalized score.
- Decision: cheap interface smoke succeeded; official and independent gameplay evaluation remain blocked until harness and games are available.
- Reproduce: python evaluation/smoke_external.py /path/to/pinned/reference/gga/agent.py (Pillow 13.0.0).

## Acquisition status
- Official bundle: not downloaded. Kaggle CLI/credentials unavailable in runtime, unauthenticated download endpoint returned HTTP 404; official Data UI requires login/rule acceptance. No acceptance or submission performed.
- Public external source: cloned successfully at pinned revision in baseline registry. Official model notebooks identified, not executed; no GPU or torch in runtime. 
- Independent benchmark: protocol proposed, games not yet selected/calibrated; external adapter identified, not run.
- Next gate: obtain authorized bundle locally, smoke sample runner, audit external adapter and choose independently licensed games; only then measure actual baseline gameplay and noise.
