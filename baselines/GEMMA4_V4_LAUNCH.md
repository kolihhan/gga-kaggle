# Official Gemma 4 V4 private notebook launch

Pinned [organizer starter V4, scriptVersionId 371132987](https://www.kaggle.com/code/martynaplomecka/gga-starter-gemma-4-31b-on-transformers?scriptVersionId=371132987). Kaggle CLI ref: `martynaplomecka/gga-starter-gemma-4-31b-on-transformers/4`. Source SHA-256 `fd17da8dcd6e48813f12d1d2a20465db44f707763766851d0be98cbf316e3558`. The preparer fails closed on source/metadata drift and appends a fail-fast guard against competition rerun.

- Kaggle attachment: `generalist-gaming-agent`; Gemma `google/gemma-4/Other/gemma-4-31b-it-qat-w4a16-ct/2`. No other datasets/notebooks. Private, Internet off, single `NvidiaRtxPro6000` (96 GB), no paid external compute.
- First run: one organizer public game, `asteroid_capitalist` (starter default). Other documented choices: `blarglike`, `cavebots`, `off_line`. Do not search for hidden games or submit this private-development notebook.
- Budget: hard 30-minute ceiling for one run, including imports/model warmup; the public starter page reported ~2m32s on RTX Pro 6000, a historical catalog reference, not a runtime or quota promise. Verify actual free quota/accelerator and the signed-in owner before pressing Run; stop on unexpected inputs, quota, hardware or any payment requirement. Sanity check offline model loads, screenshots/actions and exit, not public score.
- [Kaggle Data](https://www.kaggle.com/competitions/generalist-gaming-agent/data): local practice reports no official score; a private save/run is separate from submission and should not be read as a competition result.

After the owner authorizes a **single free Kaggle GPU development run**, use Kaggle CLI 2.2.5 with account credentials supplied through the runtime and owner account verified; never print secrets:

```bash
kaggle kernels pull martynaplomecka/gga-starter-gemma-4-31b-on-transformers/4 -p "$work/pulled" -m
python -B baselines/prepare_gemma4_starter.py --source "$work/pulled" --target "$work/private-v4" --owner "$KAGGLE_OWNER" --game asteroid_capitalist
kaggle kernels push -p "$work/private-v4" --accelerator NvidiaRtxPro6000 --timeout 1800
kaggle kernels status "$KAGGLE_OWNER/gga-gemma4-31b-v4-private-baseline"
```

A save-only dry-run is available as `kaggle kernels push -p "$work/private-v4" --no-run`; it still mutates Kaggle and is not needed before the one sanctioned run. Do not run the competition-submit command. Do not upload the pulled notebook or game data to GitHub; only this preparer and metadata contract are tracked.
