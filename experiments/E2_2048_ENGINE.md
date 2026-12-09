# E2 — 2048 engine proxy (2026-12-09)

**Hypothesis.** An independent game-engine control can exercise the policy-to-action-to-reward path, and the brief-reading explorer should produce observable raw progress. The random-arrow control separates progress from evidence of better decisions.

**Experiment.** Pinned [MIT 2048 engine](https://github.com/gabrielecirulli/2048/tree/478b6ec346e3787f589e4af751378d06ded4cbbc) in Node with a deterministic random source and minimal adapters for storage/rendering. The unchanged [external CPU explorer](https://github.com/yasumorishima/kaggle-competitions/blob/38e6991f8d30231425b312adea2253e603b2512e/gga/agent.py) receives only our JPEG and game brief. Compare no-op, uniform random arrows and explorer on the same initial seeds, capped at 120 decisions or game termination. Count only arrow presses; track unhandled actions. Stop if no-op changes the board, a crash occurs, or the raw score decreases. No GPU, model inference, official game, or submission.

| Seed | No-op | Random arrows | Explorer | Explorer minus random |
|---|---:|---:|---:|---:|
| 15 | 0 | 1000 | 1036 | +36 |
| 31 | 0 | 1052 | 696 | -356 |
| 63 | 0 | 696 | 968 | +272 |
| Mean | 0 | 916 | 900 | -16 |

**Evidence.** Two runs reproduced all nine scores. Explorer generated 117 mapped arrow presses and three nonmapped actions per seed. Per-seed median explorer step ~1.15–1.22 ms, excluding screen rendering and IPC. Random policy ended the seed-63 run at 104 decisions. Controls share the initial game state and seed; trajectories diverge after action choices. Raw scores are the original engine's metric, not normalized.

**Decision.** Use as a sanity check, not as evidence the explorer beats random or as a frozen holdout. It is one turn-based game with three seeds, rendered JPEGs, a logical 200 ms clock and no browser, no 20 fps harness, no held-key sequence semantics, no 10-min wall-time, and no calibration to Kaggle. A real-browser run was attempted; the local Chromium launcher reports its executable missing. Next: obtain authorized official bundle, run official local sample smoke and a pinned baseline; then compare across independently licensed, calibrated game families before any model choice. The official download still needs Kaggle login and rule acceptance.

## Reproduction
With Node.js, Python/Pillow and the two pinned checkouts above outside this repository:
```sh
python -B evaluation/smoke_2048_engine.py /path/to/external/gga/agent.py /path/to/2048
```
Do not run untrusted changes to the external agent in an environment with secrets. No third-party source, competition data or weights are included here.
