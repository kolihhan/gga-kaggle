# Public organizer endpoints: fixed reasoning quota (CPU 1130)

Decision before scoring: at the same 8/32 medium quota, compare random indices in expectation against the top indices by mean gain across other models (leave the scored model out). Keep for follow-up only at >=.01 improvement over all 32 games and >=5/6 models positive. [Input](https://generalistgaming.org/data/results.json); this is post-hoc arithmetic, not gameplay, V21, equal dollars or latency, or a deployable rule. Games are sequential with memory carrying between, so splicing scores cannot estimate causal policy performance. Never use game indices as a deployment feature.

6 pairs, delta -.00549, only 2/6 up; STOP cross-model routing based on these means. The evidence does not rule out a runtime-observable trigger, which still requires V21 scores.

```json
{
  "sha256": "292e1cf7b156d82d8a0ee9c1fb413f82382f70850ff243ba5c8326a5f907c6f6",
  "pairs": {
    "GPT-6.2 Astra": {
      "random_gain": 0.01526328125,
      "guided_gain": 0.020953125000000003,
      "delta": 0.005689843750000003,
      "positive_chosen": 4,
      "negative_chosen": 1
    },
    "GPT-6.2 Sol": {
      "random_gain": 0.0237171875,
      "guided_gain": 0.0546,
      "delta": 0.030882812500000002,
      "positive_chosen": 5,
      "negative_chosen": 2
    },
    "Gemini 4 Neon": {
      "random_gain": 0.004278124999999999,
      "guided_gain": -0.0331875,
      "delta": -0.037465625,
      "positive_chosen": 1,
      "negative_chosen": 5
    },
    "Claude Opus 5.5": {
      "random_gain": 0.0171484375,
      "guided_gain": 0.011818750000000001,
      "delta": -0.005329687499999998,
      "positive_chosen": 5,
      "negative_chosen": 3
    },
    "Gemini 4 Carbon": {
      "random_gain": -0.0012203125000000003,
      "guided_gain": -0.015362500000000003,
      "delta": -0.014142187500000002,
      "positive_chosen": 2,
      "negative_chosen": 5
    },
    "Muse Wonder": {
      "random_gain": 0.00018359375000000038,
      "guided_gain": -0.01236875,
      "delta": -0.01255234375,
      "positive_chosen": 4,
      "negative_chosen": 3
    }
  },
  "delta": -0.005486197916666666,
  "positive": 2,
  "decision": "STOP"
}
```

```python
"""Archived public endpoints, not a gameplay replay. Same 8-game medium quota.
A = uniformly random 8 game indices (exact expected held-model gain).
B = 8 game indices with highest mean gain across the other published models.
Keep as analysis lead only if delta averaged over 32 games is >=0.01 and >=5/6 models improve.
No causal policy or inference-cost equivalence: runs carry memory in sequence.
"""
import json,hashlib,sys,statistics as s
d=open(sys.argv[1],'rb').read()
ms={}
for m in json.loads(d)['models']:
 r={v['reasoning']:v['perGame'] for v in m['runs'] if v.get('reasoning') in ('low','medium')}
 if len(r)==2:
  assert len(r['low'])==len(r['medium'])==32
  ms[m['name']]=[b-a for a,b in zip(r['low'],r['medium'])]
assert len(ms)==6
scores={}
for n,y in ms.items():
 selected=sorted(range(32),key=lambda i:(-s.mean(v[i] for k,v in ms.items() if k!=n),i))[:8]
 a=s.mean(y)*.25
 b=sum(y[i] for i in selected)/32
 scores[n]={'random_gain':a,'guided_gain':b,'delta':b-a,'positive_chosen':sum(y[i]>0 for i in selected),'negative_chosen':sum(y[i]<0 for i in selected)}
g=s.mean(j['delta'] for j in scores.values())
p=sum(j['delta']>0 for j in scores.values())
print(json.dumps(dict(sha256=hashlib.sha256(d).hexdigest(),pairs=scores,delta=g,positive=p,decision='FOLLOWUP' if g>=.01 and p>=5 else 'STOP'),indent=2))

```
