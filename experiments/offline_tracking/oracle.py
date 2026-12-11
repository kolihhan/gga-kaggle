"""Phase 0 diagnostic. Run against pinned Off Line served on localhost:8174."""
from pathlib import Path
from time import perf_counter
import json
import os
import shutil
import subprocess
import textwrap

# Reuse the exact public-original harness and policy from the failure commit.
base = "96d9610c8ae4366cf608b24d2ba8538eb1417db5"
workflow = ".github/workflows/gga-offline-vision-control-20261211.yml"
source = subprocess.check_output(["git", "show", f"{base}:{workflow}"], text=True)
source = textwrap.dedent(source.split('test.py" <<\'PY\'\n', 1)[1].split('\n          PY\n', 1)[0])
vision = source.split('vision="""', 1)[1].split('"""', 1)[0]
from datetime import datetime, timezone, timedelta
from playwright.sync_api import sync_playwright

origin = datetime(2026, 1, 1, tzinfo=timezone.utc)
def play(browser,seed,tracking):
    with browser.new_context() as context:
        page=context.new_page()
        page.clock.install(time=origin)
        page.clock.pause_at(origin+timedelta(seconds=1))
        page.add_init_script(f"let seed={seed};Math.random=()=>{{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}}")
        page.goto("http://127.0.0.1:8174/",wait_until="load")
        page.clock.run_for(150)
        page.keyboard.press("Space")
        page.clock.run_for(100)
        def shown():
            return page.evaluate("""() => ({
              live: !!gameScene.visible,
              points:gameScene.visible ? Number(scoreText.content) :
                Number(String(startScoreText.content).match(/\\d+$/)?.[0] ?? -1)})""")
        first=shown()
        assert first['live'] and first['points']>=0
        estimate=256
        age=0
        inferred=0
        misses=0
        moves=0
        ticks=0
        for t in range(180):
            if not shown()["live"]: break
            x,cost=page.evaluate(vision)
            x = page.evaluate("() => player.x + 16")
            if x is None:
                misses+=1
                age+=1
                if tracking and age<=5:
                    x=estimate
                    inferred+=1
            else:
                estimate=x
                age=0
            goal=256
            if cost[1]>=12:
                goal=min((212,300),key=lambda v:(cost[0 if v==212 else 2],abs(v-(x if x is not None else 256))))
            if tracking: goal = min(272, max(240, goal))
            action=None if x is None or abs(goal-x)<=12 else ('ArrowRight' if goal>x else 'ArrowLeft')
            if action:
                page.keyboard.down(action)
                # One ~16 px pulse and then neutral; never carry a key across decisions.
                page.clock.run_for(67)
                page.keyboard.up(action)
                moves+=1
                estimate+=16 if action=="ArrowRight" else -16
                page.clock.run_for(33)
            else: page.clock.run_for(100)
            ticks+=1
        last=shown()
        assert last["points"]>=0
        return dict(points=last["points"],ticks=ticks,still_alive=last["live"],misses=misses,moves=moves,inferred=inferred)

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=shutil.which("chromium"), args=["--disable-gpu"])
    for index, seed in enumerate((131, 173, 227, 281, 347)):
        for tracking in ((False, True) if index % 2 == 0 else (True, False)):
            start = perf_counter()
            outcome = play(browser, seed, tracking)
            print(json.dumps(dict(seed=seed, tracking=tracking, wall_s=round(perf_counter()-start, 3), **outcome)), flush=True)
    browser.close()
