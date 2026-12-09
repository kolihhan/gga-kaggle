# E6 — Public practice sample outcome visibility

**Hypothesis:** an ordinary player-visible HUD metric may support a local mechanism check even when the official local client does not expose scores.

**Experiment:** [run 48316500422](https://github.com/kolihhan/gga-kaggle/actions/runs/48316500422), code `7bb0b44`. Downloaded the authorized dataset ephemerally; used only the documented `off_line` practice runner. One 60-second no-op and one 60-second fixed seed (2731) keyboard/sequence run on CPU. Sampled JPEG observations every 25 callbacks, OCR after episodes so OCR did not consume decision time. Required one unambiguous score/distance/points label with readings in at least three frames. Publish only counters, not screenshots or OCR text.

| Arm | Callbacks | Key presses emitted | Sequences emitted | Changed frames | OCR snapshots | Reliable labels |
|---|---:|---:|---:|---:|---:|---:|
| No-op | 299 | 0 | 0 | 0 | 11 | 0 |
| Active | 299 | 38 | 37 | 227 | 11 | 0 |

**Evidence:** both exits 0 and no explicit error markers, measured wall time 78/75 seconds including overhead; temporary files removed. Changed-frame count shows visual response, not reward or individually accepted actions. Neither arm produced a qualifying HUD label; score is unknown, not zero. A lack of OCR evidence does not establish that no HUD metric exists. [Local gateway static guard](https://github.com/kolihhan/gga-kaggle/actions/runs/48316266435) recognized a placeholder writer; invocation failed to import a dependency. The [official Data tab](https://www.kaggle.com/competitions/generalist-gaming-agent/data), Testing Locally and Submission, explicitly distinguishes local scoreless runs/placeholders from a scored competition rerun.

**Decision:** stop repeating this exact uncalibrated proxy. For non-scoring runtime validation, use the [organizer starter](https://www.kaggle.com/code/martynaplomecka/gga-starter-gemma-4-31b-on-transformers?scriptVersionId=371132987) and a pinned candidate on an authorized offline Kaggle GPU; that needs separate resource authorization. For research without a submission or hidden games, choose visible-score independent games and calibrate the proxy against manual readings. No official submission, no admin scoring, no GPU.
