"""Read rendered tile labels and positions, and send public arrow keys."""
import json
from time import perf_counter

from playwright.sync_api import sync_playwright

KEYS = ("ArrowLeft", "ArrowDown", "ArrowRight", "ArrowUp")
SEEDS = (1049, 1277, 1559, 1831, 2063)
READ = r"""() => ({
    tiles: Array.from(document.querySelectorAll('.tile')).map(tile => [
        tile.className.match(/tile-position-(\d)-(\d)/).slice(1).map(Number),
        Number(tile.querySelector('.tile-inner').textContent)
    ]),
    score: Number(document.querySelector('.score-container').firstChild.textContent),
    over: document.querySelector('.game-message').classList.contains('game-over')
})"""


def observe(page):
    state = page.evaluate(READ)
    board = [[0] * 4 for _ in range(4)]
    for (x, y), value in state["tiles"]:
        board[y - 1][x - 1] = max(board[y - 1][x - 1], value)
    return board, state["score"], state["over"]


def would_change(board, key):
    lines = list(zip(*board)) if key in ("ArrowUp", "ArrowDown") else board
    for line in lines:
        if key in ("ArrowRight", "ArrowDown"):
            line = line[::-1]
        values = [value for value in line if value]
        if list(line[:len(values)]) != values or any(a == b for a, b in zip(values, values[1:])):
            return True
    return False


def play(browser, seed, replace):
    started = perf_counter()
    with browser.new_context() as context:
        page = context.new_page()
        page.clock.install()
        page.add_init_script(f"""
            let rng = {seed};
            Math.random = () => {{
                rng = (Math.imul(1664525, rng) + 1013904223) >>> 0;
                return rng / 4294967296;
            }};
        """)
        page.goto("http://127.0.0.1:8175/")
        page.clock.run_for(34)
        board, score, over = observe(page)
        assert sum(value > 0 for row in board for value in row) == 2 and score == 0
        invalid = replacements = presses = 0
        for turn in range(120):
            if over:
                break
            order = KEYS[turn % 4:] + KEYS[:turn % 4]
            key = order[0]
            if replace and not would_change(board, key):
                key = next(candidate for candidate in order if would_change(board, candidate))
                replacements += 1
            page.keyboard.press(key)
            page.clock.run_for(34)
            next_board, next_score, over = observe(page)
            assert next_score >= score
            invalid += next_board == board
            presses += 1
            board, score = next_board, next_score
        return dict(seed=seed, replace=replace, score=score, invalid=invalid,
                    replacements=replacements, presses=presses, game_over=over,
                    wall_s=round(perf_counter() - started, 3))


with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path="/usr/bin/chromium", args=["--disable-gpu"])
    for index, seed in enumerate(SEEDS):
        for replace in ((False, True) if index % 2 == 0 else (True, False)):
            print(json.dumps(play(browser, seed, replace)), flush=True)
    browser.close()
