# Organizer benchmark: reasoning on hard games

[Official results JSON](https://generalistgaming.org/data/results.json). Public final endpoints only. No private game identities, new gameplay, equal inference latency/cost, seed equivalence or V21 result claimed.

## Frozen comparison
Before seeing stratified results: compare organizer low vs medium final normalized score using only same model, same 32 published game indices, 10-min endpoint; seeds and inference times unobserved. Hard game set for each pair = eight games with lowest cross-model median low score using every other available low setting, not the tested model; tie by public array index. Prioritize a budget-matched V21 reasoning trial only if hard-set mean improvement >=.01 and >=4/6 paired models improve on hard games. Otherwise deprioritize changing global reasoning; do not claim causal effects or reuse private game identities. This is archival sensitivity, not a new gameplay run or A/A.



## CPU extraction #6 (archival reanalysis)
```json
{
  "run": 6,
  "input_sha256": "292e1cf7b156d82d8a0ee9c1fb413f82382f70850ff243ba5c8326a5f907c6f6",
  "hard_mean_delta": 0.025439666666666666,
  "hard_model_positive": 4,
  "decision": "PRIORITIZE",
  "results": {
    "GPT-6.2 Astra": {
      "hard": [
        8,
        0.008188,
        3,
        4
      ],
      "rest": [
        24,
        0.078675,
        15,
        4
      ]
    },
    "GPT-6.2 Sol": {
      "hard": [
        8,
        0.103575,
        5,
        2
      ],
      "rest": [
        24,
        0.091967,
        17,
        5
      ]
    },
    "Gemini 4 Neon": {
      "hard": [
        8,
        0.046575,
        4,
        3
      ],
      "rest": [
        24,
        0.007292,
        14,
        6
      ]
    },
    "Claude Opus 5.5": {
      "hard": [
        8,
        -0.000225,
        4,
        3
      ],
      "rest": [
        24,
        0.091533,
        12,
        12
      ]
    },
    "Gemini 4 Carbon": {
      "hard": [
        8,
        -0.0083,
        3,
        4
      ],
      "rest": [
        24,
        -0.003742,
        7,
        13
      ]
    },
    "Muse Wonder": {
      "hard": [
        8,
        0.002825,
        5,
        1
      ],
      "rest": [
        24,
        3.8e-05,
        15,
        5
      ]
    }
  }
}
```

The preregistered prioritization bar passed on the full archive: +0.02544 on the eight hardest per-model game sets, 4/6 positive. Post hoc sensitivity: omit GPT-6.2 Sol and the mean is 0.00981, below the original +0.01 cutoff, with 3/5 models positive. This is a weak prior only; do not change V21 or pay for a run on this basis. No new A/B with official samples launched.

## Reproduction
Save the published JSON as `gga.json` and execute the following Python using only the standard library.
```python
import json,hashlib,statistics as s,os
file='gga.json'; src=json.load(open(file))
models={m['name']:{r.get('reasoning'):r['perGame'] for r in m['runs'] if 'perGame' in r} for m in src['models']}
low={k:r['low'] for k,r in models.items() if 'low' in r and len(r['low'])==32}
out={}
for k,r in models.items():
    if k not in low or len(r.get('medium',[]))!=32:continue
    hard=sorted(range(32),key=lambda i:(s.median(v[i] for q,v in low.items() if q!=k),i))[:8]
    d=[r['medium'][i]-r['low'][i] for i in range(32)]
    def summary(idx):
        v=[d[i] for i in idx];return [len(v),round(s.mean(v),6),sum(x>0 for x in v),sum(x<0 for x in v)]
    out[k]={'hard':summary(hard),'rest':summary([i for i in range(32) if i not in hard])}
avg=s.mean(r['hard'][1] for r in out.values())
positive=sum(r['hard'][1]>0 for r in out.values())
print(json.dumps({'run':os.getpid(),'input_sha256':hashlib.file_digest(open(file,'rb'),'sha256').hexdigest(),'hard_mean_delta':avg,'hard_model_positive':positive,'decision':'PRIORITIZE' if avg>=.01 and positive>=4 else 'DEPRIORITIZE','results':out},indent=2))
```