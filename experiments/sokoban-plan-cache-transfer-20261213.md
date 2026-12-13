# GGA CPU #62817: transfer of guarded plan reuse to Sokoban

2026-12-13 17:00 MYT, direct CPU only. [Gym-Sokoban](https://github.com/mpSchrader/gym-sokoban) 0.0.6 (MIT), Gym 0.26.2, NumPy 2.5.5, imageio 2.38.2 and setuptools 80.9.0 (legacy pkg_resources). Separate engine and push dynamics from MiniGrid, **four configurations of one game**, not four official games. Perception from documented tiny RGB tile colors only; planner knows rules and full visible board, not engine internals. Same A* and action space; a plan is reused only if predicted observable state matches and the suffix still solves. Seeded action-drop tape (3% per commanded action) and one actual no-op per planning call simulated in both arms. CPU includes decode/plan/validation only. No real-time server or official score. First launch stopped at missing pkg_resources without outcomes; installed a compatible version and reran unchanged code. Source SHA256 50164c4d4c8408d1b064e371291cb04abfbe11498f051460a7d230f7c561ac6b.

| Configuration | Wins A → B | Mean reward A → B | Planner calls A → B |
|---|---:|---:|---:|
| 7×7, 1 box | 10 → 10 | 9.96 → 10.38 | 52 → 10 |
| 7×7, 2 boxes | 10 → 10 | 8.98 → 10.36 | 151 → 13 |
| 8×8, 2 boxes | 10 → 10 | 9.20 → 10.46 | 140 → 14 |
| 8×8, 3 boxes | 10 → 10 | 8.84 → 10.72 | 208 → 20 |

Fresh seeds 2510–2519; same board fingerprints and 10/10 exact A/A traces each. 40/40 matched solves in both arms, no rescue/regression/timeouts, 17 dropped commands each. Calls 551→57 (−89.66%); CPU about 1930→338 ms aggregate. Passed frozen proxy gate. Some reward gain follows directly from step penalties for the assumed latency: this validates a mechanism under a defined regime, not a reward gain in unknown games. Transfer can fail with incomplete state, continuous input, or unmodeled opponent dynamics. Next test must reduce that assumption (real-time or partial observations beyond tile-perfect decoding), not rerun another well-observed static grid; not opened. None of these experiments support a V21 or Kaggle submission yet.

Per seed records: [solved,reward,ticks,planner calls,dropped actions,board hash prefix].

```jsonl
{"size": 7, "boxes": 1, "AA": 10, "solved": [10, 10], "lost": 0, "recovered": 0, "reward": [9.96, 10.379999999999999], "calls": [52, 10], "cpu_ms": [7.950836, 4.757816], "per_seed_A": [[true, 10.8, 2, 1, 0, "5fb90b792832"], [true, 10.8, 2, 1, 0, "7f71dd6801ca"], [true, 9.0, 20, 10, 0, "9f4d290d2eb9"], [true, 9.8, 12, 6, 0, "cdc1120da951"], [true, 10.6, 4, 2, 0, "f943c265edb9"], [true, 9.8, 12, 6, 0, "9510c86f0c02"], [true, 9.2, 18, 9, 0, "3666152f4ed5"], [true, 9.4, 16, 8, 0, "54f6fe6a9517"], [true, 10.8, 2, 1, 0, "7fd1d866424c"], [true, 9.4, 16, 8, 0, "ee195c1fcd2f"]], "per_seed_B": [[true, 10.8, 2, 1, 0, "5fb90b792832"], [true, 10.8, 2, 1, 0, "7f71dd6801ca"], [true, 9.9, 11, 1, 0, "9f4d290d2eb9"], [true, 10.3, 7, 1, 0, "cdc1120da951"], [true, 10.700000000000001, 3, 1, 0, "f943c265edb9"], [true, 10.3, 7, 1, 0, "9510c86f0c02"], [true, 10.0, 10, 1, 0, "3666152f4ed5"], [true, 10.1, 9, 1, 0, "54f6fe6a9517"], [true, 10.8, 2, 1, 0, "7fd1d866424c"], [true, 10.1, 9, 1, 0, "ee195c1fcd2f"]], "elapsed": 0.23309891399992466}
{"size": 7, "boxes": 2, "AA": 10, "solved": [10, 10], "lost": 0, "recovered": 0, "reward": [8.98, 10.36], "calls": [151, 13], "cpu_ms": [287.752525, 46.849242], "per_seed_A": [[true, 9.4, 26, 13, 0, "052b45d2b198"], [true, 11.200000000000001, 8, 4, 0, "e9fd7d0c2758"], [true, 6.2, 58, 29, 0, "2a1f01315a2e"], [true, 8.599999999999998, 34, 17, 1, "89322b3539fa"], [true, 8.399999999999999, 36, 18, 0, "09194e99019c"], [true, 10.8, 12, 6, 0, "c4a8e20787c0"], [true, 8.799999999999999, 32, 16, 0, "c192095425fb"], [true, 6.2, 58, 29, 2, "4da0b51fc190"], [true, 10.8, 12, 6, 0, "00751d8ffcd4"], [true, 9.4, 26, 13, 0, "c56bbb3c1056"]], "per_seed_B": [[true, 10.6, 14, 1, 0, "052b45d2b198"], [true, 11.5, 5, 1, 0, "e9fd7d0c2758"], [true, 9.0, 30, 1, 0, "2a1f01315a2e"], [true, 10.100000000000001, 19, 2, 1, "89322b3539fa"], [true, 10.1, 19, 1, 0, "09194e99019c"], [true, 11.3, 7, 1, 0, "c4a8e20787c0"], [true, 10.3, 17, 1, 0, "c192095425fb"], [true, 8.8, 32, 3, 2, "4da0b51fc190"], [true, 11.3, 7, 1, 0, "00751d8ffcd4"], [true, 10.6, 14, 1, 0, "c56bbb3c1056"]], "elapsed": 1.809410636999928}
{"size": 8, "boxes": 2, "AA": 10, "solved": [10, 10], "lost": 0, "recovered": 0, "reward": [9.2, 10.46], "calls": [140, 14], "cpu_ms": [169.570977, 39.329396], "per_seed_A": [[true, 7.799999999999998, 42, 21, 0, "914d6e13787d"], [true, 11.0, 10, 5, 0, "5550b151dacd"], [true, 9.8, 22, 11, 0, "1855ea2eb616"], [true, 9.6, 24, 12, 0, "55d365f521f2"], [true, 9.4, 26, 13, 0, "a6308f030287"], [true, 10.0, 20, 10, 0, "efd977170507"], [true, 8.199999999999998, 38, 19, 0, "4cfdda771b02"], [true, 7.799999999999997, 42, 21, 2, "d78890b51300"], [true, 11.200000000000001, 8, 4, 0, "88b35c916ffb"], [true, 7.1999999999999975, 48, 24, 2, "0f9d28f9646b"]], "per_seed_B": [[true, 9.8, 22, 1, 0, "914d6e13787d"], [true, 11.4, 6, 1, 0, "5550b151dacd"], [true, 10.8, 12, 1, 0, "1855ea2eb616"], [true, 10.700000000000001, 13, 1, 0, "55d365f521f2"], [true, 10.6, 14, 1, 0, "a6308f030287"], [true, 10.9, 11, 1, 0, "efd977170507"], [true, 10.0, 20, 1, 0, "4cfdda771b02"], [true, 9.6, 24, 3, 2, "d78890b51300"], [true, 11.5, 5, 1, 0, "88b35c916ffb"], [true, 9.3, 27, 3, 2, "0f9d28f9646b"]], "elapsed": 3.9523384579999856}
{"size": 8, "boxes": 3, "AA": 10, "solved": [10, 10], "lost": 0, "recovered": 0, "reward": [8.839999999999998, 10.72], "calls": [208, 20], "cpu_ms": [1465.086273, 247.038289], "per_seed_A": [[true, 8.799999999999997, 42, 21, 0, "1ea00acb6d83"], [true, 7.199999999999997, 58, 29, 2, "3f66fae2257e"], [true, 8.599999999999998, 44, 22, 0, "02eefc5f971f"], [true, 8.399999999999999, 46, 23, 4, "77691a97bda0"], [true, 10.6, 24, 12, 0, "a628f60f3637"], [true, 9.8, 32, 16, 0, "b9c392b1e4e6"], [true, 7.199999999999997, 58, 29, 1, "de866f229314"], [true, 10.200000000000001, 28, 14, 1, "417b4b787914"], [true, 11.0, 20, 10, 0, "cd55f37b6f54"], [true, 6.599999999999998, 64, 32, 2, "74dcbe379ce0"]], "per_seed_B": [[true, 10.8, 22, 1, 0, "1ea00acb6d83"], [true, 9.8, 32, 3, 2, "3f66fae2257e"], [true, 10.700000000000001, 23, 1, 0, "02eefc5f971f"], [true, 10.2, 28, 5, 4, "77691a97bda0"], [true, 11.700000000000001, 13, 1, 0, "a628f60f3637"], [true, 11.3, 17, 1, 0, "b9c392b1e4e6"], [true, 9.9, 31, 2, 1, "de866f229314"], [true, 11.4, 16, 2, 1, "417b4b787914"], [true, 11.9, 11, 1, 0, "cd55f37b6f54"], [true, 9.5, 35, 3, 2, "74dcbe379ce0"]], "elapsed": 15.248637059999965}
{"calls": [551.0, 57.0], "saved": 0.896551724137931, "gate": true, "elapsed": 15.248792355999967}
```

```python
"""GGA #62817 independent engine: Gym-Sokoban tiny RGB. Compare always
replan A to reuse B only when the exact observed full Sokoban state matches the
predicted one and cached suffix still reaches the goal. Fixed A* for all configs,
only visible tile palette, no hidden room state. 4 configurations × 10 new levels,
10 A/A per family, matched seeded 3% action drops. Every new plan incurs a real
idle action, one assumed planning tick (not wall-time); same in both arms.
Pass requires A >=7/10 in every config, B loses at most 1 same-seed success
per config, no mean reward drop >.15 per config, and >=60% fewer planner calls.
Else do not claim engine transfer; inspect failed seeds. Not V21 or realtime."""
import time,hashlib,random,json,heapq,itertools
from collections import deque
import numpy as np
from gym_sokoban.envs.sokoban_env import SokobanEnv
palette={(0,0,0):0,(243,248,238):1,(254,126,125):2,(254,95,56):3,(142,121,56):4,(160,212,56):5,(219,212,56):6}
directions=((-1,0),(1,0),(0,-1),(0,1))
def decode(pixels):
 w=set();g=set();b=set();player=None
 for idx in np.ndindex(pixels.shape[:2]):
  tag=palette[tuple(map(int,pixels[idx]))]
  if tag==0:w.add(idx)
  if tag in (2,3,6):g.add(idx)
  if tag in (3,4):b.add(idx)
  if tag in (5,6):player=idx
 assert player is not None
 return frozenset(w),frozenset(g),(player,tuple(sorted(b)))
def shift(p,d):return p[0]+d[0],p[1]+d[1]
def transition(state,a,w):
 p,b=state;d=directions[a-1];q=shift(p,d)
 if q in w:return None
 if q not in b:return q,b
 d2=shift(q,d)
 if d2 in w or d2 in b:return None
 return q,tuple(sorted(d2 if bb==q else bb for bb in b))
def route(state,w,g):
 def h(s):
  return sum(min(abs(a-c)+abs(b-d) for c,d in g) for a,b in s[1])
 queue=[(h(state),0,0,state,())];seen={state:0}; serial=itertools.count(1)
 for _ in range(20000):
  if not queue:return deque()
  _,cost,_,s,path=heapq.heappop(queue)
  if cost!=seen.get(s):continue
  if set(s[1])==g:return deque(path)
  for a in range(1,5):
   n=transition(s,a,w)
   if n is None or seen.get(n,10**6)<=cost+1:continue
   seen[n]=cost+1;heapq.heappush(queue,(cost+1+h(n),cost+1,next(serial),n,path+(a,)))
 return deque()
def valid(state,w,g,path):
 for a in path:
  state=transition(state,a,w)
  if state is None:return False
 return set(state[1])==g
def run(size,num,seed,cached):
 random.seed(seed);np.random.seed(seed)
 e=SokobanEnv(dim_room=(size,size),num_boxes=num,max_steps=120,reset=False)
 pix=e.reset(render_mode='tiny_rgb_array')
 start=hashlib.sha256(pix.tobytes()).hexdigest()
 w0,g0,pose=decode(pix); assert len(g0)==len(pose[1])==num
 rng=np.random.default_rng(seed+20631); trace=hashlib.sha256();ticks=0;points=0.;calls=0;dcost=0;miss=0;last={};plan=deque();expected=None
 def step(a):
  nonlocal pix,ticks,points,last
  pix,r,done,last=e.step(a,observation_mode='tiny_rgb_array');ticks+=1;points+=float(r)
  trace.update(bytes([a]));trace.update(np.float64(r).tobytes())
  return done
 while ticks<120:
  t=time.process_time_ns()
  w,g,state=decode(pix); assert w==w0 and g==g0
  decision=not cached or not plan or expected!=state or not valid(state,w,g,plan)
  if decision:
   plan=route(state,w,g);calls+=1
  a=plan.popleft() if plan else 0
  expected=transition(state,a,w) if a else state
  dcost+=time.process_time_ns()-t
  if decision:
   before=pix.copy()
   if step(0):break
   assert np.array_equal(before,pix),"idle changes state"
  dropped=a!=0 and rng.random()<.03
  miss+=int(dropped)
  if step(0 if dropped else a):break
 return [bool(last.get('all_boxes_on_target')),points,ticks,trace.hexdigest(),calls,dcost,miss,start]
now=time.monotonic(); totals=np.zeros(2);qualified=True
for size,num in [(7,1),(7,2),(8,2),(8,3)]:
 seeds=range(2510,2520)
 A=[run(size,num,s,False) for s in seeds]; A2=[run(size,num,s,False) for s in seeds]; B=[run(size,num,s,True) for s in seeds]
 asw=[a[0] for a in A]; bsw=[b[0] for b in B]
 assert [a[0:5]+a[6:] for a in A]==[a[0:5]+a[6:] for a in A2]
 assert [a[-1] for a in A]==[b[-1] for b in B]
 lost=sum(a and not b for a,b in zip(asw,bsw));recovered=sum(b and not a for a,b in zip(asw,bsw))
 means=[float(np.mean([a[1] for a in l])) for l in (A,B)]
 calls=[sum(a[4] for a in l) for l in (A,B)]; totals+=calls
 qualified &= (sum(asw)>=7 and lost<=1 and means[1]-means[0]>=-.15)
 print(json.dumps(dict(size=size,boxes=num,AA=10,solved=[sum(asw),sum(bsw)],lost=lost,recovered=recovered,reward=means,calls=calls,cpu_ms=[sum(a[5] for a in l)/1e6 for l in (A,B)],per_seed_A=A,per_seed_B=B,elapsed=time.monotonic()-now)))
saved=1-totals[1]/totals[0]
print(json.dumps(dict(calls=totals.tolist(),saved=saved,gate=bool(qualified and saved>=.60),elapsed=time.monotonic()-now)))

```
