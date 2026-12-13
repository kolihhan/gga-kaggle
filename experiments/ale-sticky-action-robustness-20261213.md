# GGA 14:30: Atari proxy robustness to standard sticky actions

[GameDojo license](https://github.com/THUSI-Lab/GameDojo/blob/ad2ae8200276ee3bf08261403a92b483ce38c2b1/LICENSE) permits only noncommercial scientific research. We did not admit its source or runtimes as part of this prize-competition research workflow; only inspected license and release metadata, no games run or assets reused. Use existing scored diagnostic instead.

Run #50120, CPU 142.2s. Frozen four SB3 title-specific policies and checksum manifests from [baseline qualification](https://github.com/kolihhan/gga-kaggle/blob/1846cbd609cfe85a61801a5d6d99a994cec5bf3a/experiments/ale-learned-baseline-qualification-20261213.md). Only environment factor: `repeat_action_probability` 0 vs .25 (default v5 in [ALE spec](https://ale.farama.org/env-spec/)); no changes to model or inputs except feedback from intervention. Same seeds 6100–6109, same decisions every tick and maximum 512 decisions, ten real A/A repeats/title identical action/reward hashes. Fixed seeds are paired starts, not identical trajectories after RNG intervention. A no-stick → B sticky: Breakout 16.3→15.3, Pong 6.0→1.9, Seaquest 424→412, Q*bert 4810→4800. Pong drops 68.3%, exceeds 10% tolerance. The deterministic reference is **not robust on all four**. Don't optimize another postprocessing rule on deterministic Atari alone or promote this as evidence for the official V21. This is benchmark sensitivity, not a contestant improvement. No official A/B or GPU run. The setup helper from the qualification was changed only to pass the `sticky` probability to `gym.make`.

```json
{"game": "Breakout", "AA": 10, "A": [[14.0, 512.0], [15.0, 512.0], [19.0, 512.0], [15.0, 512.0], [14.0, 512.0], [17.0, 512.0], [22.0, 512.0], [15.0, 512.0], [15.0, 512.0], [17.0, 512.0]], "B": [[12.0, 512.0], [13.0, 512.0], [14.0, 512.0], [18.0, 512.0], [14.0, 512.0], [23.0, 512.0], [14.0, 512.0], [19.0, 512.0], [13.0, 512.0], [13.0, 512.0]], "meanA": 16.3, "meanB": 15.3, "wins": 3, "losses": 6, "delta": -0.06134969325153374, "elapsed": 36.864256120000164}
{"game": "Pong", "AA": 10, "A": [[6.0, 512.0], [6.0, 512.0], [6.0, 512.0], [6.0, 512.0], [6.0, 512.0], [6.0, 512.0], [6.0, 512.0], [6.0, 512.0], [6.0, 512.0], [6.0, 512.0]], "B": [[3.0, 512.0], [6.0, 512.0], [-2.0, 512.0], [2.0, 512.0], [1.0, 512.0], [2.0, 512.0], [6.0, 512.0], [-2.0, 512.0], [2.0, 512.0], [1.0, 512.0]], "meanA": 6.0, "meanB": 1.9, "wins": 0, "losses": 8, "delta": -0.6833333333333332, "elapsed": 71.80345258000011}
{"game": "Seaquest", "AA": 10, "A": [[420.0, 512.0], [420.0, 512.0], [420.0, 512.0], [420.0, 512.0], [420.0, 512.0], [420.0, 512.0], [440.0, 512.0], [420.0, 512.0], [440.0, 512.0], [420.0, 512.0]], "B": [[420.0, 512.0], [420.0, 512.0], [420.0, 512.0], [420.0, 512.0], [440.0, 512.0], [380.0, 512.0], [440.0, 512.0], [420.0, 512.0], [340.0, 512.0], [420.0, 512.0]], "meanA": 424.0, "meanB": 412.0, "wins": 1, "losses": 2, "delta": -0.02830188679245283, "elapsed": 106.5700066280001}
{"game": "Qbert", "AA": 10, "A": [[4850.0, 512.0], [4850.0, 512.0], [4525.0, 512.0], [4825.0, 512.0], [4850.0, 512.0], [4850.0, 512.0], [4850.0, 512.0], [4825.0, 512.0], [4850.0, 512.0], [4825.0, 512.0]], "B": [[4850.0, 512.0], [4850.0, 512.0], [4525.0, 512.0], [4725.0, 512.0], [4850.0, 512.0], [4850.0, 512.0], [4850.0, 512.0], [4825.0, 512.0], [4850.0, 512.0], [4825.0, 512.0]], "meanA": 4810.0, "meanB": 4800.0, "wins": 0, "losses": 1, "delta": -0.002079002079002079, "elapsed": 142.18830082299996}
{"robust": false, "elapsed": 142.18848728800003}
```

```python
"""Prereg 14:30: GameDojo noncommercial, excluded from prize-targeted program.
Determine if old nonsticky Atari result is stable under standard sticky actions
prob=.25 (only environment change). Frozen policies and full decision rate,
matched seeds 6100:6110, 512 steps. 10 A/A repeats/game. Proxy robustness only:
if any title loses >10% vs nonsticky, do not use deterministic configuration
as general evidence. Otherwise retain as screening tool, not V21. Cap 240s.
"""
from base import *
@torch.inference_mode()
def play(env,m,seed):
 rr=np.random.default_rng(seed); ob,_=env.reset(seed=seed)
 names=env.unwrapped.get_action_meanings()
 if 'FIRE' in names:
  ob,_,done,cut,_=env.step(names.index('FIRE'))
  if done or cut: ob,_=env.reset(seed=seed)
 stack=np.repeat(ob[None],4,axis=0); score=0.; h=hashlib.sha256()
 for step in range(512):
  p=torch.softmax(m(torch.from_numpy(stack[None]).float()/255),dim=1)[0].numpy()
  action=min(int(np.searchsorted(np.cumsum(p),rr.random())),len(p)-1)
  ob,r,d,c,_=env.step(action); score+=float(r);h.update(bytes([action]));h.update(np.float64(r).tobytes())
  stack=np.concatenate((stack[1:],ob[None]),axis=0)
  if d or c:break
 return score,step+1,h.hexdigest()
start=time.monotonic(); seeds=range(6100,6110); dts=[]
for game in ('Breakout','Pong','Seaquest','Qbert'):
 ea,m=setup(game,0.); eb,_=setup(game,.25)
 A=[play(ea,m,s) for s in seeds]; A2=[play(ea,m,s) for s in seeds];assert A==A2
 B=[play(eb,m,s) for s in seeds]
 ax,bx=np.array([t[:2] for t in A]),np.array([t[:2] for t in B])
 d=(bx[:,0].mean()-ax[:,0].mean())/max(1,abs(ax[:,0].mean()))
 dts.append(float(d)); ea.close(); eb.close()
 print(json.dumps(dict(game=game,AA=10,A=ax.tolist(),B=bx.tolist(),meanA=float(ax[:,0].mean()),meanB=float(bx[:,0].mean()),
 wins=int(np.sum(bx[:,0]>ax[:,0])),losses=int(np.sum(bx[:,0]<ax[:,0])),delta=float(d),elapsed=time.monotonic()-start)),flush=True)
print(json.dumps(dict(robust=all(d>=-.10 for d in dts),elapsed=time.monotonic()-start)))
```
