# GGA CPU #80451: exact frame-stack memoization in four Arcade Learning Environment games

2026-12-13 16:30 MYT, direct CPU. Different benchmark from MiniGrid, actual simulator rewards but not official GGA/V21. Transfer question: can we get a safe reuse win with exact observation caching when explicit planner/pose is unavailable? This is deterministic policy output reuse before fresh sampling, **not** a test of the MiniGrid path guard itself. Identical 4×84×84 input keys, shared fixed wrapper and RNG streams, no added title-specific rules. Four already-qualified title-specific PPO weights for local research only; [hashes and provenance](https://github.com/kolihhan/gga-kaggle/blob/1846cbd609cfe85a61801a5d6d99a994cec5bf3a/experiments/ale-learned-baseline-qualification-20261213.md). No model/archive data redistributed. Public model routes corrected after an initial wrong name produced 401; all four SHA256 values matched before use. Procgen wheels unavailable for the tested Python environment, no runs there.

Fresh seeds 2210–2219 in all games; 40/40 exact A/A traces. A/B also 40/40 identical action/reward traces (same scores 8.4 / 3.0 / 188.0 / 802.5 means), 10,240→10,240 model calls, zero cache hits. Gate required exact traces and ≥15% calls saved in ≥3 games; got **0/4**. Reject using exact consecutive frame-stack equality for inference savings. This does not rule out a state-aware plan guard; the next useful experiment needs a different, scoreable navigation environment with reliable pose extraction under real-time timing, not fuzzy frame reuse. Next experiment not launched. Full run 78.76 s. Executed SHA256 5bb789b066f7062446199f8dd1393c0fd0b23c61d8ef1352e656da05c30137d1.

```jsonl
{"game": "Breakout", "AA": 10, "same": 10, "score": [8.4, 8.4], "calls": [2560, 2560], "saved": 0.0, "A": [[8.0, 256, 256, 8], [8.0, 256, 256, 8], [8.0, 256, 256, 8], [8.0, 256, 256, 8], [11.0, 256, 256, 8], [7.0, 256, 256, 7], [8.0, 256, 256, 8], [11.0, 256, 256, 8], [7.0, 256, 256, 7], [8.0, 256, 256, 8]], "B": [[8.0, 256, 256, 8], [8.0, 256, 256, 8], [8.0, 256, 256, 8], [8.0, 256, 256, 8], [11.0, 256, 256, 8], [7.0, 256, 256, 7], [8.0, 256, 256, 8], [11.0, 256, 256, 8], [7.0, 256, 256, 7], [8.0, 256, 256, 8]], "policy_ms": [2420.128816, 2611.876072], "cumulative_s": 18.65284419699998}
{"game": "Pong", "AA": 10, "same": 10, "score": [3.0, 3.0], "calls": [2560, 2560], "saved": 0.0, "A": [[3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3]], "B": [[3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3], [3.0, 256, 256, 3]], "policy_ms": [2790.426133, 3109.220257], "cumulative_s": 38.939318165999964}
{"game": "Seaquest", "AA": 10, "same": 10, "score": [188.0, 188.0], "calls": [2560, 2560], "saved": 0.0, "A": [[180.0, 256, 256, 9], [180.0, 256, 256, 9], [180.0, 256, 256, 9], [200.0, 256, 256, 10], [180.0, 256, 256, 9], [200.0, 256, 256, 10], [180.0, 256, 256, 9], [200.0, 256, 256, 10], [200.0, 256, 256, 10], [180.0, 256, 256, 9]], "B": [[180.0, 256, 256, 9], [180.0, 256, 256, 9], [180.0, 256, 256, 9], [200.0, 256, 256, 10], [180.0, 256, 256, 9], [200.0, 256, 256, 10], [180.0, 256, 256, 9], [200.0, 256, 256, 10], [200.0, 256, 256, 10], [180.0, 256, 256, 9]], "policy_ms": [3061.656553, 2601.180951], "cumulative_s": 59.891303859000004}
{"game": "Qbert", "AA": 10, "same": 10, "score": [802.5, 802.5], "calls": [2560, 2560], "saved": 0.0, "A": [[825.0, 256, 256, 22], [825.0, 256, 256, 22], [825.0, 256, 256, 21], [825.0, 256, 256, 22], [825.0, 256, 256, 22], [825.0, 256, 256, 22], [825.0, 256, 256, 21], [725.0, 256, 256, 17], [825.0, 256, 256, 22], [700.0, 256, 256, 17]], "B": [[825.0, 256, 256, 22], [825.0, 256, 256, 22], [825.0, 256, 256, 21], [825.0, 256, 256, 22], [825.0, 256, 256, 22], [825.0, 256, 256, 22], [825.0, 256, 256, 21], [725.0, 256, 256, 17], [825.0, 256, 256, 22], [700.0, 256, 256, 17]], "policy_ms": [2572.597192, 2609.577601], "cumulative_s": 78.76435426}
{"qualified": 0, "gate": false}
```

```python
"""GGA #80451: independent visual Atari transfer probe. A always infers;
B reuses only the policy probability vector when the complete preprocessed
four-frame input is byte-identical to the most recent inference, sampling
an action afresh from same RNG tape on every decision. No per-game policy
changes. Ten matched seeds (2210–2219), four games, same frozen checkpoints,
256 decision cap, real simulator reward, 10 A/A trace comparisons per game.
Qualifies only if exact reward/action traces in every arm and >=15% fewer
inferences in at least 3 games (no degradation); otherwise do not pursue
blind caching outside navigation. Does not test V21 or certify reuse rights."""
import io,zipfile,hashlib,time,json
import numpy as np, torch
from torch import nn
import gymnasium as gym, ale_py
torch.set_num_threads(1)
gym.register_envs(ale_py)
def setup(game):
 env=gym.make(f'ALE/{game}-v5',frameskip=1,repeat_action_probability=0.0)
 env=gym.wrappers.AtariPreprocessing(env,noop_max=30,frame_skip=4,screen_size=84,terminal_on_life_loss=False)
 with zipfile.ZipFile(game+'.zip') as f:
  # Only documented tensor state dict, never archive data/cloudpickle/optimizer.
  w=torch.load(io.BytesIO(f.read('policy.pth')),map_location='cpu',weights_only=True)
 names=[f'features_extractor.cnn.{i}' for i in (0,2,4)]
 conv=nn.Sequential(nn.Conv2d(4,32,8,4),nn.ReLU(),nn.Conv2d(32,64,4,2),nn.ReLU(),nn.Conv2d(64,64,3),nn.ReLU(),nn.Flatten(),nn.Linear(3136,512),nn.ReLU(),nn.Linear(512,env.action_space.n))
 for j,k in zip([0,2,4,7,9],names+['features_extractor.linear.0','action_net']):
  conv[j].load_state_dict({x:w[k+'.'+x] for x in ('weight','bias')},strict=True)
 return env,conv.eval()

@torch.inference_mode()
def run(e,m,seed,cached):
 rr=np.random.default_rng(seed); ob,_=e.reset(seed=seed)
 meanings=e.unwrapped.get_action_meanings()
 if 'FIRE' in meanings:
  ob,_,done,cut,_=e.step(meanings.index('FIRE'))
  if done or cut: ob,_=e.reset(seed=seed)
 stack=np.repeat(ob[None],4,axis=0); dig=hashlib.sha256()
 points=0.; prev=None; calls=0; scpu=0; events=0
 for step in range(256):
  t=time.process_time_ns()
  if not cached or prev is None or not np.array_equal(prev,stack):
   prob=torch.softmax(m(torch.from_numpy(stack[None]).float()/255),dim=1)[0].numpy()
   calls+=1
   if cached:prev=stack.copy()
  idx=min(len(prob)-1,int(np.searchsorted(np.cumsum(prob),rr.random())))
  scpu+=time.process_time_ns()-t
  ob,r,term,trunc,_=e.step(idx);points+=float(r);events+=bool(r)
  dig.update(bytes([idx]));dig.update(np.float64(r).tobytes())
  stack=np.concatenate((stack[1:],ob[None]),axis=0)
  if term or trunc:break
 return points,step+1,dig.hexdigest(),calls,scpu,events
start=time.monotonic();qualified=0
for game in ('Breakout','Pong','Seaquest','Qbert'):
 e,m=setup(game);seeds=range(2210,2220); A=[run(e,m,s,False) for s in seeds]; A2=[run(e,m,s,False) for s in seeds]; B=[run(e,m,s,True) for s in seeds]
 assert all(a[:4]==aa[:4] for a,aa in zip(A,A2)),game
 same=sum(a[:3]==b[:3] for a,b in zip(A,B)); calls=[sum(z[3] for z in r) for r in (A,B)]; saved=1-calls[1]/calls[0]
 qualified+=int(same==10 and saved>=.15)
 print(json.dumps(dict(game=game,AA=10,same=same,score=[float(np.mean([z[0] for z in arm])) for arm in (A,B)],calls=calls,saved=saved,A=[[z[0],z[1],z[3],z[5]] for z in A],B=[[z[0],z[1],z[3],z[5]] for z in B],policy_ms=[sum(z[4] for z in arm)/1e6 for arm in (A,B)],cumulative_s=time.monotonic()-start)))
 e.close()
print(json.dumps(dict(qualified=qualified,gate=qualified>=3)))

```
