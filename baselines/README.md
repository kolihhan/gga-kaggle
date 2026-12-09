# Baseline registry (public reported scores, not reproduced)

- Official pinned Drex Max .058; Gemma 4 31B .093. [Code tab](https://www.kaggle.com/competitions/generalist-gaming-agent/code).
- [gga-agent-0-429 V21](https://www.kaggle.com/code/ozertuu/gga-agent-0-429?scriptVersionId=378721190): .429 reported public; Qwen3.8 Flash Next W4A16 + MTP, coach/actor/controller and four sample-specific pixel solvers. Do not infer private strength from headline; if all four samples maxed out, remaining twelve average only .239 (conditional arithmetic, not observed breakdown).
- [Thinking coach fast actor turn mode](https://www.kaggle.com/code/kindasomethin/gga-0-415-thinking-coach-fast-actor-turn-mode): .415 public.
- [External research reference](https://github.com/yasumorishima/kaggle-competitions): independently sourced js13kGames evaluation, reported mean .340 / SD .016 in its own setup, not official scores.
- [External adaptive controller approach](https://garc.logarb.com/about.html).
- Candidate comparison: official simple baseline, official model baseline, strongest reproducible public generalist component with sample shortcuts disabled. No architecture commitment. Inspect licenses and pin versions before execution; do not copy competition assets into git.

## Retrieved source
Cloned the external reference at commit `38e6991f8d30231425b312adea2253e603b2512e`. It includes a CPU-only brief-reading explorer (`gga/agent.py`), practice adapter, and GPU notebook variants. Kept external contents out of this repository; no repository-wide license was observed, so do not redistribute them. Source retrieval is not model reproduction.
