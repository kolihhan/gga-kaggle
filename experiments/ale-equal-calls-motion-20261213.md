# GGA Atari motion-triggered scheduling diagnostic
 
[Qualification and checkpoint provenance](ale-learned-baseline-qualification-20261213.md). Real scored gameplay in four Atari environments, title-specific frozen PPO policies and no title-specific scheduler rules; not GGA / V21. Same seeds 2100–2103, 512 decisions, guaranteed one call per complete two-tick block. Fixed phase A; B defers the first decision's inference to second only if mean grayscale change <2. Restarted A in all 16 pairs with identical score/call/step results; 40 full-rate same-seed pairs in previous separate qualification, not 10 repeats of this scheduler treatment. Pass proxy only if >=3 games improve, mean relative increase >=5%, no game loses >5%. Stop otherwise. Relative deltas use A score magnitude floor 1 for each game; not combined official score. Same Gymnasium and CPU configuration, session 89309. `base.py` is the earlier archived qualification script through (not including) the top-level start marker.
 
```json
{"mean_relative":-0.3109589226106192,"wins":1,"exactCalls":14}
{"game": "Breakout", "A": [[14.0, 256, 512], [12.0, 256, 512], [15.0, 256, 512], [11.0, 256, 512]], "B": [[13.0, 256, 512], [13.0, 256, 512], [12.0, 256, 512], [15.0, 256, 512]], "mean_A": 13.0, "mean_B": 13.25, "relative": 0.019230769230769232, "elapsed": 20.30188977700027}
{"game": "Pong", "A": [[-2.0, 256, 512], [-1.0, 256, 512], [0.0, 256, 512], [-1.0, 256, 512]], "B": [[-1.0, 256, 512], [-3.0, 256, 512], [-1.0, 256, 512], [-1.0, 256, 512]], "mean_A": -1.0, "mean_B": -1.5, "relative": -0.5, "elapsed": 30.776820197000234}
{"game": "Seaquest", "A": [[400.0, 256, 512], [420.0, 256, 512], [400.0, 256, 512], [400.0, 256, 512]], "B": [[380.0, 256, 512], [420.0, 256, 512], [420.0, 256, 512], [260.0, 256, 512]], "mean_A": 405.0, "mean_B": 370.0, "relative": -0.08641975308641975, "elapsed": 42.235510416000125}
{"game": "Qbert", "A": [[700.0, 256, 512], [4700.0, 256, 512], [1950.0, 256, 512], [1000.0, 256, 512]], "B": [[675.0, 192, 385], [675.0, 255, 511], [825.0, 256, 512], [525.0, 256, 512]], "mean_A": 2087.5, "mean_B": 675.0, "relative": -0.6766467065868264, "elapsed": 53.735384175000036}
```
 
```python
"""B changes only position of 1 inference inside each block of 2 decisions.
A always computes on first; B defers low-motion first steps to second, uses
same last action on other ticks. First block always infer immediately.
Pass only if >=3/4 games improve and mean relative gain >=5%, no game worse
than -5%; compute actual call counts and show any cutoff/mismatch.
"""
from base import *
@torch.inference_mode()
def try_arm(e,m,seed,adaptive):
 rng=np.random.default_rng(seed); ob,_=e.reset(seed=seed)
 meanings=e.unwrapped.get_action_meanings()
 if 'FIRE' in meanings:
  ob,_,done,cut,_=e.step(meanings.index('FIRE'))
  if done or cut: ob,_=e.reset(seed=seed)
 frames=np.repeat(ob[None],4,axis=0); points=0.; count=0; defer=False; action=0
 for tick in range(512):
  if tick%2==0:
   motion=np.mean(np.abs(frames[-1].astype(np.int16)-frames[-2].astype(np.int16)))
   defer=bool(adaptive and tick and motion<2)
  if bool(tick%2)==defer:
   prob=torch.softmax(m(torch.from_numpy(frames[None]).float()/255),1)[0].numpy()
   action=min(len(prob)-1,int(np.searchsorted(np.cumsum(prob),rng.random())));count+=1
  ob,r,term,trunc,_=e.step(action)
  points+=float(r);frames=np.concatenate((frames[1:],ob[None]),axis=0)
  if term or trunc:break
 return points,count,tick+1
t=time.monotonic()
for game in ("Breakout","Pong","Seaquest","Qbert"):
 e,m=setup(game)
 A=[try_arm(e,m,s,False) for s in range(2100,2104)]
 A2=[try_arm(e,m,s,False) for s in range(2100,2104)]
 assert A==A2
 B=[try_arm(e,m,s,True) for s in range(2100,2104)]
 am=np.mean([x[0] for x in A]); bm=np.mean([x[0] for x in B])
 print(json.dumps(dict(game=game,A=A,B=B,mean_A=am,mean_B=bm,relative=(bm-am)/max(abs(am),1.),elapsed=time.monotonic()-t)),flush=True);e.close()

```