"""Continuous-wall-clock Snake engine diagnostic; no browser or Kaggle."""
from PIL import Image,ImageDraw
from types import SimpleNamespace
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,random,time,io,statistics
from pathlib import Path
import argparse,re
p=argparse.ArgumentParser()
p.add_argument("agent",type=Path,help="Path to pinned public gga/agent.py")
p.add_argument("snake",type=Path,help="Path to original CC0 snake.html")
args=p.parse_args()
ns={};exec(compile(args.agent.read_text(),str(args.agent),'exec'),ns)
script=re.search(r'<script>(.*?)</script>',args.snake.read_text(),re.S)
if not script: raise SystemExit("Expected original snake.html inline game script")
source="let seed=Number(process.argv[1]);Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);\nlet rects=[], key, raf;const ctx={fillStyle:'',clearRect(){rects=[]},fillRect(x,y,w,h){rects.push([x,y,w,h,this.fillStyle]);}};\nconst document={getElementById:()=>({width:400,height:400,getContext:()=>ctx}),addEventListener:(_,f)=>{key=f;}};\nfunction requestAnimationFrame(f){raf=f;}\n" + script.group(1) + "\nlet t0=performance.now(), frame=0, score=0,resets=0;\nfunction catchup(){let target=Math.floor((performance.now()-t0)*0.06);while(frame<target){const old=snake.maxCells;raf();if(snake.maxCells<old)resets++;score+=Math.max(0,snake.maxCells-old);frame++;}}\nconst timer=setInterval(catchup,5);\nrequire('node:readline').createInterface({input:process.stdin}).on('line',l=>{const n=+l;catchup();if(n)key({which:n});console.log(JSON.stringify({rects,frame,score,resets}));}).on('close',()=>clearInterval(timer));"
codes={'ArrowLeft':37,'ArrowUp':38,'ArrowRight':39,'ArrowDown':40}
brief={'description':'Snake automatically moves. Steer the green snake towards red apples and avoid hitting its own body; screen edges wrap.','controls':'Arrow keys change direction.','width':400,'height':400}
def run(item):
 seed,mode=item
 p=subprocess.Popen(['node','-e',source,str(seed)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
 def q(key=0):
  p.stdin.write(str(key)+'\n');p.stdin.flush()
  return json.loads(p.stdout.readline())
 try:
  state=q();t0=time.monotonic();agent=ns['Agent']();agent.rng.seed(seed);rng=random.Random(seed);left=0;last=None;times=[];mapped=0;unmapped=0
  for i in range(90):
   time.sleep(max(0,t0+i*.2-time.monotonic()))
   state=q()
   if mode=='explorer':
    im=Image.new('RGB',(400,400),'black');d=ImageDraw.Draw(im)
    for x,y,w,h,c in state['rects']:d.rectangle((x,y,x+w-1,y+h-1),fill=c)
    buf=io.BytesIO();im.save(buf,format='JPEG',quality=75)
    obs=SimpleNamespace(info=brief,elapsed_s=i*.2,last_action=last,program_left_s=max(0,left-i*.2),image=buf.getvalue())
    t=time.perf_counter();action=agent.step(obs,None);times.append((time.perf_counter()-t)*1000)
    last={'tool':action.tool,'dropped':[]}
    key=0
    if action.tool=='press_key':key=codes.get(action.params.get('key'),0)
    elif action.tool=='sequence':
     step=action.params['steps'][0];key=next((codes[k] for k in step.get('keys',[]) if k in codes),0);left=i*.2+step['duration_ms']/1000
    if action.tool!='skip':
     if key:mapped+=1;q(key)
     else:unmapped+=1
   if mode=='random':
    q(rng.choice(list(codes.values())));mapped+=1
  time.sleep(max(0,t0+18-time.monotonic()));end=q()
  assert end['frame']>=1040
  if mode=='noop':assert end['score']==0
  return [seed,mode,end['score'],end['frame'],mapped,unmapped,round(statistics.median(times),3) if times else None]
 finally:
  p.stdin.close();assert p.wait(timeout=5)==0
print('Frozen design: CC0 Snake real-time engine, 18 s wall per run, decisions every 200 ms, three paired seeds 15/31/63, no-op/random arrows/explorer CPU. Score apples eaten. Stop if game clock stalls, control invalid, or engine crashes. Frames and actions retained in aggregate.',flush=True)
items=[(s,m) for s in (15,31,63) for m in ('noop','random','explorer')]
with ThreadPoolExecutor(max_workers=9) as e:
 for result in e.map(run,items): print(result,flush=True)
