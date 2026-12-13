# Public GGA ablation and donor noise screen (CPU 1200)

[Primary author ablation V4](https://www.kaggle.com/code/mansiaggarwal88/gga-ablation-solvers-are-half-the-public-score) reports that an Ozertuu reproduction on RTX Pro 6000 scored .353, .350 without code ablation and .169 with sample-game solvers disabled; coach reasoning disabled .374, controllers disabled .367, crop disabled .339. Each variant measured once; no per-game scores and no controlled seed claims. [Repeat-source notebook](https://www.kaggle.com/code/goodpjw2008/gga-coach-agent-fixes-noise-a-b-lb-0-388) is related B2, not exact V21. This is not our run and does not authorise game-specific solvers.

Frozen operational screen: compare one variant minus mean of 2 baselines with empirical absolute noise radius (95th percentile) from related-B2 scores, reject as a lead any one-point result entirely inside that estimate. Enumerate 11^3 with replacement; each difference is abs(B-(A1+A2)/2). Scores as listed in the ablation's cell 2: .340,.368,.364,.388,.361,.352,.363,.357,.338,.373,.376. Model, hardware and execution may vary across sources, so a descriptive screen only, not a formal p-value, official A/A, or calibrated interval for V21.

{
  "mean": 0.3618181818181818,
  "sd": 0.01489844409203982,
  "p95": 0.034499999999999975,
  "tails": {
    "0.1825": 0,
    "0.0225": 0.22238918106686703,
    "0.0155": 0.386175807663411,
    "0.0125": 0.48534936138241924
  }
}

None of the three generic changes clears 0.0345 (B2 empirical screen). Keep exact V21 fixed comparator; avoid promoting sample solver tuning and judge universal changes with same-clock sample A/A then A/B before making any generalization claim. Published .429 is not a typical observed run in this replication. [Graph & Loop](https://www.kaggle.com/code/anhadmahajan06/generalist-gaming-agent-graph-loop) was listed with 0.132, not replacement A. No new gameplay opened.