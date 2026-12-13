# GameWorld fine-control replay qualification

The [frozen protocol](protocol.md) uses publisher runtime start and seeded initialization in a new browser per arm. The experiment records readiness elapsed time and first public state, not a separate reset callback timestamp. Action execution uses the publisher's GameEnv, clock pause/resume hooks, and ActionExecutor. The adapter never supplies missing durations. The public Pac-Man catalog specifies its ordinary 0.4 s default. The key timing log is from browser DOM events in the new runs, and the score is the game's public native score. No historical key timestamps are reconstructed.

Runtime: GameWorld `6a9038309d495dddf040a6a3909067e543dccc6f`, GameWorld-Games `e5ddb16df85b91a1d17bb0577621cc7c5e65d738`, Python 3.12.14, Playwright 1.62.0 and Debian Chromium 156.0.8078.79. The [browser plugin](replay_browser.py) launches system Chromium with GPU disabled and blocks page requests outside the loopback game server. Initial invocation hit a missing Jinja2 import before launch, resolved by installing it locally alongside Colorlog. The frozen protocol and action executor were unchanged.

To reproduce, follow the [access receipt](https://github.com/kolihhan/gga-kaggle/blob/411695fa04d46ed6ac3cf50a2d08495a823a9d80/experiments/gameworld-public-tapes-20261213/receipt.jsonl) for the four published General trajectories. Extract only each selected steps JSONL member's `executed_action` objects into a JSON list at `/tmp/gga-gameworld-published/<task>.actions.json` (do not supply additional parameters). Serve the pinned games on loopback port 18176. With the publisher repository and Python dependencies on PYTHONPATH, run `GAMEWORLD_BROWSER_PLUGIN=replay_browser timeout 320s python replay.py > run.jsonl` from this directory. Published trajectories are research-only under the [dataset terms](https://huggingface.co/datasets/yyyang/gameworld-benchmark-trajectories/blob/4c334e2ac778f104a85871b15b84aa1c53a6e37d/README.md#license--terms-of-use). This archive contains derived observed scores and timing diagnostics, plus our adapter. It excludes action tapes, game binaries, and screenshots.

## Observed result

**STOP_AA.** Only 2048 and Chrome Dino qualified. All eight runs initialized at seed 42 and had matching peak score within title. Breakout died at action 71 in both runs, below the 500 floor. Pac-Man reached 240 in both runs, below the 330 floor, with the documented 0.4 s hold fallback. Per-action recorded scores differed at 0, 1, 3 and 0 shared indices in 2048, Breakout, Dino and Pac-Man respectively. The 560 executed steps had no wall or gameplay clock timeout. Sum of measured per-episode wall times was 190.70 s, excluding teardown. The B scheduling arm never ran.

| Game | Peak A1 / A2 | Executed steps A1 / A2 | Stop A1 / A2 |
|---|---:|---:|---|
| 2048 | 200 / 200 | 39 / 39 | tape end / tape end |
| Breakout | 375 / 375 | 71 / 71 | terminal / terminal |
| Chrome Dino | 100 / 100 | 92 / 92 | tape end / tape end |
| Pac-Man | 240 / 240 | 78 / 78 | tape end / tape end |

The publisher executor is usable, but its normalized commands alone did not supply an eligible complete four-game baseline. The missing interface is a reproducible reset-aligned reference tape that clears the score floors on this executor in all four games. Closing the historical tape route here leaves any causal effect of global scheduling unknown.

[Sanitized step log](run.jsonl) · [A/A summary](summary.jsonl) · [Readback script](summarize.py)
