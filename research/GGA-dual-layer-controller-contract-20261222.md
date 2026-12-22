# GGA Dual-Layer Controller Contract (2026-12-22)

Status: PREREGISTERED (no remote run or submission launched by this file)
Reference: `GGA59` (rejected naive screenshot-diff `generic_retry`: -2000 pts / -2 hits on all 3 seeds, +33.8 to +52.4 ms P95), `GGA60` (visual region center > random, 7 vs 1), `GGA61` (GoClick semantic grounding 8/8, ~3.6s CPU/call).

## Architecture
- **Slow Planner (async / low-frequency)**: invokes GoClick only at episode start, target loss beyond threshold, or major scene change; emits timestamped semantic ROI/anchor without blocking the fast loop.
- **Fast Controller (`no_retry`, 150ms cadence)**: lightweight pixel tracking and execution around the latest fresh ROI/anchor with zero extra verification screenshots. Drop stale planner outputs exceeding freshness threshold.

## Paired experiment arms (identical seeds, time cap, action budget)
- Arm A: Fast Controller only (no Slow Planner)
- Arm B: Async Slow Planner + Fast Controller
- Optional negative control: synchronous blocking Slow Planner (to quantify stall cost)

## Required metrics
- Terminal score and hit rate
- Fast-loop `observe / policy / tool / total` p50, p95, and `over_200ms` count
- Planner trigger count and stale-output drop rate
- Invalid / no-op click ratio

## Stop criteria
- Reject Arm B if it fails to improve terminal score over Arm A OR if fast-loop total p95 degrades by more than 20%. No per-game rules. Do not promote to the four official practice games until the decoupled controller clears this gate.
