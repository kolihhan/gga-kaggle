# E3 — continuous-time Snake engine proxy

**Hypothesis.** The independent keyboard explorer can progress in a continuous game where the world advances during reasoning. No-op and uniform random directions separate mere progress from a performance advantage.

**Experiment.** Run the original [Straker CC0 Snake script](https://gist.github.com/straker/ff00b4b49669ad3dec890306d348adc4), [pinned HTML](https://gist.github.com/straker/ff00b4b49669ad3dec890306d348adc4/raw/728aa4da4835c0d321a22ea4ccbe588a8c28c418/snake.html), in Node with a wall-clock requestAnimationFrame and canvas shim. Explorer unchanged at [38e6991f](https://github.com/yasumorishima/kaggle-competitions/blob/38e6991f8d30231425b312adea2253e603b2512e/gga/agent.py), sees only rendered JPEG and brief. Freeze seeds 15/31/63, 18 wall seconds, 200 ms decision opportunities, raw apples. Stop on engine crash, stalled frame clock or nonzero no-op. No GPU.

| Seed | No-op | Random | Explorer |
|---|---:|---:|---:|
| 15 | 0 | 1 | 1 |
| 31 | 0 | 1 | 2 |
| 63 | 0 | 0 | 0 |

**Evidence.** All nine sessions completed at 1,080 callbacks (270 movement ticks after the game's four-frame stride). Explorer had 25–27 mapped actions and 39 nonmapped actions per seed; random delivered 90 arrows each. Median explorer step 1.43–1.66 ms, before render/IPC. The raw aggregate difference is one apple. Wall-clock trajectories are not assumed bitwise deterministic. Apple counts are inferred by positive changes in snake length at each frame; they are not normalized.

**Decision.** No reliable strength claim from three seeds/one small game. The adapter has no held-key or full sequence execution, so nonmapped counts reflect both explorer output and the proxy interface. Record per-tool action breakdown, verify action semantics and calibrate independent games before choosing an architecture. Browser Chromium and official rule-gated bundle remain unavailable in this runtime; this diagnostic does not substitute for either.

Reproduce with Python/Pillow, Node.js, the pinned external explorer and original `snake.html` outside the repo:

```sh
python -B evaluation/smoke_snake_engine.py /path/to/gga/agent.py /path/to/snake.html
```

No external code or competition data bundled. Run only pinned reviewed code without credentials.
