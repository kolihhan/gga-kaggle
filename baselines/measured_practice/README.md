# Gemma V4 measured private practice

**Hypothesis:** The fixed Gemma 4 31B V4 responds to real public-game observations with real model generations and actions accepted by the engine. The V1 `COMPLETE` marker and placeholder cannot distinguish real play from plumbing.

**Design:** Official V4 model and agent code unchanged. Run **two fresh 30-second asteroid_capitalist episodes** in the same private/offline RTX Pro 6000 notebook: skip-only, then Gemma; same requested turn cadence, no claim of matched seeds. Use `Game.handle_tool(...)` and its literal `ok=True` acknowledgement, not emitted-action counts. Keep only aggregate JSON: observations, completed model generations, p95 generation-call time (not end-to-end), accepted skip/non-skip, refusals, terminal, wall time. Temporary recordings are discarded. No hidden games, scoreboard calls, or official submission entry point.

**Gate:** Skip-only reaches terminal, sees observations, has at least one accepted skip, with zero generations/non-skip actions. Gemma reaches terminal with at least one observation, real completed generation, and accepted non-skip action. An engine acknowledgement does not prove useful play. There is no verified sample score here; a pass justifies behavior inspection, not score superiority or a submission. Stop if free quota, setup or gate fails, no retry without checking the concrete failure.

**CPU verification:**
```sh
curl --fail --location https://www.kaggle.com/kernels/scriptcontent/371132987/download -o public-v4.ipynb
python -m unittest -v
python prepare.py --source public-v4.ipynb --target /tmp/gga-practice --owner YOUR_KAGGLE_HANDLE
```

Seven CPU tests cover exact published source build plus mocked game/model contracts and fail-closed behavior. Actual Gemma-harness execution requires separately approved free Kaggle GPU run (one private notebook execution, 30-minute hard cap).
