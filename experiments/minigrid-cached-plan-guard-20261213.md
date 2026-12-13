# GGA 15:00 CPU proxy: reason less by validating a cached action plan

**Scope:** [MiniGrid](https://github.com/Farama-Foundation/Minigrid) 3.0.0 / Gymnasium 1.2.2. Four different tasks in one benchmark: Empty, LavaGap, SimpleCrossing and Dynamic Obstacles. Public structured, fully visible symbolic grids with turn-based decisions; **not** image-only, real-time, the four Kaggle samples, or V21. One shared BFS and execution rule, no per-case strategies. A replans each tick; did 10 fresh identical A/A action/reward replays per case in each series. 128-step cap and same inputs/seeds within series. No weights or competitions code reused; no official submission.

**#25895 — next step only.** Reuse plan unless the very next action is blocked or pose deviates. Seeds 8100–8109. Planner calls 352→63 (−82.1%), 40/40 solves both, all three static mean rewards matched. Dynamic-obstacle reward .960625→.933750 (−.026875, exceeds .015 budget), all ten solved but one rollout grew from 7 to 27 steps. **STOP** immediate-only guard. Trace comparison showed several longer trajectories despite successful tasks; blocked upcoming segments were not rechecked.

**# follow-on fullguard, code SHA256 `4e395eb274c7abce68df6ea6bbe3a85d34203155ca403eb44c4911f0cc7d0d91`.** New seeds 9100–9109. B checks all remaining path cells before using cache; A still replans. 384→81 calls (−78.91%), 35.96→10.40 ms cumulative planner+validation process CPU (−71.08% in one sample batch, excluding env/observer; not end-to-end latency). Both arms solved 40/40; 39/40 identical action/reward traces. Dynamic reward .945→.94375 (−.00125); one rollout 7→9 steps. Passes prereg for **further work in this proxy**, not submission promotion. Different seeds across experiments: not a direct causal comparison between the two guards. Next required gate: validate under noisy/partially visible timestamps, then fixed public official harness if exact scored evaluation is available. No next run or V21 official comparison started after these two.


```json
{"game": "MiniGrid-Empty-Random-6x6-v0", "AA": 10, "success": [10, 10], "same_action_trace": 10, "A": [[0.98125, 3.0, 3.0], [0.96875, 5.0, 5.0], [0.96875, 5.0, 5.0], [0.96875, 5.0, 5.0], [0.96875, 5.0, 5.0], [0.975, 4.0, 4.0], [0.9625, 6.0, 6.0], [0.98125, 3.0, 3.0], [0.975, 4.0, 4.0], [0.98125, 3.0, 3.0]], "B": [[0.98125, 1.0, 3.0], [0.96875, 1.0, 5.0], [0.96875, 1.0, 5.0], [0.96875, 1.0, 5.0], [0.96875, 1.0, 5.0], [0.975, 1.0, 4.0], [0.9625, 1.0, 6.0], [0.98125, 1.0, 3.0], [0.975, 1.0, 4.0], [0.98125, 1.0, 3.0]], "reward_mean": [0.9731249999999999, 0.9731249999999999], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-LavaGapS7-v0", "AA": 10, "success": [10, 10], "same_action_trace": 10, "A": [[0.9494897959183674, 11.0, 11.0], [0.9494897959183674, 11.0, 11.0], [0.9540816326530612, 10.0, 10.0], [0.9494897959183674, 11.0, 11.0], [0.9586734693877551, 9.0, 9.0], [0.9540816326530612, 10.0, 10.0], [0.9494897959183674, 11.0, 11.0], [0.9540816326530612, 10.0, 10.0], [0.9586734693877551, 9.0, 9.0], [0.9494897959183674, 11.0, 11.0]], "B": [[0.9494897959183674, 1.0, 11.0], [0.9494897959183674, 1.0, 11.0], [0.9540816326530612, 1.0, 10.0], [0.9494897959183674, 1.0, 11.0], [0.9586734693877551, 1.0, 9.0], [0.9540816326530612, 1.0, 10.0], [0.9494897959183674, 1.0, 11.0], [0.9540816326530612, 1.0, 10.0], [0.9586734693877551, 1.0, 9.0], [0.9494897959183674, 1.0, 11.0]], "reward_mean": [0.9527040816326531, 0.9527040816326531], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-SimpleCrossingS9N1-v0", "AA": 10, "success": [10, 10], "same_action_trace": 10, "A": [[0.9583333333333334, 15.0, 15.0], [0.9583333333333334, 15.0, 15.0], [0.9611111111111111, 14.0, 14.0], [0.9583333333333334, 15.0, 15.0], [0.9611111111111111, 14.0, 14.0], [0.9611111111111111, 14.0, 14.0], [0.9611111111111111, 14.0, 14.0], [0.9611111111111111, 14.0, 14.0], [0.9611111111111111, 14.0, 14.0], [0.9611111111111111, 14.0, 14.0]], "B": [[0.9583333333333334, 1.0, 15.0], [0.9583333333333334, 1.0, 15.0], [0.9611111111111111, 1.0, 14.0], [0.9583333333333334, 1.0, 15.0], [0.9611111111111111, 1.0, 14.0], [0.9611111111111111, 1.0, 14.0], [0.9611111111111111, 1.0, 14.0], [0.9611111111111111, 1.0, 14.0], [0.9611111111111111, 1.0, 14.0], [0.9611111111111111, 1.0, 14.0]], "reward_mean": [0.9602777777777776, 0.9602777777777776], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-Dynamic-Obstacles-Random-6x6-v0", "AA": 10, "success": [10, 10], "same_action_trace": 5, "A": [[0.95625, 7.0, 7.0], [0.9375, 10.0, 10.0], [0.96875, 5.0, 5.0], [0.96875, 5.0, 5.0], [0.9375, 10.0, 10.0], [0.95625, 7.0, 7.0], [0.95625, 7.0, 7.0], [0.96875, 5.0, 5.0], [0.975, 4.0, 4.0], [0.98125, 3.0, 3.0]], "B": [[0.83125, 7.0, 27.0], [0.875, 9.0, 20.0], [0.96875, 1.0, 5.0], [0.96875, 1.0, 5.0], [0.925, 3.0, 12.0], [0.95625, 3.0, 7.0], [0.8875, 5.0, 18.0], [0.96875, 2.0, 5.0], [0.975, 1.0, 4.0], [0.98125, 1.0, 3.0]], "reward_mean": [0.960625, 0.9337499999999999], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"calls": [352.0, 63.0], "saved": 0.8210227272727273, "gate": false, "elapsed": 0.37823315100001764}
```

```python
"""1500 prereg GGA external symbolic proxy, not V21 or official score.
B reuses remaining BFS plan unless actual pose diverges or immediate action is
blocked. A reruns the same BFS at every tick. Four distinct MiniGrid tasks,
same seeds/horizon/observation/cost. 10 exact A/A replays before A/B. Pass
only if >=70% fewer planner calls overall, no case family loses >1 success,
and no mean environment reward drops >.015. Otherwise STOP.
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
 waiting=deque();expected=None;calls=0;total=0.;h=hashlib.sha256()
 for step in range(128):
  pos,m=pos_and_map(obs)
  if not cached or not waiting or pos!=expected or advance(pos,m,waiting[0]) is None:
   waiting=plan(pos,m);calls+=1
  a=waiting.popleft() if waiting else 0
  expected=advance(pos,m,a)
  obs,r,d,c,_=e.step(a); total+=float(r);h.update(bytes([a]));h.update(np.float64(r).tobytes())
  if d or c:break
 e.close();return total,calls,step+1,h.hexdigest()
start=time.monotonic()
games=('MiniGrid-Empty-Random-6x6-v0','MiniGrid-LavaGapS7-v0','MiniGrid-SimpleCrossingS9N1-v0','MiniGrid-Dynamic-Obstacles-Random-6x6-v0')
a2={}
for game in games:
 seeds=range(8100,8110);aa=[run(game,s,False) for s in seeds];again=[run(game,s,False) for s in seeds]
 assert aa==again; a2[game]=(seeds,aa)
losses=[]; reward_gaps=[]; totals=np.zeros(2)
for game,(seeds,a) in a2.items():
 b=[run(game,s,True) for s in seeds]
 ax=np.array([t[:3] for t in a]);bx=np.array([t[:3] for t in b])
 ac,bc=(ax[:,0]>0),(bx[:,0]>0); item=[int(ac.sum()),int(bc.sum())]
 losses.append(item[0]-item[1]); gaps=bx[:,0].mean()-ax[:,0].mean();reward_gaps.append(float(gaps));totals+=[ax[:,1].sum(),bx[:,1].sum()]
 print(json.dumps(dict(game=game,AA=10,success=item,same_action_trace=sum(i[3]==j[3] for i,j in zip(a,b)),A=ax.tolist(),B=bx.tolist(),reward_mean=[float(ax[:,0].mean()),float(bx[:,0].mean())],losses=int(np.sum(ac&~bc)),rescues=int(np.sum(~ac&bc)),timeouts=[int(np.sum(ax[:,2]>=128)),int(np.sum(bx[:,2]>=128))])))
saved=1-totals[1]/totals[0]
print(json.dumps(dict(calls=totals.tolist(),saved=float(saved),gate=bool(saved>=.70 and max(losses)<=1 and min(reward_gaps)>=-.015),elapsed=time.monotonic()-start)))
```

```json
{"game": "MiniGrid-Empty-Random-6x6-v0", "AA": 10, "success": [10, 10], "same_action_trace": 10, "A": [[0.975, 4.0, 4.0], [0.96875, 5.0, 5.0], [0.9875, 2.0, 2.0], [0.9625, 6.0, 6.0], [0.9875, 2.0, 2.0], [0.9625, 6.0, 6.0], [0.96875, 5.0, 5.0], [0.95625, 7.0, 7.0], [0.95625, 7.0, 7.0], [0.98125, 3.0, 3.0]], "B": [[0.975, 1.0, 4.0], [0.96875, 1.0, 5.0], [0.9875, 1.0, 2.0], [0.9625, 1.0, 6.0], [0.9875, 1.0, 2.0], [0.9625, 1.0, 6.0], [0.96875, 1.0, 5.0], [0.95625, 1.0, 7.0], [0.95625, 1.0, 7.0], [0.98125, 1.0, 3.0]], "reward_mean": [0.9706250000000001, 0.9706250000000001], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-LavaGapS7-v0", "AA": 10, "success": [10, 10], "same_action_trace": 10, "A": [[0.9494897959183674, 11.0, 11.0], [0.9494897959183674, 11.0, 11.0], [0.9494897959183674, 11.0, 11.0], [0.9494897959183674, 11.0, 11.0], [0.9494897959183674, 11.0, 11.0], [0.9494897959183674, 11.0, 11.0], [0.9494897959183674, 11.0, 11.0], [0.9494897959183674, 11.0, 11.0], [0.9540816326530612, 10.0, 10.0], [0.9494897959183674, 11.0, 11.0]], "B": [[0.9494897959183674, 1.0, 11.0], [0.9494897959183674, 1.0, 11.0], [0.9494897959183674, 1.0, 11.0], [0.9494897959183674, 1.0, 11.0], [0.9494897959183674, 1.0, 11.0], [0.9494897959183674, 1.0, 11.0], [0.9494897959183674, 1.0, 11.0], [0.9494897959183674, 1.0, 11.0], [0.9540816326530612, 1.0, 10.0], [0.9494897959183674, 1.0, 11.0]], "reward_mean": [0.9499489795918368, 0.9499489795918368], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-SimpleCrossingS9N1-v0", "AA": 10, "success": [10, 10], "same_action_trace": 10, "A": [[0.9611111111111111, 14.0, 14.0], [0.9583333333333334, 15.0, 15.0], [0.9638888888888889, 13.0, 13.0], [0.9583333333333334, 15.0, 15.0], [0.9611111111111111, 14.0, 14.0], [0.9638888888888889, 13.0, 13.0], [0.9583333333333334, 15.0, 15.0], [0.9611111111111111, 14.0, 14.0], [0.9638888888888889, 13.0, 13.0], [0.9611111111111111, 14.0, 14.0]], "B": [[0.9611111111111111, 1.0, 14.0], [0.9583333333333334, 1.0, 15.0], [0.9638888888888889, 1.0, 13.0], [0.9583333333333334, 1.0, 15.0], [0.9611111111111111, 1.0, 14.0], [0.9638888888888889, 1.0, 13.0], [0.9583333333333334, 1.0, 15.0], [0.9611111111111111, 1.0, 14.0], [0.9638888888888889, 1.0, 13.0], [0.9611111111111111, 1.0, 14.0]], "reward_mean": [0.961111111111111, 0.961111111111111], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-Dynamic-Obstacles-Random-6x6-v0", "AA": 10, "success": [10, 10], "same_action_trace": 9, "A": [[0.9625, 6.0, 6.0], [0.89375, 17.0, 17.0], [0.9875, 2.0, 2.0], [0.91875, 13.0, 13.0], [0.9875, 2.0, 2.0], [0.9125, 14.0, 14.0], [0.95, 8.0, 8.0], [0.9, 16.0, 16.0], [0.95625, 7.0, 7.0], [0.98125, 3.0, 3.0]], "B": [[0.9625, 3.0, 6.0], [0.89375, 11.0, 17.0], [0.9875, 1.0, 2.0], [0.91875, 6.0, 13.0], [0.9875, 1.0, 2.0], [0.9125, 10.0, 14.0], [0.95, 5.0, 8.0], [0.9, 9.0, 16.0], [0.94375, 4.0, 9.0], [0.98125, 1.0, 3.0]], "reward_mean": [0.945, 0.94375], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"calls": [384.0, 81.0], "policy_cpu_ns": [35963114.0, 10400137.0], "saving_cpu": 0.7108109992922192, "saved": 0.7890625, "gate": true, "elapsed": 0.5408493570000701}
```

```python
"""Follow-on to #25895: immediate-only cache guard caused dynamic detours.
B change to replan if ANY remaining cell in cached plan is blocked now.
A reactive. New paired seeds 9100:9110, same 4 case families. A/A 10 per
case. GO for independent noisy observation test only if no >.015 mean
reward loss per family, >=70% fewer BFS calls, >25% less CPU time doing
planning+validation, and no success loss >1. Else retire caching without new vision evidence.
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
 waiting=deque();expected=None;calls=0;total=0.;cpu_ns=0;h=hashlib.sha256()
 for step in range(128):
  pos,m=pos_and_map(obs)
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
 seeds=range(9100,9110);aa=[run(game,s,False) for s in seeds];again=[run(game,s,False) for s in seeds]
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
