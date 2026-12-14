# GGA｜Phase 0 实验账本

## Current decision · 2026-12-14 MYT

- **Reference:** Ozertuu V21 has public **0.429** (script version `378721190`), an external result, not our score. The generic-only reproduction has not produced comparable official games.
- **Last actual run:** private/offline [Kaggle V1](https://www.kaggle.com/code/kolihhan/gga-v21-four-official-samples-20261214), kernel `151985371`, notebook SHA-256 `f4ad3aa949f427778c9e144c232fa97308d973e638e2f7505061d0852d810519`. [Terminal log](https://github.com/kolihhan/gga-kaggle/actions/runs/49200408910/job/151356415428): **ERROR, 0/4 verified games**. The first cell did not see a readable regular file with exact basename `sgl-intel-prebuilt.tar`; model startup had not occurred. The one-time GPU approval was consumed; no new GPU run or formal submission.
- **What the comparison resolved:** upstream notebook V3 (storage version `374134198`) lists the exact `.tar` output. [Saved-metadata comparison](https://github.com/kolihhan/gga-kaggle/actions/runs/49209402936/job/151385298910): private V1 and reference V21 both list the same bare upstream notebook slug. [Official CLI metadata documentation](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md) specifies the bare slug format; neither the recorded source string nor the output listing proves the candidate runtime mounted that artifact. Do not relabel as an extension mismatch or assume the V3 pin was dropped.
- **Next decision:** if a candidate-environment manifest proves the intended archive is present and readable, preserve its path/version evidence and review the smallest dependency fix; otherwise do not request another GPU. A/A and one generic matched change across all four official samples remain unexecuted. A smoke test or output listing is not a leaderboard score.

**13:00 MYT — alternate way to resolve the exact dependency.** [KaggleHub's official notebook-output resolver](https://github.com/Kaggle/kagglehub/blob/main/src/kagglehub/kaggle_cache_resolver.py#L1347-L1478) sends an explicit `VersionNumber` for a versioned notebook handle and uses the backend's returned `mountSlug`, unlike the bare reference exposed by `GetKernel`. Its wait for a missing mount has no end-to-end timeout; any future test must be bounded independently, CPU-only, offline, and check the exact file before importing the model. [Platform documentation](https://www.kaggle.com/docs/packages) clarifies the gate: a saved run cannot attach a new source or swap a version in its first cell; a versioned attach is for the interactive editor before saving. Therefore do not add a dynamic attach as a fallback in a committed run. First verify an interactive pre-attachment of the exact source on CPU, and require saved-run attachment evidence separately. This is not proof that V1 mounted it, or that a saved run will inherit the attachment. No run was launched.

**13:30 MYT — bounded CPU fixture `GGA-CACHE-1330`, not Kaggle.** Hypothesis: a regular archive reachable via a directory symlink can be missed by V1's recursive file lookup. Matched checks on 10 independently created layouts per condition: original `root.rglob(name)` with `is_file()` vs exact expected path with `is_file()` and `tarfile.is_tarfile()`; direct regular archive 10/10 vs 10/10, symlinked directory 0/10 vs 10/10, missing 0/10 vs 0/10, bad archive header 10/10 vs 0/10. A/A calls were identical across the fixtures. This shows a way the guard can produce a false negative; it does not show that Kaggle uses this layout or that it caused V1. **Decision:** only switch lookup after a live manifest identifies a specific attached path; do not blindly recurse into all symlinks or re-launch V1. No production changes, gameplay, GPU or submission.

**13:52 MYT — GitHub Actions preflight, no browser save.** [CPU-only run #49222718113](https://github.com/kolihhan/gga-kaggle/actions/runs/49222718113/job/151427827803) requested version 3 of the public cache notebook. The exact named archive responded HTTP 206; read only the first 4,096 bytes, parsed a valid initial tar header, and recorded advertised total size 16,247,613,440 bytes and prefix SHA-256 `53e61f1732fc35bf324b89329514941d7e6d6bc4724ccc0daf44ac3a1d32b9c1`. Earlier attempts failed closed on the download host allowlist; the successful revision admitted the Kaggle-hosted output path without forwarding credentials. No full download, extraction, model run, Kaggle save, GPU or submission. **Decision:** don't download/repack ~16.25 GB or spend GPU to check if the file exists. This proves only the upstream prefix is readable from Actions, not that the candidate notebook mounts it. Keep repo-run preflight and logs in Actions; require evidence from the exact candidate environment before a new GPU request.

---

## Historical setup record · 2026-12-09

## E0: scoring arithmetic
- Hypothesis: a minimal local helper can express the published arithmetic independently.
- Experiment: test clipping, interpolation (including decreasing objectives), equal weighting and invalid inputs.
- Evidence: 4/4 unittest tests passed (Python 3.12.16); no game or GPU used.
- Decision: usable arithmetic utility; no evidence of adapter fidelity or agent quality.

## E1: CPU explorer import/interface smoke
- Hypothesis: the retrieved public CPU baseline can execute its step loop without a GPU or organizer bundle.
- Experiment: use synthetic JPEGs and a mock observation for two 40-step sequences, including elapsed-time reset; stop on unhandled exception.
- Evidence: first run failed on missing mock field program_left_s; supplied zero in the mock only. Second run returned 80 actions (50 press_key, 20 sequence, 10 click) in 0.145s including synthetic image creation. External source unchanged. Its fallback Action implementation was used without official harness. No gameplay, reward or normalized score.
- Decision: cheap interface smoke succeeded; official and independent gameplay evaluation remain blocked until harness and games are available.
- Reproduce: python evaluation/smoke_external.py /path/to/pinned/reference/gga/agent.py (Pillow 13.0.0).

## Acquisition status
- Official bundle: not downloaded. Kaggle CLI/credentials unavailable in runtime, unauthenticated download endpoint returned HTTP 404; official Data UI requires login/rule acceptance. No acceptance or submission performed.
- Public external source: cloned successfully at pinned revision in baseline registry. Official model notebooks identified, not executed; no GPU or torch in runtime. 
- Independent benchmark: protocol proposed, games not yet selected/calibrated; external adapter identified, not run.
- Next gate: obtain authorized bundle locally, smoke sample runner, audit external adapter and choose independently licensed games; only then measure actual baseline gameplay and noise.
