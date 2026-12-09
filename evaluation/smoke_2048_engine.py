"""E2: independent licensed 2048 engine proxy; not Playwright or Kaggle."""
import argparse, io, json, random, subprocess, types, statistics, time
from pathlib import Path
from PIL import Image,ImageDraw
p=argparse.ArgumentParser()
p.add_argument("agent", type=Path, help="Pinned public gga/agent.py")
p.add_argument("game", type=Path, help="Pinned MIT 2048 checkout root")
args=p.parse_args()
ns={};exec(compile(args.agent.read_text(),str(args.agent),'exec'),ns)
parts=[(args.game / 'js' / f'{name}.js').read_text() for name in ('game_manager','grid','tile')]
game=subprocess.Popen(['node','-e','\n'.join(parts)+"\nconst readline=require('node:readline');\nlet state=0; Math.random=()=>((state=(Math.imul(state,1664525)+1013904223)>>>0)/4294967296);\nclass Inputs{on(){}}\nclass Actuator{actuate(){} continueGame(){}}\nclass Storage{getGameState(){return null} getBestScore(){return 0} setBestScore(){} setGameState(){} clearGameState(){}}\nlet gm; readline.createInterface({input:process.stdin}).on('line',l=>{\n let m=JSON.parse(l);\n if(m.seed!==undefined){state=m.seed;gm=new GameManager(4,Inputs,Actuator,Storage);}\n if(m.move!==undefined)gm.move(m.move);\n console.log(JSON.stringify(gm.serialize()));\n});"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def request(**kw):
  game.stdin.write(json.dumps(kw)+'\n');game.stdin.flush();return json.loads(game.stdout.readline())
def jpeg(g):
  im=Image.new('RGB',(320,360),'#faf8ef'); d=ImageDraw.Draw(im); d.text((16,12),f"2048 | Score: {g['score']}",fill='#333')
  for x,col in enumerate(g['grid']['cells']):
    for y,t in enumerate(col):
      a,b=16+x*74,42+y*74
      colors={2:'#eee4da',4:'#ede0c8',8:'#f2b179',16:'#f59563',32:'#f67c5f',64:'#f65e3b',128:'#edcf72',256:'#edcc61'}
      d.rounded_rectangle((a,b,a+66,b+66),radius=5,fill=colors.get(t['value'],'#edd640') if t else '#cdc1b4')
      if t:d.text((a+23,b+24),str(t['value']),fill='#332')
  z=io.BytesIO();im.save(z,format='JPEG',quality=75);return z.getvalue()
keys=['ArrowUp','ArrowRight','ArrowDown','ArrowLeft']
brief={'description':'Slide and merge numbered tiles to reach 2048 and increase the score.','controls':'Use arrow keys. One move per press in this turn-based game.','width':320,'height':360}
print('Hypothesis: adapter preserves legal movement and a generic public CPU explorer can produce measurable raw progress. Controls: no-op and random arrows, identical game engine and seeds [15, 31, 63]. Budget: 120 logical turns, no GPU. Stop on invalid transition, crash, or nonzero no-op.',flush=True)
try:
 results={}
 for seed in (15,31,63):
  control_start=None;results[seed]={}
  for name in ('noop','random','explorer'):
   a=ns['Agent']();a.rng.seed(seed);rng=random.Random(seed);g=request(seed=seed);initial=g['grid']
   if control_start is None:control_start=initial
   assert initial==control_start
   prev=None;moves=0;valid=0;other=0;times=[]
   for i in range(120):
    if g['over'] or g['won']:break
    key=None
    if name=='random':key=rng.choice(keys)
    if name=='explorer':
      ob=types.SimpleNamespace(info=brief,elapsed_s=i*.2,last_action=prev,image=jpeg(g),program_left_s=0)
      t0=time.perf_counter();act=a.step(ob,None);times.append((time.perf_counter()-t0)*1000)
      prev={'tool':act.tool,'dropped':[]}
      if act.tool=='press_key':key=act.params.get('key')
      elif act.tool!='skip':other+=1
    if key in keys:
      moves+=1;old=g;g=request(move=keys.index(key));valid+=old['grid']!=g['grid'];assert g['score']>=old['score']
    elif key is not None:other+=1
   vals=[t['value'] for col in g['grid']['cells'] for t in col if t]
   results[seed][name]={'score':g['score'],'max_tile':max(vals),'move_calls':moves,'changed_board':valid,'nonmapped':other,'decisions':i+int(not g['over'] and not g['won']), 'median_step_ms':round(statistics.median(times),3) if times else None}
   if name=='noop':assert g['score']==0 and g['grid']==initial
 print(json.dumps(results,indent=2),flush=True)
 assert game.poll() is None
finally:
 game.stdin.close(); assert game.wait(timeout=5)==0
