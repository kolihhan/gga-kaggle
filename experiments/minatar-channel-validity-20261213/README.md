# MinAtar observation-channel validity

**RETIRE** this proxy for strategy comparisons. Channel identity improved Breakout by 0.667 reward and met its positive-start requirement. Freeway failed that requirement and lost 0.688 reward, crossing the regression veto. In Freeway, B produced positive reward on 30/32 starts for seed 701 and 0/32 for each other seed. A produced positive reward on 31/32 starts for seed 709 and 0/32 for each other seed. The previous zero mean for the occupancy-only learner did not repeat in either title on the new seeds.

| Game | A reward | B reward | B−A | Better / Worse / Tied | A / B ticks |
|---|---:|---:|---:|---:|---:|
| Asterix | 0.521 | 0.531 | +0.010 | 24 / 27 / 45 | 8,765 / 8,729 |
| Breakout | 0.750 | 1.417 | +0.667 | 64 / 18 / 14 | 1,332 / 2,008 |
| Freeway | 4.542 | 3.854 | −0.688 | 30 / 31 / 35 | 144,000 / 144,000 |
| Seaquest | 0.094 | 0.167 | +0.073 | 12 / 7 / 77 | 16,470 / 19,033 |

Each game contributed 96 held-out pairs. Twelve A/A training repeats had identical weights and all 384 paired A/A evaluation traces matched. Both Freeway arms reached the episode cap in all 96 episodes; the three other games naturally terminated in all episodes. Wall time was 23.17 seconds, including 14.11 seconds for A/A. The wall timeout did not fire. The result concerns the fixed-budget linear learner with native MinAtar rewards. It contains no official scoring evidence.

The [protocol](protocol.md) and [run receipt](run.json) identify the frozen experiment. [A/A](aa.csv), [paired rows](pairs.csv) and [summary](summary.json) hold the observed evidence. To reproduce on CPU, install MinAtar 1.0.15 and NumPy 2.3.5 and run from a scratch copy of this directory:

```sh
OPENBLAS_NUM_THREADS=1 timeout 120s python run.py > run.json
python summarize.py > summary.json
```
