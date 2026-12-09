"""Private public-sample control. Logs aggregates, not frames or game content."""
from time import monotonic, perf_counter, sleep
from telemetry import Evidence

SAMPLE = "asteroid_capitalist"

def run_practice(arm, game_factory, agent_factory, action_type, model, seconds=30, cadence=0):
    if type(seconds) is not int or not 1 <= seconds <= 60:
        raise ValueError("private practice duration out of bounds")
    ev = Evidence(arm)
    game = game_factory(SAMPLE)
    original = model.generate
    accepted_skip = accepted_non_skip = refused = terminal_race = 0
    if arm == "active":
        model.generate = lambda *a, **kw: ev.call_inference(lambda: original(*a, **kw))
    terminal = False
    start = perf_counter()
    try:
        game.initialize({"minutes": seconds / 60})
        tools = game.tools()
        agent = agent_factory() if arm == "active" else None
        deadline = monotonic() + seconds + 20
        while not game.is_terminal() and monotonic() < deadline and ev.obs < 10000:
            start_turn = monotonic()
            obs = game.get_observation()
            ev.observe()
            if game.is_terminal():
                break
            action = agent.step(obs, tools) if agent is not None else action_type("skip", {})
            if game.is_terminal():
                terminal_race += 1
                break
            reply = game.handle_tool(action.tool, action.params)
            if isinstance(reply, dict) and reply.get("ok") is True:
                if action.tool == "skip":
                    accepted_skip += 1
                else:
                    accepted_non_skip += 1
            elif game.is_terminal():
                terminal_race += 1
            else:
                refused += 1
            if cadence:
                sleep(max(0, min(cadence - (monotonic() - start_turn), deadline - monotonic())))
        terminal = bool(game.is_terminal())
    finally:
        try:
            game.stop()
        finally:
            if arm == "active":
                model.generate = original
    return {**ev.summary(), "sample": SAMPLE, "configured_seconds": seconds,
            "wall_seconds": round(perf_counter() - start, 3), "terminal": terminal,
            "accepted_skip": accepted_skip, "accepted_non_skip": accepted_non_skip,
            "refused": refused, "terminal_race": terminal_race,
            "real_agent_evidence": arm == "active" and terminal and ev.obs > 0
                                    and bool(ev.ms) and accepted_non_skip > 0}
