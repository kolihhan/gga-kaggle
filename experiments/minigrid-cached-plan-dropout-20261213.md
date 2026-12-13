# GGA CPU proxy #74251: whole-path cache under partial observations

Run 2026-12-13 15:30 MYT. Direct local CPU, no Codex/GPU/Kaggle. MiniGrid 3.0.0, Gymnasium 1.2.2. Four MiniGrid cases, not official sample games or V21. Same seeded coordinate masks (30% per frame, preserve pose/goal); both arms use last observed tiles with initially unknown tiles impassable. Paired fresh seeds 11100–11109; 10/10 A/A exact action/reward traces in each game. Plan and then code frozen before result, source SHA256 6daac7b716c89397d2af79b1c03f84f61b18edaddff53841ee9081c19b4411f0.

| Case | Reactive wins → cache wins | Mean reward A → B | Identical action/reward traces |
|---|---:|---:|---:|
| Empty | 10 → 10 | .9650 → .960625 | 9/10 |
| LavaGap | 10 → 10 | .940306 → .938469 | 8/10 |
| SimpleCrossing | 10 → 10 | .954444 → .953056 | 6/10 |
| Dynamic Obstacles | 8 → 8 | .563125 → .56125 | 9/10 |

Both win 38/40, 0 rescued/0 regressions on completion, 0 timeouts. BFS calls 419 → 104 (−75.18%). Planning + guard CPU 37.70 ms → 9.05 ms (−76.01% across 40, excludes sensing/step); total observed test execution 0.522 s. B pays slight detour cost; shared failures on seeds 11102 and 11106 are -1 collision penalties under stale state, not fixed by cache. Largest mean reward cost .004375 vs predeclared .015. Pass proxy thresholds. This only qualifies testing under realistic visual extraction and decision latency, not inclusion in V21 or a submission. Exact same input *process* does not imply identical frames after policies diverge. Small sample, no proof of performance across other games or real-time interactions.

```jsonl
{"game": "MiniGrid-Empty-Random-6x6-v0", "AA": 10, "success": [10, 10], "same_action_trace": 9, "A": [[0.9375, 10.0, 10.0], [0.9875, 2.0, 2.0], [0.9375, 10.0, 10.0], [0.96875, 5.0, 5.0], [0.95625, 7.0, 7.0], [0.975, 4.0, 4.0], [0.96875, 5.0, 5.0], [0.975, 4.0, 4.0], [0.98125, 3.0, 3.0], [0.9625, 6.0, 6.0]], "B": [[0.9375, 2.0, 10.0], [0.9875, 1.0, 2.0], [0.9375, 3.0, 10.0], [0.96875, 1.0, 5.0], [0.95625, 1.0, 7.0], [0.975, 1.0, 4.0], [0.96875, 1.0, 5.0], [0.975, 1.0, 4.0], [0.98125, 1.0, 3.0], [0.91875, 2.0, 13.0]], "reward_mean": [0.9650000000000001, 0.960625], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-LavaGapS7-v0", "AA": 10, "success": [10, 10], "same_action_trace": 8, "A": [[0.9494897959183674, 11.0, 11.0], [0.9403061224489796, 13.0, 13.0], [0.9494897959183674, 11.0, 11.0], [0.9403061224489796, 13.0, 13.0], [0.9219387755102041, 17.0, 17.0], [0.9403061224489796, 13.0, 13.0], [0.9403061224489796, 13.0, 13.0], [0.9403061224489796, 13.0, 13.0], [0.9403061224489796, 13.0, 13.0], [0.9403061224489796, 13.0, 13.0]], "B": [[0.9357142857142857, 1.0, 14.0], [0.9403061224489796, 2.0, 13.0], [0.9448979591836735, 1.0, 12.0], [0.9403061224489796, 3.0, 13.0], [0.9219387755102041, 6.0, 17.0], [0.9403061224489796, 2.0, 13.0], [0.9403061224489796, 2.0, 13.0], [0.9403061224489796, 3.0, 13.0], [0.9403061224489796, 2.0, 13.0], [0.9403061224489796, 2.0, 13.0]], "reward_mean": [0.9403061224489797, 0.9384693877551022], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-SimpleCrossingS9N1-v0", "AA": 10, "success": [10, 10], "same_action_trace": 6, "A": [[0.9555555555555556, 16.0, 16.0], [0.9555555555555556, 16.0, 16.0], [0.9527777777777777, 17.0, 17.0], [0.9555555555555556, 16.0, 16.0], [0.9527777777777777, 17.0, 17.0], [0.9555555555555556, 16.0, 16.0], [0.9638888888888889, 13.0, 13.0], [0.9527777777777777, 17.0, 17.0], [0.9472222222222222, 19.0, 19.0], [0.9527777777777777, 17.0, 17.0]], "B": [[0.9527777777777777, 2.0, 17.0], [0.95, 2.0, 18.0], [0.9527777777777777, 3.0, 17.0], [0.9527777777777777, 3.0, 17.0], [0.9527777777777777, 2.0, 17.0], [0.9555555555555556, 3.0, 16.0], [0.9611111111111111, 1.0, 14.0], [0.9527777777777777, 2.0, 17.0], [0.9472222222222222, 5.0, 19.0], [0.9527777777777777, 3.0, 17.0]], "reward_mean": [0.9544444444444444, 0.9530555555555555], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-Dynamic-Obstacles-Random-6x6-v0", "AA": 10, "success": [8, 8], "same_action_trace": 9, "A": [[0.9, 16.0, 16.0], [0.9875, 2.0, 2.0], [-1.0, 8.0, 8.0], [0.96875, 5.0, 5.0], [0.86875, 21.0, 21.0], [0.975, 4.0, 4.0], [-1.0, 2.0, 2.0], [0.975, 4.0, 4.0], [0.98125, 3.0, 3.0], [0.975, 4.0, 4.0]], "B": [[0.88125, 9.0, 19.0], [0.9875, 1.0, 2.0], [-1.0, 5.0, 8.0], [0.96875, 1.0, 5.0], [0.86875, 15.0, 21.0], [0.975, 2.0, 4.0], [-1.0, 2.0, 2.0], [0.975, 1.0, 4.0], [0.98125, 1.0, 3.0], [0.975, 3.0, 4.0]], "reward_mean": [0.563125, 0.56125], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"calls": [419.0, 104.0], "policy_cpu_ns": [37702094.0, 9045663.0], "saving_cpu": 0.760075315710581, "saved": 0.7517899761336515, "gate": true, "elapsed": 0.5224276429999009}
```

```python

"""GGA #74251. Hypothesis: the frozen full-path guard retains its planning
savings without score losses when occupancy is stale. Both policies receive the same
per-seed, per-tick 30% tile dropout (last recognized value; unknown initially impassable).
Pose and goal remain available, no game-specific policies, fresh seeds 11100..11109.
Compare reactive BFS to exactly the frozen cache guard, with agreement of 10 A/A starts
per family. Advance only if >=70% fewer BFS calls, >=25% planner CPU saved, no >1 lost
success or >0.015 mean reward loss per family; otherwise stop symbolic-cache
promotion and do not tune the dropout cohort. Other sensing cost excluded.
"""
import time,json,hashlib
from collections import deque
import numpy as np,gymnasium as gym,minigrid
from minigrid.wrappers import FullyObsWrapper
from minigrid.core.constants import OBJECT_TO_IDX as I
directions=((1,0),(0,1),(-1,0),(0,-1));safe={I['empty'],I['goal'],I['agent'],I['floor']}
def pos_and_map(obs):
 m=obs['image'][:,:,0]
 x,y=np.argwhere(m==I['agent'])[0].tolist(); return (x,y,int(obs['direction'])),m
def advance(s,m,a):
 x,y,d=s
 if a==0:return x,y,(d-1)%4
 if a==1:return x,y,(d+1)%4
 i,j=directions[d];nx,ny=x+i,y+j
 if 0<=nx<m.shape[0] and 0<=ny<m.shape[1] and int(m[nx,ny]) in safe: return nx,ny,d
 return None
def clear_path(s,m,queue):
 for action in queue:
  s=advance(s,m,action)
  if s is None:return False
 return True
def plan(s,m):
 todo=deque([(s,[])]);seen={s}
 while todo:
  u,path=todo.popleft()
  if int(m[u[0],u[1]])==I['goal']:return deque(path)
  for a in (2,0,1):
   v=advance(u,m,a)
   if v is not None and v not in seen:
    seen.add(v);todo.append((v,path+[a]))
 return deque()
def run(name,seed,cached):
 e=FullyObsWrapper(gym.make(name));obs,_=e.reset(seed=seed)
 waiting=deque();expected=None;calls=0;total=0.;cpu_ns=0;h=hashlib.sha256(); remembered=None
 rng=np.random.default_rng(seed+277452)
 for step in range(128):
  pos,raw=pos_and_map(obs)
  if remembered is None: remembered=np.full_like(raw,I['unseen'])
  show=(rng.random(raw.shape)>=.30)|(raw==I['agent'])|(raw==I['goal'])
  remembered[show]=raw[show]
  m=remembered
  t=time.process_time_ns()
  if not cached or not waiting or pos!=expected or not clear_path(pos,m,waiting):
   waiting=plan(pos,m);calls+=1
  a=waiting.popleft() if waiting else 0
  expected=advance(pos,m,a);cpu_ns+=time.process_time_ns()-t
  obs,r,d,c,_=e.step(a); total+=float(r);h.update(bytes([a]));h.update(np.float64(r).tobytes())
  if d or c:break
 e.close();return total,calls,step+1,h.hexdigest(),cpu_ns
start=time.monotonic()
games=('MiniGrid-Empty-Random-6x6-v0','MiniGrid-LavaGapS7-v0','MiniGrid-SimpleCrossingS9N1-v0','MiniGrid-Dynamic-Obstacles-Random-6x6-v0')
a2={}
for game in games:
 seeds=range(11100,11110);aa=[run(game,s,False) for s in seeds];again=[run(game,s,False) for s in seeds]
 assert [r[:4] for r in aa]==[r[:4] for r in again]; a2[game]=(seeds,aa)
losses=[]; reward_gaps=[]; totals=np.zeros(2);elapsed_cpu=np.zeros(2)
for game,(seeds,a) in a2.items():
 b=[run(game,s,True) for s in seeds]
 ax=np.array([t[:3] for t in a]);bx=np.array([t[:3] for t in b])
 ac,bc=(ax[:,0]>0),(bx[:,0]>0); item=[int(ac.sum()),int(bc.sum())]
 losses.append(item[0]-item[1]); gaps=bx[:,0].mean()-ax[:,0].mean();reward_gaps.append(float(gaps));totals+=[ax[:,1].sum(),bx[:,1].sum()]
 elapsed_cpu += [sum(r[4] for r in a),sum(r[4] for r in b)]
 print(json.dumps(dict(game=game,AA=10,success=item,same_action_trace=sum(i[3]==j[3] for i,j in zip(a,b)),A=ax.tolist(),B=bx.tolist(),reward_mean=[float(ax[:,0].mean()),float(bx[:,0].mean())],losses=int(np.sum(ac&~bc)),rescues=int(np.sum(~ac&bc)),timeouts=[int(np.sum(ax[:,2]>=128)),int(np.sum(bx[:,2]>=128))])))
saved=1-totals[1]/totals[0]
ratio=1-elapsed_cpu[1]/elapsed_cpu[0]
print(json.dumps(dict(calls=totals.tolist(),policy_cpu_ns=elapsed_cpu.tolist(),saving_cpu=float(ratio),saved=float(saved),gate=bool(ratio>=.25 and saved>=.70 and max(losses)<=1 and min(reward_gaps)>=-.015),elapsed=time.monotonic()-start)))

```
