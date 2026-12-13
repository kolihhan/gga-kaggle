# GGA 14:00 CPU proxy: smooth current and prior policy distributions

CPU #32609, completed 111.6s, four frozen Atari policies as in [qualification](https://github.com/kolihhan/gga-kaggle/blob/1846cbd609cfe85a61801a5d6d99a994cec5bf3a/experiments/ale-learned-baseline-qualification-20261213.md), reverified checkpoint SHA256. All use the same 512 steps cap, matched 10 seeds per title 5100–5109, one decision every two ticks, same sampling draws indexed by decision, hold skipped actions. B averages current and immediately prior action-probability vectors; no title-specific intervention. Ten matched genuine A/A pairs per game exact on actions/rewards, score, steps and calls. Some B trajectories finish early; actual calls matched 23/40. Atari proxy is NOT official GGA, not a V21 run. Only aggregate scores/action counts included.

Breakout 12.6→6.9, Pong −1.0→−7.2, Seaquest 390→306, Q*bert 1717.5→432.5. 0/4 improve; **STOP**. Ten Breakout B runs ended before the 512-tick horizon; first-party code does not prove mechanism in V21. Increasing action inertia or adjusting its blend weight on this proxy is not a submission path. Next potential public proxy: [GameDojo](https://github.com/THUSI-Lab/GameDojo) real-time vs time-paused paired stability; environment/runtime/license/readout not yet qualified. No new run started.

```json
{"game": "Breakout", "AA": 10, "elapsed": 18.977721928000165}
{"game": "Pong", "AA": 10, "elapsed": 36.564893985000026}
{"game": "Seaquest", "AA": 10, "elapsed": 56.385982411999976}
{"game": "Qbert", "AA": 10, "elapsed": 75.97507924900015}
{"game": "Breakout", "A": [[11.0, 256.0, 512.0], [15.0, 256.0, 512.0], [11.0, 256.0, 512.0], [11.0, 256.0, 512.0], [14.0, 256.0, 512.0], [10.0, 256.0, 511.0], [14.0, 256.0, 512.0], [13.0, 256.0, 512.0], [13.0, 256.0, 512.0], [14.0, 256.0, 512.0]], "B": [[2.0, 133.0, 265.0], [14.0, 220.0, 439.0], [7.0, 216.0, 431.0], [6.0, 216.0, 431.0], [4.0, 143.0, 285.0], [2.0, 117.0, 234.0], [15.0, 234.0, 468.0], [2.0, 129.0, 257.0], [13.0, 255.0, 509.0], [4.0, 170.0, 339.0]], "meanA": 12.6, "meanB": 6.9, "wins": 1, "losses": 8, "sameCalls": 0, "delta": -0.45238095238095233}
{"game": "Pong", "A": [[-3.0, 256.0, 512.0], [-3.0, 256.0, 512.0], [2.0, 256.0, 512.0], [2.0, 256.0, 512.0], [2.0, 256.0, 512.0], [-3.0, 256.0, 512.0], [-2.0, 256.0, 512.0], [0.0, 256.0, 512.0], [-2.0, 256.0, 512.0], [-3.0, 256.0, 512.0]], "B": [[-11.0, 256.0, 512.0], [-5.0, 256.0, 512.0], [-3.0, 256.0, 512.0], [-6.0, 256.0, 512.0], [-9.0, 256.0, 512.0], [-5.0, 256.0, 512.0], [-7.0, 256.0, 512.0], [-3.0, 256.0, 512.0], [-12.0, 256.0, 512.0], [-11.0, 256.0, 512.0]], "meanA": -1.0, "meanB": -7.2, "wins": 0, "losses": 10, "sameCalls": 10, "delta": -6.2}
{"game": "Seaquest", "A": [[280.0, 256.0, 512.0], [380.0, 256.0, 512.0], [400.0, 256.0, 512.0], [420.0, 256.0, 512.0], [420.0, 256.0, 512.0], [360.0, 256.0, 512.0], [400.0, 256.0, 512.0], [420.0, 256.0, 512.0], [420.0, 256.0, 512.0], [400.0, 256.0, 512.0]], "B": [[320.0, 256.0, 512.0], [240.0, 256.0, 512.0], [400.0, 256.0, 512.0], [200.0, 256.0, 512.0], [360.0, 256.0, 512.0], [240.0, 256.0, 512.0], [400.0, 256.0, 512.0], [240.0, 256.0, 512.0], [380.0, 256.0, 512.0], [280.0, 256.0, 512.0]], "meanA": 390.0, "meanB": 306.0, "wins": 1, "losses": 7, "sameCalls": 10, "delta": -0.2153846153846154}
{"game": "Qbert", "A": [[3550.0, 256.0, 512.0], [725.0, 256.0, 512.0], [4500.0, 256.0, 512.0], [4075.0, 256.0, 512.0], [825.0, 256.0, 512.0], [1125.0, 256.0, 512.0], [625.0, 256.0, 512.0], [825.0, 256.0, 512.0], [525.0, 174.0, 347.0], [400.0, 233.0, 465.0]], "B": [[625.0, 256.0, 512.0], [225.0, 174.0, 347.0], [225.0, 173.0, 346.0], [125.0, 175.0, 349.0], [1100.0, 256.0, 512.0], [300.0, 245.0, 490.0], [675.0, 256.0, 512.0], [100.0, 158.0, 315.0], [825.0, 256.0, 512.0], [125.0, 175.0, 349.0]], "meanA": 1717.5, "meanB": 432.5, "wins": 3, "losses": 7, "sameCalls": 3, "delta": -0.7481804949053857}
{"gate": false, "elapsed": 111.60946287299998, "meanRelative": -1.9039865156677385}
```

```python
"""Prereg 14:00: changing control emissions harmed several games; test whether blending
current and preceding policy distribution avoids single-inference sampling volatility.
A current probabilities only; B mean of current and previous inference probabilities.
Same sampled quantiles, every-other-step decisions, hold between calls, fixed weights,
fresh 5100:5110 seeds, 512-step horizon. Ten actual A/A replays per game. GO only if
>=3/4 improve, mean relative >=5%, no game worse by >5%; else STOP. No V21 claim.
"""
from base import *
@torch.inference_mode()
def play(env,m,seed,blend):
 rr=np.random.default_rng(seed); ob,_=env.reset(seed=seed); names=env.unwrapped.get_action_meanings()
 act=names.index('NOOP'); prev=None
 if 'FIRE' in names:
  ob,_,done,cut,_=env.step(names.index('FIRE'))
  if done or cut: ob,_=env.reset(seed=seed)
 stack=np.repeat(ob[None],4,axis=0); score=0.; calls=0; h=hashlib.sha256()
 for step in range(512):
  if step%2==0:
   prob=torch.softmax(m(torch.from_numpy(stack[None]).float()/255),dim=1)[0].numpy()
   sample=(prob+prev)*.5 if blend and prev is not None else prob
   act=min(int(np.searchsorted(np.cumsum(sample),rr.random())),len(prob)-1); calls+=1; prev=prob
  ob,r,d,c,_=env.step(act); score+=float(r); h.update(bytes([act])); h.update(np.float64(r).tobytes())
  stack=np.concatenate((stack[1:],ob[None]),axis=0)
  if d or c: break
 return score,calls,step+1,h.hexdigest()
start=time.monotonic(); seeds=range(5100,5110); saved={}
for game in ('Breakout','Pong','Seaquest','Qbert'):
 env,m=setup(game)
 A=[play(env,m,s,False) for s in seeds]; repeat=[play(env,m,s,False) for s in seeds]
 assert A==repeat
 saved[game]=(env,m,A)
 print(json.dumps(dict(game=game,AA=10,elapsed=time.monotonic()-start)),flush=True)
deltas=[]
for game,(env,m,A) in saved.items():
 B=[play(env,m,s,True) for s in seeds]; env.close()
 a,b=np.array([x[:3] for x in A]),np.array([x[:3] for x in B])
 d=(b[:,0].mean()-a[:,0].mean())/max(abs(a[:,0].mean()),1);deltas.append(float(d))
 print(json.dumps(dict(game=game,A=a.tolist(),B=b.tolist(),meanA=float(a[:,0].mean()),meanB=float(b[:,0].mean()),
 wins=int(np.sum(b[:,0]>a[:,0])),losses=int(np.sum(b[:,0]<a[:,0])),sameCalls=int(np.sum(a[:,1]==b[:,1])),delta=float(d))),flush=True)
print(json.dumps(dict(gate=bool(sum(d>0 for d in deltas)>=3 and np.mean(deltas)>=.05 and min(deltas)>=-.05),
 elapsed=time.monotonic()-start,meanRelative=float(np.mean(deltas)))))
```
