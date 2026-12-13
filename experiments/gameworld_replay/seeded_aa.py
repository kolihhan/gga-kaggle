"""Public GameWorld A/A preflight. Policy is a fixed keyboard sequence."""
import json
from datetime import datetime, timedelta, timezone
from time import perf_counter

from playwright.sync_api import sync_playwright

GAMES = ("01_2048", "05_breakout", "07_chrome-dino", "23_pacman")
ORIGIN = datetime(2026, 1, 1, tzinfo=timezone.utc)
SEEDS = (211, 223, 239, 251, 269)
JUDGE = """() => {
    const {seed,status,is_actionable,terminal,metrics,game_state}=gameAPI.getState();
    return {seed,status,is_actionable,terminal,score:metrics.primary_score,
      raw:game_state.score ?? null, lives:metrics.lives ?? null};
}"""


def run(browser, game, seed):
    started=perf_counter()
    with browser.new_page(viewport={"width":1000,"height":850}) as page:
        page.clock.install(time=ORIGIN)
        page.clock.pause_at(ORIGIN+timedelta(seconds=1))
        page.goto(f"http://127.0.0.1:8176/benchmark/{game}/",timeout=5000)
        page.clock.run_for(800)
        page.wait_for_function("() => window.gameAPI && gameAPI.getState().status !== 'loading'",timeout=3000)
        reset=page.evaluate("seed => gameAPI.reset({seed})",seed)
        assert reset["ok"] and reset["applied"]["seed"]==seed
        page.clock.run_for(200)
        page.keyboard.press("Space")
        alignment=[]
        for attempt in range(121):
            beginning=page.evaluate(JUDGE)
            alignment.append(dict(elapsed_ms=attempt*50,**beginning))
            if beginning["is_actionable"] is True:
                break
            page.clock.run_for(50)
        else:
            return dict(alignment=alignment,timeout="actionable",wall_s=round(perf_counter()-started,3))
        rows=[]
        for step in range(60):
            key=("ArrowLeft","ArrowUp","ArrowRight","ArrowDown")[step%4]
            page.keyboard.press(key)
            page.clock.run_for(200)
            state=page.evaluate(JUDGE)
            rows.append(state)
            if state["terminal"]["isTerminal"]:
                break
        return dict(beginning=beginning,alignment=alignment,states=rows,wall_s=round(perf_counter()-started,3))


with sync_playwright() as driver:
    browser=driver.chromium.launch(executable_path="/usr/bin/chromium",args=["--disable-gpu"])
    for game in GAMES:
        for seed in SEEDS:
            for arm in ("A1","A2"):
                try:
                    print(json.dumps(dict(game=game,seed=seed,arm=arm,**run(browser,game,seed))),flush=True)
                except Exception as exc:
                    print(json.dumps(dict(game=game,seed=seed,arm=arm,error=str(exc))),flush=True)
