"""Run from the GGA repo with pinned Breakout served on localhost:8176."""
import hashlib
import json
from datetime import datetime, timedelta, timezone
from time import perf_counter

from playwright.sync_api import sync_playwright

SEEDS = (421, 467, 509, 563, 601)
ORIGIN = datetime(2026, 1, 1, tzinfo=timezone.utc)
PIXELS = """() => {
  const canvas = document.querySelector('#canvas');
  const {data} = canvas.getContext('2d').getImageData(111, 68, 419, 346);
  let bx=0, by=0, bn=0, px=0, pn=0;
  for (let y=0;y<346;y++) for (let x=0;x<419;x++) {
    const i=(y*419+x)*4;
    if (y<333 && data[i]<20 && data[i+1]<20 && data[i+2]<20 && data[i+3]>240) {
      bx+=x+111; by+=y+68; bn++;
    }
    if (y===339 && data[i]>230 && data[i+1]>80 && data[i+1]<180 && data[i+2]<110) {
      px+=x+111; pn++;
    }
  }
  return [bn>=8 && bn<=100 ? [bx/bn,by/bn] : null, pn>20 ? px/pn : null];
}"""
JUDGE = """() => {
  const s=gameAPI.getState();
  return {score:s.game_state.score, level:s.game_state.level,
    progress:s.metrics.primary_score, lives:s.metrics.lives, status:s.status};
}"""


def play(browser, seed, recovery):
    started = perf_counter()
    with browser.new_page(viewport={"width": 1000, "height": 850}) as page:
        page.clock.install(time=ORIGIN)
        page.clock.pause_at(ORIGIN + timedelta(seconds=1))
        page.goto("http://127.0.0.1:8176/",timeout=5000)
        page.clock.run_for(500)
        reset = page.evaluate("seed => gameAPI.reset({seed,level:1})", seed)
        assert reset["ok"] and reset["applied"]["seed"] == seed
        page.keyboard.press("Space")
        page.clock.run_for(100)
        opening = hashlib.sha256(page.locator("#canvas").screenshot()).hexdigest()
        previous = None
        actions = []
        opportunities = activations = observed = 0
        for step in range(120):
            ball, paddle = page.evaluate(PIXELS)
            key = None
            if ball is not None and paddle is not None:
                observed += 1
                x, y = ball
                target = x
                tolerance = 42
                if previous and 332 < y < 399 and y-previous[1] > 3 and abs(x-paddle)>18:
                    opportunities += 1
                    if recovery:
                        target = min(528,max(112,x+(x-previous[0])*(400-y)/(y-previous[1])))
                        tolerance = 8
                        activations += 1
                if abs(target-paddle)>tolerance:
                    key = "ArrowRight" if target>paddle else "ArrowLeft"
            previous = ball
            actions.append(key)
            if step % 10 == 0:
                page.keyboard.press("Space")
            if key:
                page.keyboard.down(key)
            page.clock.run_for(80)
            if key:
                page.keyboard.up(key)
            page.clock.run_for(20)
        return dict(seed=seed, recovery=recovery, opening=opening,
                    action_hash=hashlib.sha256(json.dumps(actions).encode()).hexdigest(),
                    observed=observed, opportunities=opportunities, activations=activations,
                    wall_s=round(perf_counter()-started,3), **page.evaluate(JUDGE))


with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path="/usr/bin/chromium",args=["--disable-gpu"])
    for index, seed in enumerate(SEEDS):
        first, repeat = (play(browser,seed,False) for _ in range(2))
        for arm,row in (("baseline",first),("repeat",repeat)):
            print(json.dumps(dict(arm=arm,**row)),flush=True)
        assert all(first[k]==repeat[k] for k in first if k!="wall_s")
        assert first["observed"]>=20
        print(json.dumps(dict(arm="recovery",**play(browser,seed,True))),flush=True)
    browser.close()
