# Independent validation protocol (proposed, not yet validated)

1. Obtain official bundle and verify agent lifecycle and action semantics with sample runner. Record timing and errors; sample runs are smoke tests only.
2. Select independent legitimately licensed browser games by mechanics (navigation, platforming, timing, targeting, puzzle, resource management). Do not identify or seek hidden competition games. Freeze game revisions, controls, objective, score direction, floor and human reference via documented pilot runs before model comparisons. Separate development and sealed holdout by game/source family, not frames or seeds.
3. Use official-like 10-minute wall time, 20fps observation, 200ms decision opportunity, measured latency and one persistent agent; record per-game raw outcome, normalized proxy, actions/errors, timeout and runtime. If adapter differs, explicitly record discrepancies. Never label proxy scores as Kaggle scores.
4. Compare on identical games/seeds/budgets, initially at least three repeated runs when affordable; use paired game-level differences, rescues/regressions, mean and dispersion. Keep sample metrics separate. Do not tune on sealed holdout. Calibrate variability before claiming gains; official reported repeat noise ~.001-.01 is not automatically transferable.
5. Start with cheap no-op/control smoke tests then official baseline. Escalate GPU only after a working adapter and scoring provenance. Stop a route on repeated measured failures without new information, or when it exceeds budget. No Kaggle submission in Phase 0.

The scoring helper reproduces only the arithmetic, not the official harness.
