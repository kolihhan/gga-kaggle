# Freeze before the five-seed GameWorld A/A

Seeds 211, 223, 239, 251, 269. Fixed game snapshot e5ddb16df85b91a1d17bb0577621cc7c5e65d738. Two fresh contexts per seed and game, same cyclic arrows, same public is_actionable gate and 60 decisions at 200 ms. Local CPU wall cap 280 seconds. Preserve all failures and compare game-relative endpoints, not cross-game raw points.

A game passes only if all five pairs align, finish the fixed budget or reach a reported terminal after at least 15 playing observations, and produce finite scores and nonzero progress in each arm. Seed-matched terminal outcomes must agree and endpoint gap divided by the larger absolute endpoint must be <=5% in every pair. Separately count the first step with different public score or status. Trajectory jitter alone does not reject a stable endpoint.

Advance only if all four pass and the traces support the same observable failure on every game. Freeze a distinct mechanism and a minimum detectable outcome gain above the per-game A/A noise before any A/B. No automatic escalation or competitor claim.
