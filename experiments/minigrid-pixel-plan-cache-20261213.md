# GGA CPU proxy #38416: whole-path cache with noisy RGB frames

Direct CPU; fresh seeds 12100–12109; four public MiniGrid cases; not official GGA or V21. Gemini/GPU/Codex not used. Dependency versions as in the stale-observation probe. Same noisy images process and same template decoder for both arms; only B caches the path. Infer pose/heading and occupancy from RGB (no symbolic fields used). Built-in 8px MiniGrid tile templates are available up front and matching known sprites is intentionally easy; not a transferable perception system. See frozen decision gate in code. Initial import-order typo prevented any experiment before inference; fixed before paired launch. Executed source SHA256 cf2932ea57c27a427f56775de7b6aef0241a15e08f3f41869ad33a50fe19cb12.

40/40 paired successes each, 0 rescues, 0 regressions and 0 timeouts. A/A actions and reward bit-exact 10 starts per case. A/B action/reward identical 39/40; Dynamic Obstacles reward mean .955625→.960625; others unchanged. BFS calls 359→58 (−83.84%); CPU including RGB decoding and guard 73.10→39.99 ms across 40 (−45.29%, excludes frame generation/noise and simulator), gate passed. One different dynamic route is not robust evidence of a score gain. End-to-end experiment wall time including A/A was 1.449 s, not an arm-latency comparison. Do not move to V21 off MiniGrid alone. Next transfer test should use fixed real-time replay and actual visual tracker on public matched known starts (not hidden test, not Kaggle score); not launched.

```jsonl
{"game": "MiniGrid-Empty-Random-6x6-v0", "AA": 10, "success": [10, 10], "same_action_trace": 10, "A": [[0.98125, 3.0, 3.0], [0.9625, 6.0, 6.0], [0.96875, 5.0, 5.0], [0.975, 4.0, 4.0], [0.98125, 3.0, 3.0], [0.98125, 3.0, 3.0], [0.96875, 5.0, 5.0], [0.9875, 2.0, 2.0], [0.9625, 6.0, 6.0], [0.9625, 6.0, 6.0]], "B": [[0.98125, 1.0, 3.0], [0.9625, 1.0, 6.0], [0.96875, 1.0, 5.0], [0.975, 1.0, 4.0], [0.98125, 1.0, 3.0], [0.98125, 1.0, 3.0], [0.96875, 1.0, 5.0], [0.9875, 1.0, 2.0], [0.9625, 1.0, 6.0], [0.9625, 1.0, 6.0]], "reward_mean": [0.9731250000000001, 0.9731250000000001], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-LavaGapS7-v0", "AA": 10, "success": [10, 10], "same_action_trace": 10, "A": [[0.9494897959183674, 11.0, 11.0], [0.9586734693877551, 9.0, 9.0], [0.9494897959183674, 11.0, 11.0], [0.9586734693877551, 9.0, 9.0], [0.9494897959183674, 11.0, 11.0], [0.9494897959183674, 11.0, 11.0], [0.9494897959183674, 11.0, 11.0], [0.9494897959183674, 11.0, 11.0], [0.9586734693877551, 9.0, 9.0], [0.9586734693877551, 9.0, 9.0]], "B": [[0.9494897959183674, 1.0, 11.0], [0.9586734693877551, 1.0, 9.0], [0.9494897959183674, 1.0, 11.0], [0.9586734693877551, 1.0, 9.0], [0.9494897959183674, 1.0, 11.0], [0.9494897959183674, 1.0, 11.0], [0.9494897959183674, 1.0, 11.0], [0.9494897959183674, 1.0, 11.0], [0.9586734693877551, 1.0, 9.0], [0.9586734693877551, 1.0, 9.0]], "reward_mean": [0.9531632653061223, 0.9531632653061223], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-SimpleCrossingS9N1-v0", "AA": 10, "success": [10, 10], "same_action_trace": 10, "A": [[0.9583333333333334, 15.0, 15.0], [0.9611111111111111, 14.0, 14.0], [0.9583333333333334, 15.0, 15.0], [0.9611111111111111, 14.0, 14.0], [0.9638888888888889, 13.0, 13.0], [0.9611111111111111, 14.0, 14.0], [0.9611111111111111, 14.0, 14.0], [0.9583333333333334, 15.0, 15.0], [0.9611111111111111, 14.0, 14.0], [0.9583333333333334, 15.0, 15.0]], "B": [[0.9583333333333334, 1.0, 15.0], [0.9611111111111111, 1.0, 14.0], [0.9583333333333334, 1.0, 15.0], [0.9611111111111111, 1.0, 14.0], [0.9638888888888889, 1.0, 13.0], [0.9611111111111111, 1.0, 14.0], [0.9611111111111111, 1.0, 14.0], [0.9583333333333334, 1.0, 15.0], [0.9611111111111111, 1.0, 14.0], [0.9583333333333334, 1.0, 15.0]], "reward_mean": [0.9602777777777778, 0.9602777777777778], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"game": "MiniGrid-Dynamic-Obstacles-Random-6x6-v0", "AA": 10, "success": [10, 10], "same_action_trace": 9, "A": [[0.98125, 3.0, 3.0], [0.89375, 17.0, 17.0], [0.9625, 6.0, 6.0], [0.975, 4.0, 4.0], [0.95625, 7.0, 7.0], [0.98125, 3.0, 3.0], [0.96875, 5.0, 5.0], [0.9875, 2.0, 2.0], [0.9625, 6.0, 6.0], [0.8875, 18.0, 18.0]], "B": [[0.98125, 2.0, 3.0], [0.89375, 10.0, 17.0], [0.9625, 2.0, 6.0], [0.975, 1.0, 4.0], [0.95625, 4.0, 7.0], [0.98125, 1.0, 3.0], [0.96875, 1.0, 5.0], [0.9875, 1.0, 2.0], [0.9625, 1.0, 6.0], [0.9375, 5.0, 10.0]], "reward_mean": [0.9556249999999998, 0.960625], "losses": 0, "rescues": 0, "timeouts": [0, 0]}
{"calls": [359.0, 58.0], "policy_cpu_ns": [73095205.0, 39989805.0], "saving_cpu": 0.45290795750555735, "saved": 0.8384401114206128, "gate": true, "elapsed": 1.4485853529999986}
```

```python

"""GGA #38416. Test whether whole-path caching saves >=15% total policy
CPU including pixel decoding (and >=70% BFS calls) without losing >1 success or
.015 mean reward in any of four cases. A and B receive the same fully visible RGB
pixels with independent seed-fixed Gaussian sensor noise (sigma 8/255), no draw
highlight, no direction, occupancy, or pose fields. Decode using known MiniGrid
renderer tile templates shared unchanged between policies; wrong unknown assets
outside proxy scope. Seeds 12100..12109, 10 repeated AA per case. If gate fails
do not advance image-based cache absent evidence from another modality.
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
 e=RGBImgObsWrapper(gym.make(name,highlight=False),tile_size=T);obs,_=e.reset(seed=seed)
 waiting=deque();expected=None;calls=0;total=0.;cpu_ns=0;h=hashlib.sha256();rng=np.random.default_rng(seed+87911)
 for step in range(128):
  pixels=np.clip(obs['image'].astype(np.float32)+rng.normal(0,8,obs['image'].shape).astype(np.float32),0,255)
  t=time.process_time_ns()
  pos,m=pos_and_map(pixels)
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
 seeds=range(12100,12110);aa=[run(game,s,False) for s in seeds];again=[run(game,s,False) for s in seeds]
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
print(json.dumps(dict(calls=totals.tolist(),policy_cpu_ns=elapsed_cpu.tolist(),saving_cpu=float(ratio),saved=float(saved),gate=bool(ratio>=.15 and saved>=.70 and max(losses)<=1 and min(reward_gaps)>=-.015),elapsed=time.monotonic()-start)))

```
