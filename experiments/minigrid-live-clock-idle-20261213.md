# GGA CPU #24863: cache against a clock that advances during planning

2026-12-13 16:00 MYT. No Codex, GPU, Kaggle dispatch or submission. Four MiniGrid RGB proxy cases, noisy pixel input with same known sprite templates in both arms; not official sample games nor V21. Every fresh BFS incurs one artificial simulator idle tick (not measured inference latency); cached valid steps avoid this tick. Both arms use the same immediate visual safety check before moving. MiniGrid 3.0.0, Gymnasium 1.2.2. Source SHA256 6d06a3dbfbef31be3519f2d0b1d29166fdc8b44ac99e238c5cd9dd27ef077c03. Paired new seeds 15100–15109. Each game had 10 identical same-seed A/A action and reward traces. Verified on companion seeds that action 6 advances exactly 1 simulator step and does not change decoded pose.

**Discarded runs.** #53436 initially returned a nominal pass (3/4 navigated, dynamic 0/10 in each arm, 9 collisions each); #87134 with immediate motion veto still scored dynamic 0/10 in both (10 timeouts each, 149 vetoes each). Source inspection found DynamicObstacles has Discrete(3) and silently remaps out-of-space 6 to turn-left, unlike the other three cases. Those measurements are invalid for idle latency; neither is a cache gain or failure. The adapter exposes the canonical no-op uniformly before any comparison and tests the resulting transition in all four cases. Corrected experiment above does not reuse their seeds.

| Case | Success A → B | Reward A → B |
|---|---:|---:|
| Empty | 10 → 10 | .9350 → .96125 |
| LavaGap | 10 → 10 | .90816 → .94949 |
| SimpleCrossing | 10 → 10 | .92111 → .95778 |
| Dynamic Obstacles | 10 → 10 | .84250 → .87625 |

0 completion rescues, 0 regressions, 0 timeouts. Planning idle ticks 420→98 (−76.67%), shared pre-execution movement vetoes 12→7; total policy CPU including RGB decode, planning, guard, and second decode for forward actions 171.13→131.52 ms (−23.15%, excludes simulator/renderer). PASS the proxy gate; score rewards earlier finish mechanically. This is one benchmark family and one assumed latency model, not real-time transfer, an official score, or a submit decision. Next qualify an independent public live game with verified timing and task score; not opened. Don't keep retuning these grids.

```jsonl
{"game": "MiniGrid-Empty-Random-6x6-v0", "AA": 10, "success": [10, 10], "same_action_trace": 0, "A": [[0.925, 6.0, 12.0], [0.9375, 5.0, 10.0], [0.95, 4.0, 8.0], [0.925, 6.0, 12.0], [0.9625, 3.0, 6.0], [0.925, 6.0, 12.0], [0.9125, 7.0, 14.0], [0.9375, 5.0, 10.0], [0.9125, 7.0, 14.0], [0.9625, 3.0, 6.0]], "B": [[0.95625, 1.0, 7.0], [0.9625, 1.0, 6.0], [0.96875, 1.0, 5.0], [0.95625, 1.0, 7.0], [0.975, 1.0, 4.0], [0.95625, 1.0, 7.0], [0.95, 1.0, 8.0], [0.9625, 1.0, 6.0], [0.95, 1.0, 8.0], [0.975, 1.0, 4.0]], "per_seed": [15100, 15101, 15102, 15103, 15104, 15105, 15106, 15107, 15108, 15109], "vetoes": [0, 0], "reward_mean": [0.9349999999999999, 0.9612499999999999], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-LavaGapS7-v0", "AA": 10, "success": [10, 10], "same_action_trace": 0, "A": [[0.9081632653061225, 10.0, 20.0], [0.9173469387755102, 9.0, 18.0], [0.8989795918367347, 11.0, 22.0], [0.9173469387755102, 9.0, 18.0], [0.8989795918367347, 11.0, 22.0], [0.9173469387755102, 9.0, 18.0], [0.9173469387755102, 9.0, 18.0], [0.9081632653061225, 10.0, 20.0], [0.8989795918367347, 11.0, 22.0], [0.8989795918367347, 11.0, 22.0]], "B": [[0.9494897959183674, 1.0, 11.0], [0.9540816326530612, 1.0, 10.0], [0.9448979591836735, 1.0, 12.0], [0.9540816326530612, 1.0, 10.0], [0.9448979591836735, 1.0, 12.0], [0.9540816326530612, 1.0, 10.0], [0.9540816326530612, 1.0, 10.0], [0.9494897959183674, 1.0, 11.0], [0.9448979591836735, 1.0, 12.0], [0.9448979591836735, 1.0, 12.0]], "per_seed": [15100, 15101, 15102, 15103, 15104, 15105, 15106, 15107, 15108, 15109], "vetoes": [0, 0], "reward_mean": [0.9081632653061226, 0.9494897959183675], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-SimpleCrossingS9N1-v0", "AA": 10, "success": [10, 10], "same_action_trace": 0, "A": [[0.9166666666666666, 15.0, 30.0], [0.9222222222222223, 14.0, 28.0], [0.9222222222222223, 14.0, 28.0], [0.9277777777777778, 13.0, 26.0], [0.9277777777777778, 13.0, 26.0], [0.9222222222222223, 14.0, 28.0], [0.9166666666666666, 15.0, 30.0], [0.9166666666666666, 15.0, 30.0], [0.9166666666666666, 15.0, 30.0], [0.9222222222222223, 14.0, 28.0]], "B": [[0.9555555555555556, 1.0, 16.0], [0.9583333333333334, 1.0, 15.0], [0.9583333333333334, 1.0, 15.0], [0.9611111111111111, 1.0, 14.0], [0.9611111111111111, 1.0, 14.0], [0.9583333333333334, 1.0, 15.0], [0.9555555555555556, 1.0, 16.0], [0.9555555555555556, 1.0, 16.0], [0.9555555555555556, 1.0, 16.0], [0.9583333333333334, 1.0, 15.0]], "per_seed": [15100, 15101, 15102, 15103, 15104, 15105, 15106, 15107, 15108, 15109], "vetoes": [0, 0], "reward_mean": [0.9211111111111112, 0.957777777777778], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-Dynamic-Obstacles-Random-6x6-v0", "AA": 10, "success": [10, 10], "same_action_trace": 0, "A": [[0.825, 14.0, 28.0], [0.8, 16.0, 32.0], [0.825, 14.0, 28.0], [0.9125, 7.0, 14.0], [0.925, 6.0, 12.0], [0.7125, 23.0, 46.0], [0.7875, 17.0, 34.0], [0.7875, 17.0, 34.0], [0.8875, 9.0, 18.0], [0.9625, 3.0, 6.0]], "B": [[0.88125, 7.0, 19.0], [0.9, 5.0, 16.0], [0.85625, 8.0, 23.0], [0.95, 2.0, 8.0], [0.93125, 4.0, 11.0], [0.825, 9.0, 28.0], [0.6812499999999999, 20.0, 51.0], [0.84375, 9.0, 25.0], [0.91875, 3.0, 13.0], [0.975, 1.0, 4.0]], "per_seed": [15100, 15101, 15102, 15103, 15104, 15105, 15106, 15107, 15108, 15109], "vetoes": [12, 7], "reward_mean": [0.8425, 0.8762500000000001], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"calls": [420.0, 98.0], "idle_ticks": [420.0, 98.0], "policy_cpu_ns": [171133980.0, 131523902.0], "saving_cpu": 0.23145653481558714, "saved": 0.7666666666666666, "gate": true, "elapsed": 2.966424067999924}
```

```python


"""GGA #24863. Correct shared simulator adapter before interpreting #53436 and
#87134: one environment silently rewrites out-of-space action 6 to turn left.
Expose canonical MiniGrid no-op in the action space for all environments;
verify NOOP advances a tick but preserves decoded pose on companion starts.
Same action space/A-B policy; both include the same pre-execution guard.
Fresh seeds 15100..15109, ten AA per case, same preregistered thresholds:
A >=6 wins each, <=1 net lost win and .015 reward loss per case, and >=50%
fewer idle planner ticks. If passes, next use a distinct real-time environment,
never present this synthetic single-tick cost as observed GGA latency.
"""
import time,json,hashlib
from collections import deque
import numpy as np,gymnasium as gym,minigrid
from minigrid.wrappers import RGBImgObsWrapper
from minigrid.core.grid import Grid
from minigrid.core.world_object import Wall, Ball, Lava, Goal, Floor
from minigrid.core.constants import COLOR_NAMES, OBJECT_TO_IDX as I
T = 8
templates=[]; labels=[]
for obj in [None,Lava(),Goal()] + [ cls(color) for cls in (Wall,Ball,Floor) for color in COLOR_NAMES ]:
 for orientation in ([None,0,1,2,3] if obj is None or isinstance(obj,Floor) else [None]):
  templates.append(Grid.render_tile(obj,orientation,False,T).ravel())
  labels.append((I['agent'] if orientation is not None else I['empty'] if obj is None else I[obj.type],orientation))
templates=np.array(templates,dtype=np.float32)
norm=(templates**2).sum(1)
from minigrid.core.constants import OBJECT_TO_IDX as I
directions=((1,0),(0,1),(-1,0),(0,-1));safe={I['empty'],I['goal'],I['agent'],I['floor']}
def pos_and_map(image):
 h,w,_=image.shape
 tiles=image.reshape(h//T,T,w//T,T,3).transpose(0,2,1,3,4).reshape((h//T)*(w//T),-1)
 estimates=np.argmin(norm-2.*(tiles@templates.T),axis=1)
 values=np.array([labels[i][0] for i in estimates]).reshape(h//T,w//T).T
 coords=np.argwhere(values==I['agent'])
 assert len(coords)==1, ("ambiguous RGB pose",coords)
 x,y=coords[0].tolist(); return (x,y,labels[estimates[y*(w//T)+x]][1]),values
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
 raw=gym.make(name,highlight=False)
 raw.unwrapped.action_space=gym.spaces.Discrete(7)
 e=RGBImgObsWrapper(raw,tile_size=T)
 check,_=e.reset(seed=seed+901000); p,_=pos_and_map(check['image'].astype(np.float32))
 after,_,done,truncated,_=e.step(6); after_p,_=pos_and_map(after['image'].astype(np.float32))
 assert p==after_p and raw.unwrapped.step_count==1 and not done and not truncated,(name,p,after_p)
 obs,_=e.reset(seed=seed)
 waiting=deque();expected=None;calls=0;total=0.;cpu_ns=0;h=hashlib.sha256(); idle=0; steps=0; veto=0
 rng=np.random.default_rng(seed+87911)
 def act(a):
  nonlocal steps,obs,total
  obs,r,d,c,_=e.step(a);total+=float(r);steps+=1;h.update(bytes([a]));h.update(np.float64(r).tobytes())
  return bool(d or c or steps>=128)
 while steps<128:
  pixels=np.clip(obs['image'].astype(np.float32)+rng.normal(0,8,obs['image'].shape).astype(np.float32),0,255)
  t=time.process_time_ns();pos,m=pos_and_map(pixels)
  replan=not cached or not waiting or pos!=expected or not clear_path(pos,m,waiting)
  if replan:
   waiting=plan(pos,m);calls+=1
  a=waiting.popleft() if waiting else 0
  expected=advance(pos,m,a);cpu_ns+=time.process_time_ns()-t
  if replan:
   idle+=1
   if act(6): break
  if a==2:
   t=time.process_time_ns()
   fresh=np.clip(obs['image'].astype(np.float32)+rng.normal(0,8,obs['image'].shape).astype(np.float32),0,255)
   q,m2=pos_and_map(fresh)
   ok=advance(q,m2,a) is not None
   cpu_ns+=time.process_time_ns()-t
   if not ok:
    a=6; veto+=1; waiting.clear(); expected=q
  if act(a):break
 e.close();return total,calls,steps,h.hexdigest(),cpu_ns,idle,veto
start=time.monotonic()
games=('MiniGrid-Empty-Random-6x6-v0','MiniGrid-LavaGapS7-v0','MiniGrid-SimpleCrossingS9N1-v0','MiniGrid-Dynamic-Obstacles-Random-6x6-v0')
a2={}
for game in games:
 seeds=range(15100,15110);aa=[run(game,s,False) for s in seeds];again=[run(game,s,False) for s in seeds]
 assert [r[:4] for r in aa]==[r[:4] for r in again]; a2[game]=(seeds,aa)
losses=[]; baseline_wins=[]; reward_gaps=[]; totals=np.zeros(2);idles=np.zeros(2);elapsed_cpu=np.zeros(2)
for game,(seeds,a) in a2.items():
 b=[run(game,s,True) for s in seeds]
 ax=np.array([t[:3] for t in a]);bx=np.array([t[:3] for t in b])
 ac,bc=(ax[:,0]>0),(bx[:,0]>0); item=[int(ac.sum()),int(bc.sum())]
 baseline_wins.append(item[0])
 losses.append(item[0]-item[1]); gaps=bx[:,0].mean()-ax[:,0].mean();reward_gaps.append(float(gaps));totals+=[ax[:,1].sum(),bx[:,1].sum()]
 idles += [sum(r[5] for r in a),sum(r[5] for r in b)]
 elapsed_cpu += [sum(r[4] for r in a),sum(r[4] for r in b)]
 print(json.dumps(dict(game=game,AA=10,success=item,same_action_trace=sum(i[3]==j[3] for i,j in zip(a,b)),A=ax.tolist(),B=bx.tolist(),per_seed=list(seeds),vetoes=[sum(row[6] for row in arm) for arm in (a,b)],reward_mean=[float(ax[:,0].mean()),float(bx[:,0].mean())],losses=int(np.sum(ac&~bc)),rescues=int(np.sum(~ac&bc)),timeouts=[int(np.sum(ax[:,2]>=128)),int(np.sum(bx[:,2]>=128))])))
saved=1-totals[1]/totals[0]
ratio=1-elapsed_cpu[1]/elapsed_cpu[0]
print(json.dumps(dict(calls=totals.tolist(),idle_ticks=idles.tolist(),policy_cpu_ns=elapsed_cpu.tolist(),saving_cpu=float(ratio),saved=float(saved),gate=bool(min(baseline_wins)>=6 and 1-idles[1]/idles[0]>=.50 and max(losses)<=1 and min(reward_gaps)>=-.015),elapsed=time.monotonic()-start)))


```
