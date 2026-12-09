# Official protocol (observed 2026-12-09)

- [Overview](https://www.kaggle.com/competitions/generalist-gaming-agent), [rules](https://www.kaggle.com/competitions/generalist-gaming-agent/rules), [data](https://www.kaggle.com/competitions/generalist-gaming-agent/data), [leaderboard](https://www.kaggle.com/competitions/generalist-gaming-agent/leaderboard).
- Entry and team merger: 2027-02-22 23:59 UTC; final: 2027-03-01 23:59 UTC (MYT: Feb 23 / Mar 2, 07:59).
- Awards points and medals; snapshot 2,115 teams, 7,702 entrants; prizes USD 16k/12k/9k/7k/6k. Max team 5, submissions 5/day, select up to 2 final. Winner MIT license; check dependencies and attribution. No private code/data exchange outside team; competition data must not be shared with nonparticipants.
- One RTX Pro 6000 96GB, offline notebook <=9h; free public external models/data allowed subject to rules.
- 32 games, 10 minutes wall time each; public 16 (including 4 sample games), private other 16; normalized per-game score clamp((value-floor)/(human-floor),0,1); equal mean. Public score can reward sample-game specialization without improving private score.
- 20fps, 200ms decision points; responses apply next tick; non-skip replaces held inputs including sequences. One persistent agent across games. New game resets elapsed_s. Startup <=15 min, decision <=90s or game ends. Invalid responses/exceptions become skip.
- Submission agent.py in /kaggle/working, GGAInferenceServer().run(), placeholder submission.parquet is not the metric.
- Data bundle 774.32 MB, 725 files; includes gga/, kaggle_evaluation/, assets/, kit/, submission/, games.json. Login and rule acceptance are required for obtaining it. Do not redistribute.
- Local runner is a mechanics smoke test, not official scoring: GGA_HEADLESS=1 python -m gga.game --game off_line --agent path/to/agent.py --minutes 1. Official setup Python 3.11+, playwright==1.60.0, pillow, Chromium.
- Snapshot public leaderboard top .588, then .505, .494; rank 14 .434, rank 49 .412. Scores change; do not treat them as private/generalization results.
