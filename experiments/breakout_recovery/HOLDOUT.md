# Breakout Phase 0 holdout

Frozen before execution. Use seeds 1001 through 1010 inclusive, distinct from run1. Run the exact 8917e2ab89c2a3f9149d894de49cd7332a57073a harness with only the seed tuple replaced. GameWorld-Games checkout e5ddb16df85b91a1d17bb0577621cc7c5e65d738. Each seed runs baseline, identical baseline repeat, then recovery. Per-arm horizon 120 times 100 ms of simulated game time. One local CPU run with a 140-second wall cap.

Stop on a failed baseline repeat or missing data, and require identical opening hashes across all arms before interpreting any effect. Retain for a different-game test only with at least 7 score improvements out of 10, positive median signed score change and zero wall-clock timeouts. Equal scores count as ties. Otherwise stop this version. Passing only supports a cross-game mechanism test.

Serve the game's unmodified benchmark/05_breakout directory on localhost:8176. From the GGA repository root:

    git show 8917e2a:experiments/breakout_recovery/run.py |
      sed 's/^SEEDS = .*/SEEDS = tuple(range(1001, 1011))/' > /tmp/gga-breakout-holdout.py
    timeout 140 python /tmp/gga-breakout-holdout.py
