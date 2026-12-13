# GeneralGameBench A/A admission, CPU 1230

Publisher source pinned [615cb5f](https://github.com/DanielTea/generalgamebench/tree/615cb5fd1a3dfb5cd89f54f867f2ef3179d4bcfb), ViZDoom 1.3.1, Python 3.12. Scores are publisher normalized exhibition scores from a paused simulator, not V21, not official. Freeze: four scenarios coin-run, dodge-lanes, doom-basic, doom-health; 10 fixed seeds 1720–1729 per scenario, 60 decisions, publisher random policy. A qualifies only with at least two nonzero score seeds in each of four scenarios and pairwise matching A repeat scores. If A qualifies, one B change: lower chance of repeating actions already attempted in recently revisited identical visual states, with the same seed/horizon, no game-specific rule. Keep only if 3/4 scenario means improve, none drops >5 normalized points and overall mean gains >5 points.
 
Observed local session 13219: 20 valid A1 episodes completed with no action errors, both native scenarios 0/10 nonzero. Doom failed to initialize (signal 11 and no display after headless audio retry), zero scored Doom episodes. No A2 episodes completed; A1 is not an A/A noise estimate. Stop qualification: even if display were fixed, two scenario score floors already failed. B never launched. Next require an effective universal baseline with nonzero scores across a four-scenario CPU proxy, or exact V21 official paired scoring. Do not tune random baseline to pad results.

```
  20 /tmp/gg1230/A1.jsonl
   0 /tmp/gg1230/A2.jsonl
   0 /tmp/gg1230/A1dooms.jsonl
  20 total
A1dooms.jsonl Counter()
A2.jsonl Counter()
A1.jsonl Counter({('coin-run', 0.0, False): 10, ('dodge-lanes', 0.0, False): 10})

```