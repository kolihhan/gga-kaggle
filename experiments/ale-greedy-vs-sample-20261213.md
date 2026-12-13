# GGA 13:30 follow-on CPU proxy: sampling vs greedy

Session #83089, completed 101.55s. Frozen four trained Atari policies, prior verified dependencies, fresh 4100–4109 seeds, max 512 decision ticks, same infer-every-other-tick and action carry. Change only action selection at new inference: A samples PPO probabilities, B argmax, both consume same count of RNG uniforms per common prefix. 10 A/A repeats per game matched exactly. No game-specific rule; trained weights differ by title. Outcome is proxy reward, not official 4 sample games / V21.

Game | A mean | B mean | B better | B worse | equal calls
---|---:|---:|---:|---:|---:
Breakout | 11.4 | 4.6 | 0 | 10 | 8
Pong | -2.4 | -0.7 | 6 | 1 | 10
Seaquest | 376 | 408 | 4 | 2 | 10
Qbert | 1115 | 1030 | 3 | 7 | 8

2/4 games better, mean of normalized relative changes +3.02%, Breakout −59.65%, Q*bert −7.62%. Gate required 3/4, +5% mean, none worse than 5%. **STOP**. No new official or GPU run. Distinct effects of deterministic action selection did not justify promotion.

```json
{"game": "Breakout", "AA": 10, "elapsed": 16.662682292}
{"game": "Pong", "AA": 10, "elapsed": 32.70185348400014}
{"game": "Seaquest", "AA": 10, "elapsed": 50.10484376300019}
{"game": "Qbert", "AA": 10, "elapsed": 67.54710554500025}
{"game": "Breakout", "A": [[10.0, 256.0, 512.0], [11.0, 256.0, 512.0], [4.0, 152.0, 303.0], [11.0, 256.0, 512.0], [13.0, 256.0, 512.0], [14.0, 256.0, 512.0], [17.0, 256.0, 512.0], [17.0, 256.0, 512.0], [9.0, 256.0, 512.0], [8.0, 207.0, 413.0]], "B": [[3.0, 256.0, 512.0], [8.0, 256.0, 512.0], [3.0, 256.0, 512.0], [2.0, 256.0, 512.0], [3.0, 256.0, 512.0], [8.0, 256.0, 512.0], [3.0, 256.0, 512.0], [5.0, 256.0, 512.0], [8.0, 256.0, 512.0], [3.0, 256.0, 512.0]], "delta": -0.5964912280701755, "wins": 0, "losses": 10, "sameCalls": 8, "elapsed": 76.22941543100023}
{"game": "Pong", "A": [[-6.0, 256.0, 512.0], [-2.0, 256.0, 512.0], [-1.0, 256.0, 512.0], [-3.0, 256.0, 512.0], [-2.0, 256.0, 512.0], [-2.0, 256.0, 512.0], [-5.0, 256.0, 512.0], [-1.0, 256.0, 512.0], [0.0, 256.0, 512.0], [-2.0, 256.0, 512.0]], "B": [[-2.0, 256.0, 512.0], [-1.0, 256.0, 512.0], [-2.0, 256.0, 512.0], [-3.0, 256.0, 512.0], [-2.0, 256.0, 512.0], [2.0, 256.0, 512.0], [-2.0, 256.0, 512.0], [-1.0, 256.0, 512.0], [2.0, 256.0, 512.0], [2.0, 256.0, 512.0]], "delta": 0.7083333333333334, "wins": 6, "losses": 1, "sameCalls": 10, "elapsed": 84.22578608899994}
{"game": "Seaquest", "A": [[420.0, 256.0, 512.0], [340.0, 256.0, 512.0], [340.0, 256.0, 512.0], [320.0, 256.0, 512.0], [320.0, 256.0, 512.0], [400.0, 256.0, 512.0], [400.0, 256.0, 512.0], [420.0, 256.0, 512.0], [400.0, 256.0, 512.0], [400.0, 256.0, 512.0]], "B": [[420.0, 256.0, 512.0], [420.0, 256.0, 512.0], [420.0, 256.0, 512.0], [420.0, 256.0, 512.0], [420.0, 256.0, 512.0], [380.0, 256.0, 512.0], [400.0, 256.0, 512.0], [420.0, 256.0, 512.0], [380.0, 256.0, 512.0], [400.0, 256.0, 512.0]], "delta": 0.0851063829787234, "wins": 4, "losses": 2, "sameCalls": 10, "elapsed": 92.86263879200033}
{"game": "Qbert", "A": [[600.0, 256.0, 512.0], [500.0, 256.0, 512.0], [4150.0, 256.0, 512.0], [800.0, 256.0, 512.0], [675.0, 222.0, 444.0], [1200.0, 256.0, 512.0], [250.0, 245.0, 489.0], [825.0, 256.0, 512.0], [825.0, 256.0, 512.0], [1325.0, 256.0, 512.0]], "B": [[400.0, 256.0, 512.0], [1025.0, 256.0, 512.0], [400.0, 256.0, 512.0], [725.0, 256.0, 512.0], [400.0, 256.0, 512.0], [700.0, 256.0, 512.0], [400.0, 256.0, 512.0], [4725.0, 256.0, 512.0], [700.0, 256.0, 512.0], [825.0, 256.0, 512.0]], "delta": -0.07623318385650224, "wins": 3, "losses": 7, "sameCalls": 8, "elapsed": 101.55108619200018}
{"gate": false, "meanRelative": 0.030178826096344757, "elapsed": 101.5514177670002}
```

```python
"""CPU Atari proxy only. #85888's hold arm Qbert scored 300 to 4700 at same horizon;
Hypothesis: sampling the PPO distribution systematically reduces game reward under
a fixed call schedule. A sampled; B take argmax; both hold on non-inference ticks.
10 paired seeds per title and true A/A repeats first, four titles, no title-specific
change. GO only to new cross-source proxy if >=3/4 improve, mean normalized >=5%,
and no title drops >5%. Otherwise reject greedy change. No claim about V21. 300s cap.
"""
from base import *
from collections import Counter
@torch.inference_mode()
def play(env,m,seed,greedy):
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
   draw=rr.random(); act=int(np.argmax(prob)) if greedy else min(int(np.searchsorted(np.cumsum(prob),draw)),len(prob)-1); calls+=1
  chosen=act
  ob,r,d,c,_=env.step(chosen); score+=float(r)
  h.update(bytes([chosen]));h.update(np.float64(r).tobytes())
  stack=np.concatenate((stack[1:],ob[None]),axis=0)
  if d or c: break
 return score,calls,step+1,h.hexdigest()
start=time.monotonic()
seeds=range(4100,4110); ascores=[]; policies={}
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
print(json.dumps(dict(gate=bool(gate),meanRelative=float(np.mean(deltas)),elapsed=time.monotonic()-start)))
```
