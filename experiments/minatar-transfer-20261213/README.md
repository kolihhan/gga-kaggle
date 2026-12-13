# MinAtar sequential weight transfer

**STOP.** Three titles met the improvement threshold, but Asterix crossed the regression veto and declined after each of the three predecessors. Breakout and Freeway had zero mean reward in the reset arm at this budget. Gains there establish a difference versus this particular reset learner.

| Game | Reset | Carry | Delta | Better / Worse / Tied |
|---|---:|---:|---:|---:|
| Asterix | 0.781 | 0.521 | −0.260 | 14 / 24 / 58 |
| Breakout | 0.000 | 0.708 | +0.708 | 44 / 0 / 52 |
| Freeway | 0.000 | 0.521 | +0.521 | 27 / 0 / 69 |
| Seaquest | 0.031 | 0.240 | +0.208 | 20 / 3 / 73 |

Each primary result uses 96 pairs (3 predecessors × 32 held-out starts). The first-position identity checks matched in all 128 pairs. All 16 A/A checkpoint pairs and 512 paired evaluation episodes matched. Runtime 23.56 seconds, with no wall timeout. Both arms reached the 1,500-tick cap in every Freeway evaluation and naturally ended in all evaluations of the other titles. This is a native-reward MinAtar comparison under a coarse shared observation representation. V21 and official scoring were outside this run.

See [frozen protocol](protocol.md), [run receipt](run.json), [A/A](aa.csv), [paired rewards](pairs.csv), and [summary](summary.json). To reproduce locally, install MinAtar 1.0.15 and NumPy 2.3.5, copy the scripts and protocol to a scratch directory, and run:

```sh
OPENBLAS_NUM_THREADS=1 timeout 120s python run.py > run.json
python summarize.py > summary.json
```
