# GGA 13:30 CPU proxy: hold last action vs release on skipped inference

Session #85888 measured all four scored Atari games and 40 pairs. Frozen SB3 checkpoints and environment from [qualification](https://github.com/kolihhan/gga-kaggle/blob/1846cbd609cfe85a61801a5d6d99a994cec5bf3a/experiments/ale-learned-baseline-qualification-20261213.md); exact ZIP checksums matched before use. Atari has title-specific *weights* but the action intervention is shared across all games. No practice or Kaggle/V21 score. A repeats the last action, B NOOPs on skipped ticks; both infer every other tick, same seeds 3100–3109 and 512-tick horizon. Actual calls equal in 31/40 pairs; unequal when a rollout terminates earlier, recorded below. 10 true A/A per game matched scores/action hashes/calls. Runtime approx 102s CPU. All four arm score tables printed; runner then exited 1 solely because the final formatter received a NumPy bool. Final gate recalculated from the complete score rows with Python statistics, without rerunning or imputing anything.

```
Breakout 10.7 11.1 5 4 6
Pong -1.8 -7.3 0 9 10
Seaquest 396.0 370.0 0 6 10
Qbert 1582.5 535.0 0 10 5
gate False avg -0.9364390684539508
```

First four summary rows: A mean, B mean, B wins, B losses, equal call counts. 1/4 games improved, two games decline by >5% even ignoring the near-zero signed Pong denominator; NOOP is **STOP**. Next distinct diagnostic #83089 launched with preregistered greedy action choice vs sampling at the fixed hold schedule, no change to call/observation policy. V21 official scoring comparison remains unstarted.

```json
{"game": "Breakout", "AA": 10, "elapsed": 16.426159992000066}
{"game": "Pong", "AA": 10, "elapsed": 33.25527467999996}
{"game": "Seaquest", "AA": 10, "elapsed": 51.330079365000074}
{"game": "Qbert", "AA": 10, "elapsed": 68.624778461}
{"game": "Breakout", "A": [[18.0, 256.0, 512.0], [13.0, 256.0, 512.0], [7.0, 197.0, 394.0], [10.0, 256.0, 512.0], [12.0, 256.0, 512.0], [11.0, 256.0, 512.0], [15.0, 256.0, 512.0], [4.0, 159.0, 317.0], [8.0, 256.0, 512.0], [9.0, 227.0, 453.0]], "B": [[11.0, 141.0, 282.0], [11.0, 256.0, 512.0], [12.0, 256.0, 512.0], [11.0, 256.0, 512.0], [9.0, 256.0, 512.0], [17.0, 256.0, 512.0], [10.0, 256.0, 512.0], [11.0, 256.0, 512.0], [8.0, 256.0, 512.0], [11.0, 252.0, 503.0]], "delta": 0.0373831775700935, "wins": 5, "losses": 4, "sameCalls": 6, "elapsed": 77.05910995499994}
{"game": "Pong", "A": [[-2.0, 256.0, 512.0], [-1.0, 256.0, 512.0], [-1.0, 256.0, 512.0], [0.0, 256.0, 512.0], [-3.0, 256.0, 512.0], [-2.0, 256.0, 512.0], [-3.0, 256.0, 512.0], [-2.0, 256.0, 512.0], [-1.0, 256.0, 512.0], [-3.0, 256.0, 512.0]], "B": [[-8.0, 256.0, 512.0], [-9.0, 256.0, 512.0], [-7.0, 256.0, 512.0], [-8.0, 256.0, 512.0], [-3.0, 256.0, 512.0], [-12.0, 256.0, 512.0], [-5.0, 256.0, 512.0], [-6.0, 256.0, 512.0], [-6.0, 256.0, 512.0], [-9.0, 256.0, 512.0]], "delta": -3.0555555555555554, "wins": 0, "losses": 9, "sameCalls": 10, "elapsed": 85.09391967500005}
{"game": "Seaquest", "A": [[400.0, 256.0, 512.0], [400.0, 256.0, 512.0], [400.0, 256.0, 512.0], [400.0, 256.0, 512.0], [420.0, 256.0, 512.0], [420.0, 256.0, 512.0], [320.0, 256.0, 512.0], [400.0, 256.0, 512.0], [400.0, 256.0, 512.0], [400.0, 256.0, 512.0]], "B": [[360.0, 256.0, 512.0], [380.0, 256.0, 512.0], [400.0, 256.0, 512.0], [400.0, 256.0, 512.0], [280.0, 256.0, 512.0], [400.0, 256.0, 512.0], [300.0, 256.0, 512.0], [380.0, 256.0, 512.0], [400.0, 256.0, 512.0], [400.0, 256.0, 512.0]], "delta": -0.06565656565656566, "wins": 0, "losses": 6, "sameCalls": 10, "elapsed": 93.69249848000004}
{"game": "Qbert", "A": [[4625.0, 256.0, 512.0], [4700.0, 256.0, 512.0], [300.0, 254.0, 507.0], [800.0, 256.0, 512.0], [775.0, 256.0, 512.0], [825.0, 256.0, 512.0], [1325.0, 256.0, 512.0], [625.0, 256.0, 512.0], [1025.0, 256.0, 512.0], [825.0, 256.0, 512.0]], "B": [[450.0, 256.0, 512.0], [800.0, 256.0, 512.0], [200.0, 193.0, 386.0], [425.0, 207.0, 414.0], [600.0, 256.0, 512.0], [550.0, 217.0, 434.0], [650.0, 256.0, 512.0], [475.0, 251.0, 502.0], [575.0, 217.0, 434.0], [625.0, 256.0, 512.0]], "delta": -0.6619273301737757, "wins": 0, "losses": 10, "sameCalls": 5, "elapsed": 101.863358866}
```

```python
"""A/B proxy prereg: early Qbert deaths motivate testing action persistence.
A retains action at every skipped decision; B releases to NOOP. Same frozen
SB3 policies, identical draws indexed by inference count, fresh seeds 3100:3110,
512 decision horizon and one inference per two ticks. Run 10 same-seed AA per
title before using B. GO to new independent proxy only if >=3/4 games improve,
mean relative gain >=5%, no game drops >5%. Else retire the NOOP release.
All games same intervention, not GGA official/V21. CPU cap 300s.
"""
from base import *
from collections import Counter
@torch.inference_mode()
def play(env,m,seed,release):
 rr=np.random.default_rng(seed); ob,_=env.reset(seed=seed)
 names=env.unwrapped.get_action_meanings(); nop=names.index('NOOP'); act=nop
 if 'FIRE' in names:
  ob,_,done,cut,_=env.step(names.index('FIRE'))
  if done or cut: ob,_=env.reset(seed=seed)
 stack=np.repeat(ob[None],4,axis=0); score=0.; calls=0
 h=hashlib.sha256()
 for step in range(512):
  if step%2==0:
   prob=torch.softmax(m(torch.from_numpy(stack[None]).float()/255),dim=1)[0].numpy()
   act=min(int(np.searchsorted(np.cumsum(prob),rr.random())),len(prob)-1); calls+=1
  chosen=nop if release and step%2 else act
  ob,r,d,c,_=env.step(chosen); score+=float(r)
  h.update(bytes([chosen]));h.update(np.float64(r).tobytes())
  stack=np.concatenate((stack[1:],ob[None]),axis=0)
  if d or c: break
 return score,calls,step+1,h.hexdigest()
start=time.monotonic()
seeds=range(3100,3110); ascores=[]; policies={}
for game in ('Breakout','Pong','Seaquest','Qbert'):
 env,m=setup(game);policies[game]=(env,m)
 a=[play(env,m,s,False) for s in seeds]; a2=[play(env,m,s,False) for s in seeds]
 assert a==a2,(game,a,a2)
 ascores.append(a)
 print(json.dumps(dict(game=game,AA=len(a),elapsed=time.monotonic()-start)),flush=True)
deltas=[]
for (game,(env,m)),a in zip(policies.items(),ascores):
 b=[play(env,m,s,True) for s in seeds]; env.close()
 ax,bx=np.array([x[:3] for x in a]),np.array([x[:3] for x in b])
 da=(bx[:,0].mean()-ax[:,0].mean())/max(abs(ax[:,0].mean()),1); deltas.append(da)
 print(json.dumps(dict(game=game,A=ax.tolist(),B=bx.tolist(),delta=da,
 wins=int(np.sum(bx[:,0]>ax[:,0])),losses=int(np.sum(bx[:,0]<ax[:,0])),
 sameCalls=int(np.sum(ax[:,1]==bx[:,1])),elapsed=time.monotonic()-start)),flush=True)
gate=sum(x>0 for x in deltas)>=3 and np.mean(deltas)>=.05 and min(deltas)>=-.05
print(json.dumps(dict(gate=gate,meanRelative=np.mean(deltas),elapsed=time.monotonic()-start)))
```
