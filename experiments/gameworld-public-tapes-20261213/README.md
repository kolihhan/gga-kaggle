# GameWorld public trajectory access check

**BLOCKED for the existing real-time browser A/B.** The [first-party GameWorld repository](https://github.com/gameworld-project/GameWorld/blob/6a9038309d495dddf040a6a3909067e543dccc6f/README.md) links the [public, ungated trajectory dataset](https://huggingface.co/datasets/yyyang/gameworld-benchmark-trajectories/tree/4c334e2ac778f104a85871b15b84aa1c53a6e37d). The GPT-6.1-Terra General ZIP is 7,836,197,089 bytes. Anonymous HTTP Range requests returned 206 for the ZIP64 directory and the eight selected JSON/JSONL members. The directory was 5,036,163 bytes. Member contents passed ZIP CRC checks. The [receipt](receipt.jsonl) retains offsets, content hashes and derived metadata, with no raw trajectory or media included.

| Game / task | Seed | Actions logged | First / last native score | Archived outcome |
|---|---:|---:|---:|---|
| 2048 / 01_01 | 42 | 39 | 0 / 192 | success |
| Breakout / 05_01 | 42 | 318 | 0 / 2550 | success |
| Chrome Dino / 07_01 | 42 | 92 | 0 / 100 | success |
| Pac-Man / 23_01 | 42 | 78 | 0 / 600 | success |

The native score comes from the first and last recorded game state. The episode field labeled score can instead describe the objective (32 for 2048, 1 for Breakout). These are four historical single runs, with neither repeated starts nor matched intervention arms.

The published traces are from the fine-control protocol. The [coordinator](https://github.com/gameworld-project/GameWorld/blob/6a9038309d495dddf040a6a3909067e543dccc6f/runtime/coordinator.py#L321-L368) can pause inference, executes the normalized action, and then captures the state. The step records include post-action game clocks and high-level key commands, not actual keydown/up ticks or a pre-input capture/reset sufficient to anchor all four tapes in the existing [virtual-clock browser runner](https://github.com/kolihhan/gga-kaggle/blob/research/gga-gameworld-actionable-aa/experiments/gameworld_replay/seeded_aa.py). Pac-Man has no recorded action durations in its normalized commands, and Dino and Pac-Man are still ready at their first recorded state. Mapping by action index or shifting post-action timestamps would introduce an unvalidated baseline schedule. Without an executable replay and scored A/A under the same timing clock, the score effect of a global delivery delay would not be attributable.

The framework is Apache-2.0. The [dataset terms](https://huggingface.co/datasets/yyyang/gameworld-benchmark-trajectories/blob/4c334e2ac778f104a85871b15b84aa1c53a6e37d/README.md#license--terms-of-use) specify non-commercial research only and separately preserve model-provider terms and third-party game asset rights. The access check used public textual entries only. No game replay, GPU job, or submission was launched. No implication for V21.
