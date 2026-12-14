# GGA current status
Updated 2026-12-14 MYT.

- Current run: none verified; last four-sample Kaggle GPU V1 ended ERROR with 0/4 before model start. Do not restart it.
- Baseline: Ozertuu V21 public .429 (external, not our score), exact notebook script 378721190. Generic route only, no game-specific solver. No official score/submission in this handoff.
- [Locked offline dependencies installed on GitHub CPU in 83.47 s](https://github.com/kolihhan/gga-kaggle/actions/runs/49260540611/job/151553105249); no GPU or gameplay there.
- Next: [locked native CPU preflight](https://github.com/kolihhan/gga-kaggle/blob/2a367476bb4c80c31a0416c635ff7603e19b2235/evaluation/gga-native-python-preflight-20261214.ipynb), SHA256 `08d33576ee692e63ea1b0630f6e15d487d2fa2f9dfaf1d0a43dfceefc52a7cc2`. Private/offline/free, hard 180 seconds, one version-pinned public dataset only. Launch once via trusted repo Actions after verifying runner scope and no prior write. Native ABI/headers and pinned assets both pass → construct bounded four-sample V21 run; missing → isolate prerequisite; don’t use GPU to debug installation. Use verified unique run readback and only redacted status/log evidence.
- Submission gate: exactly the validated version, all four official samples, verifiable comparable results without game-specific routing, rules/licenses permit, and at most one per MYT day. Final leaderboard selection stays with owner.
