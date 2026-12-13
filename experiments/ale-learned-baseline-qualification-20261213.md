# GGA CPU 1300: frozen four-game trained Atari proxy
 
An outcome-measuring substitute for the zero-score random reference, not V21 or GGA. ALE 0.11.2, Gymnasium 1.2.2, CPU Torch 2.8.0, OpenCV Headless 4.12.0.88. Only the documented tensor state dictionaries loaded with weights_only, no third-party pickle metadata/agents executed. Four released SB3 PPO checkpoints are **title-specific**; their shared architecture and wrapper contain no title-specific new rules, but this does not test generalization. Research inference only; model cards permit demonstrations via the published loading usage but do not declare a redistribution/reuse license. No weights uploaded or used in Kaggle. Fixed manifest: Breakout c6da999c2175d9d0c154bab232dd1478082b63c6; Pong 55ac4cb4184f0d529eeef49fcee3926b4a7aa4af; Seaquest 8a948e719aae62e86753d8da0d1c2a45b4ee8ef4; Qbert 435f07da1417da104442bdd8685ecc2a86aea648 at hf.co/sb3. Initial launch stopped before play because the documented Atari wrapper needed OpenCV; install headless, no experimental changes. Local run 94748.
 
Each game must give reward changes in at least 8/10 held seeds and reproduce identical actions/rewards on both same-seed runs before proceeding. Future direction if admitted: exact same number of policy calls; compare fixed spacing against advancing calls in fast pixel-change moments. No B was run. An improvement would require actual scoring A/B; proxy cannot support a Kaggle submission.
 
```
{"game": "Breakout", "mean": 40.0, "runs": 10, "repeat_matches": 10, "event_seeds": 10, "scores": [65.0, 34.0, 45.0, 33.0, 45.0, 43.0, 39.0, 31.0, 38.0, 27.0], "elapsed": 34.636611450000146}
{"game": "Pong", "mean": 9.0, "runs": 10, "repeat_matches": 10, "event_seeds": 10, "scores": [9.0, 9.0, 9.0, 9.0, 9.0, 9.0, 9.0, 9.0, 9.0, 9.0], "elapsed": 68.59964053800013}
{"game": "Seaquest", "mean": 580.0, "runs": 10, "repeat_matches": 10, "event_seeds": 10, "scores": [560.0, 600.0, 580.0, 560.0, 580.0, 600.0, 580.0, 580.0, 580.0, 580.0], "elapsed": 104.42714272400008}
{"game": "Qbert", "mean": 8537.5, "runs": 10, "repeat_matches": 10, "event_seeds": 10, "scores": [8500.0, 8550.0, 8575.0, 8575.0, 8550.0, 8550.0, 8550.0, 8575.0, 8375.0, 8575.0], "elapsed": 138.77554950900003}
64401cc0bcdd2bd5beb003aaf8096e6d5b1bd0fe9f25c058dfca150afbd19516  Breakout.zip
06d5581331ad801390e14f70f5ff4cdd6d8e4b347960f285ac5a3f2ff816db6d  Pong.zip
06c627a4315a8ae579acd3994d12e7df9c596a826a6ff6a1545f73ae9b6d4603  Qbert.zip
421cbfb52f3b2e957ef17f7930f7a023203dc02dca8e6e32c68c3154b64fb931  Seaquest.zip
```
 
```python
"""4-game frozen pretrained CPU proxy. Not V21 or an official GGA score.
Any one game with <8/10 seeds showing reward change, or any same-seed A/A mismatch,
blocks B. Otherwise compare action-staleness policies under same call budget in
a future run. No game-id-specific policy code; each public pretrained checkpoint
is tied to its own title, so no evidence for a generalist model.
"""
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
def run(env,m,seed):
 rr=np.random.default_rng(seed); ob,_=env.reset(seed=seed)
 # Generic reset action when the environment explicitly exposes a FIRE action.
 meanings=env.unwrapped.get_action_meanings()
 if 'FIRE' in meanings:
  ob,_,done,cut,_=env.step(meanings.index('FIRE'))
  if done or cut: ob,_=env.reset(seed=seed)
 stack=np.repeat(ob[None],4,axis=0); digest=hashlib.sha256(); points=0.; events=0
 for step in range(768):
  prob=torch.softmax(m(torch.from_numpy(stack[None]).float()/255),dim=1)[0].numpy()
  idx=int(np.searchsorted(np.cumsum(prob),rr.random())); idx=min(idx,len(prob)-1)
  ob,r,term,trunc,_=env.step(idx)
  points+=float(r); events+=bool(r)
  digest.update(bytes([idx]))
  digest.update(np.float64(r).tobytes())
  stack=np.concatenate((stack[1:],ob[None]),axis=0)
  if term or trunc:break
 return (points,events,step+1,digest.hexdigest())
start=time.monotonic()
for game in ("Breakout","Pong","Seaquest","Qbert"):
 e,m=setup(game)
 A=[run(e,m,s) for s in range(2040,2050)]; A2=[run(e,m,s) for s in range(2040,2050)]
 e.close()
 print(json.dumps(dict(game=game,mean=sum(x[0] for x in A)/10,runs=10,repeat_matches=sum(a==b for a,b in zip(A,A2)),event_seeds=sum(a[1]>0 for a in A),scores=[a[0] for a in A],elapsed=time.monotonic()-start)),flush=True)

```