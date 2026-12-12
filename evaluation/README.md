# Independent validation protocol (proposed, not yet validated)

1. Obtain official bundle and verify agent lifecycle and action semantics with sample runner. Record timing and errors; sample runs are smoke tests only.
2. Select independent legitimately licensed browser games by mechanics (navigation, platforming, timing, targeting, puzzle, resource management). Do not identify or seek hidden competition games. Freeze game revisions, controls, objective, score direction, floor and human reference via documented pilot runs before model comparisons. Separate development and sealed holdout by game/source family, not frames or seeds.
3. Use official-like 10-minute wall time, 20fps observation, 200ms decision opportunity, measured latency and one persistent agent; record per-game raw outcome, normalized proxy, actions/errors, timeout and runtime. If adapter differs, explicitly record discrepancies. Never label proxy scores as Kaggle scores.
4. Compare on identical games/seeds/budgets, initially at least three repeated runs when affordable; use paired game-level differences, rescues/regressions, mean and dispersion. Keep sample metrics separate. Do not tune on sealed holdout. Calibrate variability before claiming gains; official reported repeat noise ~.001-.01 is not automatically transferable.
5. Start with cheap no-op/control smoke tests then official baseline. Escalate GPU only after a working adapter and scoring provenance. Stop a route on repeated measured failures without new information, or when it exceeds budget. No Kaggle submission in Phase 0.

The scoring helper reproduces only the arithmetic, not the official harness.

## Current Phase 0 official-evidence gate

Current GGA research uses all four official practice samples for both stages. The
independent proxy protocol above is historical. Use the following local command
after a sanctioned official score export is available:

```sh
python evaluation/official_gate.py plan.json "$FROZEN_PLAN_SHA256" export-manifest.json
```

Freeze the plan by committing or otherwise recording its SHA-256 independently
before collecting data. Keep the plan and score export local if their contents
are restricted. The export manifest is a reviewed transcription of official
evidence, with original receipts retained for human review. It is not an
official export schema. No such score export has been verified for local practice.

- **Plan JSON.** Supply `hypothesis`, `mechanism`, and `implementation` (a link
  to the one-change diff); `frozen_at` (UTC Unix seconds); `baseline` (V21 notebook
  SHA-256 pinned in the gate), `candidate`, `harness`, and `runtime` (SHA-256s).
  The runtime digest should pin dependencies, model, hardware, and configuration.
  Supply `budget_s` per game, `wall_cap_s` per game, `minimum_gain`, and `ab_pairs`.
  Map the four game IDs to fixed start IDs in `starts`.
- **Evidence JSON.** Set `source` to `official_sample_export`. The `attestations`
  object contains human-approved references for `provenance` (sanctioned source),
  `spec` (spec compliance), `rights` (license and authorization), and
  `single_change` (reviewed diff). The tool checks these references are supplied.
  Human review must verify the underlying claims and the independently frozen hash.
- **Runs.** Each entry in `runs` has `run_id`, original `receipt`, `phase`
  (`AA` or `AB`), `arm` (`A` or `B`), and `pair` (null for A/A, otherwise
  an integer from 1 through `ab_pairs`). Include `started_at`, `ended_at` in UTC
  Unix seconds, and the actual `implementation`, `harness`, `runtime`, and
  `budget_s`. Each `games` row supplies `game`, `start`, official normalized
  `score`, `wall_s`, and `status`. Order the games as `asteroid_capitalist`,
  `blarglike`, `cavebots`, `off_line`.

The gate recomputes equal-weight four-game means. It uses the observed range
of ten A/A means as a conservative screening threshold, not a confidence
interval. A/B must begin after A/A finishes. A/B gain must exceed both noise
and the registered minimum to emit **REVIEW**. A valid result below or at
either threshold emits **STOP**. Missing, mismatched, or timed-out evidence
emits **BLOCKED**. Per-game changes are retained for review. The gate has no
runner, network access, or submission path. Test fixtures are synthetic.
