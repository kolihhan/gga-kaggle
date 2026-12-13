# MinAtar observation expiry

GGA-MINATAR-EXPIRY-1213 completed on CPU in 12.41 s. The 40 A/A checks matched. Across 384 A/B pairs, only two of four games improved and two regressed. The prespecified decision was **STOP**. Scores are native MinAtar rewards under artificial delay. V21 and official Kaggle scoring were outside this run.

The [preregistration](protocol.md) and [script](run.py) retain their original bytes. [A/A checks](aa.csv), [A/B pairs](pairs.csv), and the [summary](summary.json) are from the completed run. The summary's log SHA-256 identifies the original local JSONL. The archived CSVs retain the fields needed to recompute score, matched horizon, and termination comparisons. Weights and detailed traces were excluded from the archive.

To reproduce, copy the script and protocol to a scratch directory, install MinAtar 1.0.15 and NumPy 2.3.5, and run `OPENBLAS_NUM_THREADS=1 python run.py > run.jsonl` from that directory. The script trains fresh policies using deterministic seeds and saves their weights locally. No experiment was rerun for this archive.
