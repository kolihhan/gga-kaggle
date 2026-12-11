"""Trace the frozen baseline without changing its decisions."""
import subprocess

SOURCE = "8917e2ab89c2a3f9149d894de49cd7332a57073a"
frozen = subprocess.check_output(
    ["git", "show", f"{SOURCE}:experiments/breakout_recovery/run.py"], text=True
).split("\nwith sync_playwright() as driver:", 1)[0]

HOOK = """() => {
  const trace = {inputs:[], updates:[]};
  const game = window.__breakoutGame;
  const runner = game.runner;
  const update = runner.update;
  const state = () => [game.ball.x,game.ball.y,game.ball.dx,game.ball.dy,
    game.ball.state,game.paddle.x,game.score.score,game.score.lives];
  runner.update = function(dt) {
    const result = update.call(this,dt);
    trace.updates.push([Date.now(),dt,state()]);
    return result;
  };
  for (const kind of ['keydown','keyup'])
    window.addEventListener(kind, e => trace.inputs.push([Date.now(),kind,e.key,e.repeat]), true);
  window.__baselineTrace = {
    read() {
      const canvas = document.querySelector('#canvas');
      const pixels = canvas.getContext('2d').getImageData(0,0,canvas.width,canvas.height).data;
      let hash = 2166136261;
      for (const v of pixels) hash = Math.imul(hash ^ v,16777619);
      return {clock:Date.now(),pixelHash:(hash>>>0).toString(16),state:state(),
        inputs:trace.inputs.splice(0),updates:trace.updates.splice(0)};
    }
  };
}"""
frozen = frozen.replace('        reset = page.evaluate', '        page.evaluate(HOOK)\n        reset = page.evaluate', 1)
frozen = frozen.replace('            actions.append(key)', '''            actions.append(key)
            trace = page.evaluate("() => __baselineTrace.read()")
            print(json.dumps(dict(seed=seed, replicate=replicate, step=step,
                                  ball=ball, paddle=paddle, command=key, **trace)),flush=True)''', 1)
frozen = frozen.replace('        return dict(seed=', '''        print(json.dumps(dict(seed=seed,replicate=replicate,step=120,
                              **page.evaluate("() => __baselineTrace.read()"))),flush=True)
        return dict(seed=''', 1)
exec(compile(frozen, SOURCE, "exec"))

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path="/usr/bin/chromium", args=["--disable-gpu"])
    for seed, count in ((1006, 3), (1001, 2)):
        for replicate in range(count):
            print(json.dumps(dict(replicate=replicate, summary=play(browser, seed, False))), flush=True)
    browser.close()
