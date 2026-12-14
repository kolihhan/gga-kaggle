# GGA Kaggle — Phase 0

Evaluation-first, architecture-neutral research. This repository does not submit to Kaggle.

- [Official protocol](research/COMPETITION.md)
- [Public baselines](baselines/README.md)
- [Independent validation](evaluation/README.md)
- [Current experiment ledger (active research branch)](https://github.com/kolihhan/gga-kaggle/blob/research/gga-kaggle-access-20261209/experiments/PHASE0.md)

Run the scoring unit tests: `python -m unittest discover -s evaluation -v`.
Competition data must remain outside this public repository.

## Branch map · 2026-12-14 MYT

**Active research:** [`research/gga-kaggle-access-20261209`](https://github.com/kolihhan/gga-kaggle/tree/research/gga-kaggle-access-20261209). Start from its [live HEAD](https://github.com/kolihhan/gga-kaggle/commits/research/gga-kaggle-access-20261209/). The protocol on `main` is the initial public landing material; the current ledger above is on the active research branch. At this checkpoint `main` was 67 commits behind the active branch. Do not merge the active branch into `main` just to synchronize the landing page: workflow changes need separate review.

The dated evidence refs below are Markdown-only snapshots; the named experiment refs contain historical code and/or evidence. Keep new routine evidence on the active branch rather than opening a ref per check. No existing refs or workflows were removed, merged or replayed.

**2026-12-14 archive:** The 14 dated evidence branches were replaced with matching `archive/evidence-20261213-*` Git tags. The table preserves each original branch name and permanent commit link. Remote branches: 24 → 10 at verification. [Verified archive run](https://github.com/kolihhan/gga-kaggle/actions/runs/49246597707).

| Ref at checkpoint | Pinned commit | Ahead / behind | Use |
| --- | --- | --- | --- |
| `main` | [`d9049261`](https://github.com/kolihhan/gga-kaggle/commit/d9049261da43b2ef4d2b4840068e5dd5d63baa1f) | 0 / 67 | Public landing branch; not runner work |
| `research/evidence-20261213-1130` | [`2d9acc89`](https://github.com/kolihhan/gga-kaggle/commit/2d9acc896856d791704e02b853a9156c1b1ddc68) | 1 / 5 | Archived as `archive/evidence-20261213-1130` |
| `research/evidence-20261213-1200` | [`3cb51ac1`](https://github.com/kolihhan/gga-kaggle/commit/3cb51ac1b0ec848d75d498d6d1f34f11a7c93950) | 1 / 5 | Archived as `archive/evidence-20261213-1200` |
| `research/evidence-20261213-1230` | [`7caac1e0`](https://github.com/kolihhan/gga-kaggle/commit/7caac1e00f66748d9d063c0c8603db8f6074ed98) | 1 / 5 | Archived as `archive/evidence-20261213-1230` |
| `research/evidence-20261213-1300` | [`0ef2017b`](https://github.com/kolihhan/gga-kaggle/commit/0ef2017b70905d2287d4d59e62726248a7c2e5ec) | 2 / 5 | Archived as `archive/evidence-20261213-1300` |
| `research/evidence-20261213-1330` | [`3047a8f8`](https://github.com/kolihhan/gga-kaggle/commit/3047a8f81d9ba1ffc149aef87ccd50cf19b24ea3) | 2 / 5 | Archived as `archive/evidence-20261213-1330` |
| `research/evidence-20261213-1400` | [`7dd852a2`](https://github.com/kolihhan/gga-kaggle/commit/7dd852a273e9f63dabb370228e707de5d8d86a2b) | 1 / 5 | Archived as `archive/evidence-20261213-1400` |
| `research/evidence-20261213-1430` | [`e1f91f5f`](https://github.com/kolihhan/gga-kaggle/commit/e1f91f5fccbd3d0dcfa746c985a14bbc7e7c41f1) | 1 / 5 | Archived as `archive/evidence-20261213-1430` |
| `research/evidence-20261213-1500` | [`23a948c2`](https://github.com/kolihhan/gga-kaggle/commit/23a948c2688f56e82578d79e410ec3ac8368d29c) | 1 / 5 | Archived as `archive/evidence-20261213-1500` |
| `research/evidence-20261213-1530` | [`6abe8d3d`](https://github.com/kolihhan/gga-kaggle/commit/6abe8d3dd35d63ece61d73bd81a1aca544c6ea38) | 2 / 5 | Archived as `archive/evidence-20261213-1530` |
| `research/evidence-20261213-1600` | [`607e602b`](https://github.com/kolihhan/gga-kaggle/commit/607e602baab5c5a48a4a8adccac3b91621cb3354) | 1 / 5 | Archived as `archive/evidence-20261213-1600` |
| `research/evidence-20261213-1630` | [`1fa243b9`](https://github.com/kolihhan/gga-kaggle/commit/1fa243b9dd9e64e0888b827b75a30b5e3fe581b5) | 1 / 5 | Archived as `archive/evidence-20261213-1630` |
| `research/evidence-20261213-1700` | [`12811010`](https://github.com/kolihhan/gga-kaggle/commit/128110104991d4a370ba43088e526e0f54ea6793) | 1 / 5 | Archived as `archive/evidence-20261213-1700` |
| `research/evidence-20261213-1730` | [`c0c43366`](https://github.com/kolihhan/gga-kaggle/commit/c0c433668e963177c1082f1e9f2e7a384c99d89f) | 1 / 5 | Archived as `archive/evidence-20261213-1730` |
| `research/evidence-20261213-1800` | [`7e812b4c`](https://github.com/kolihhan/gga-kaggle/commit/7e812b4cc2180c3f6cde81d9c0a721d382f255e8) | 1 / 5 | Archived as `archive/evidence-20261213-1800` |
| `research/gga-gamedojo-public-reports` | [`856d8a6d`](https://github.com/kolihhan/gga-kaggle/commit/856d8a6dd6dc34271b290b483b9fb483632678eb) | 9 / 5 | Historical experiment; not active |
| `research/gga-gameworld-actionable-aa` | [`1ad8410b`](https://github.com/kolihhan/gga-kaggle/commit/1ad8410bd9a6b3dd8993cff070e668cf4959724e) | 6 / 5 | Historical experiment; not active |
| `research/gga-gameworld-fine-replay` | [`b875af99`](https://github.com/kolihhan/gga-kaggle/commit/b875af994e66ee47e31eb354aa96585f936c8746) | 1 / 5 | Historical experiment; not active |
| `research/gga-gameworld-public-tapes` | [`411695fa`](https://github.com/kolihhan/gga-kaggle/commit/411695fa04d46ed6ac3cf50a2d08495a823a9d80) | 1 / 5 | Historical experiment; not active |
| `research/gga-minatar-channel-validity` | [`dd97ba51`](https://github.com/kolihhan/gga-kaggle/commit/dd97ba51ecaa8dd4ac430472ef1812fffca4bdca) | 1 / 5 | Historical experiment; not active |
| `research/gga-minatar-expiry` | [`942b9b2e`](https://github.com/kolihhan/gga-kaggle/commit/942b9b2e9c8309c75653d21d9305ba022d6a6aad) | 10 / 5 | Historical experiment; not active |
| `research/gga-minatar-transfer` | [`8c6c72fa`](https://github.com/kolihhan/gga-kaggle/commit/8c6c72fa881207160a44f0934ab9843bcbc4fb75) | 10 / 5 | Historical experiment; not active |
| `research/gga-reasoning-hard-sensitivity-20261213` | [`d66d13eb`](https://github.com/kolihhan/gga-kaggle/commit/d66d13ebc4a460f3dfe3a437abe8e4c7f25ab700) | 1 / 5 | Historical experiment; not active |
