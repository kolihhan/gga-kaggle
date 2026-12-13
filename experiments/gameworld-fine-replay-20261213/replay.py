import asyncio
import hashlib
import json
import logging
from pathlib import Path
from time import perf_counter

from catalog.games import load_game
from catalog.tasks import load_task
from runtime import Agent, GameEnv, RuntimeConfig
from utils import setup_logging

CASES = (
    ("01_2048", "01_01", 96, 16),
    ("05_breakout", "05_01", 500, 100),
    ("07_chrome-dino", "07_01", 50, 5),
    ("23_pacman", "23_01", 330, 30),
)
TAPES = Path("/tmp/gga-gameworld-published")


def emit(**row):
    print(json.dumps(row), flush=True)


async def snapshot(env):
    shot = await env.capture_state()
    s = shot.state if shot else {}
    return dict(seed=s["seed"], status=s["status"], actionable=s["is_actionable"],
                native=s["game_state"].get("score"), game_ms=s["gameTimeMs"],
                terminal=s["terminal"]["isTerminal"])


async def replay(game_id, task_id, arm):
    started = perf_counter()
    game, task = load_game(game_id), load_task(game_id, task_id)
    tape = (TAPES / f"{task_id}.actions.json").read_bytes()
    actions = json.loads(tape)
    env = GameEnv(RuntimeConfig(url=f"http://127.0.0.1:18176/benchmark/{game_id}/",
                                game_id=game_id, task_id=task_id, game_url_suffix=task.game_url_suffix,
                                width=game.width, height=game.height, speed_multiplier=game.speed_multiplier,
                                random_seed=42), headless=True)
    agent = Agent("offline-tape", "general", None, controls=game.game_roles[0].controls.copy())
    row = dict(game=game_id, task=task_id, arm=arm)
    try:
        async with asyncio.timeout(85):
            await env.start()
            await env.pause_game()
            initial = await snapshot(env)
            if initial["seed"] != 42 or not initial["actionable"]:
                raise RuntimeError(f"Invalid initial state {initial}")
            page = env.game_manager.page
            executor = env._get_executor(agent)
            for action in actions:
                check = executor.inspect_action(action)
                if not check["is_valid"]:
                    raise RuntimeError(f"Invalid published action: {check['reason']}")
            emit(stage="start", **row, state=initial, wall_s=perf_counter()-started,
                 tape_sha256=hashlib.sha256(tape).hexdigest(), actions=len(actions))
            peak = initial["native"] or 0
            stop = "tape_end"
            state = initial
            for i, action in enumerate(actions, 1):
                await env.resume_game()
                if arm == "B" and i > 1:
                    await asyncio.sleep(.025)
                before = perf_counter()-started
                await env.execute_action(agent, action, already_normalized=True)
                after = perf_counter()-started
                await env.pause_game()
                state = await snapshot(env)
                events = await page.evaluate("() => window.__replayEvents.splice(0)")
                emit(stage="step", **row, i=i, state=state, wall_start_s=before,
                     wall_end_s=after, key_event_times=events)
                peak = max(peak, state["native"] or 0)
                if state["terminal"]:
                    stop = "terminal"
                    break
                if state["game_ms"] - initial["game_ms"] >= 70000:
                    stop = "game_clock_cap"
                    break
                await asyncio.sleep(.05)
            return dict(**row, initial=initial, end=state, peak=peak, steps=i, stop=stop,
                        wall_s=perf_counter()-started)
    except Exception as exc:
        return dict(**row, error=type(exc).__name__, reason=str(exc).splitlines()[0] if str(exc) else "",
                    wall_s=perf_counter()-started)
    finally:
        await env.close_game()


def qualify(a, b, floor, tol):
    return ("error" not in a and "error" not in b
            and a["initial"]["status"] == b["initial"]["status"]
            and a["initial"]["native"] == b["initial"]["native"]
            and a["end"]["terminal"] == b["end"]["terminal"]
            and a["stop"] != "game_clock_cap" and b["stop"] != "game_clock_cap"
            and min(a["peak"], b["peak"]) >= floor and abs(a["peak"]-b["peak"]) <= tol)


async def main():
    base = {}
    passed = []
    for game, task, floor, tol in CASES:
        a, aa = [await replay(game, task, arm) for arm in ("A1", "A2")]
        emit(stage="aa", A1=a, A2=aa, passed=qualify(a, aa, floor, tol))
        base[game] = (a, aa)
        passed.append(qualify(a, aa, floor, tol))
    if not all(passed):
        emit(stage="complete", decision="STOP_AA", passed=passed, b_started=False)
        return
    effects = []
    errors = []
    for game, task, _, tol in CASES:
        b = await replay(game, task, "B")
        a, aa = base[game]
        valid = "error" not in b and b["stop"] != "game_clock_cap"
        d = [b["peak"]-x["peak"] for x in (a, aa)] if valid else []
        shifted = len(d)==2 and (min(d)>=tol or max(d)<=-tol)
        emit(stage="ab", game=game, B=b, peak_deltas=d, changed=shifted)
        effects.append(shifted)
        errors.append(not valid)
    emit(stage="complete", b_started=True, decision="SENSITIVE" if sum(effects)>=3 and not any(errors) else "STOP")


if __name__ == "__main__":
    setup_logging(logging.CRITICAL)
    asyncio.run(main())
