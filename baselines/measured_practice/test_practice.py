import unittest
from practice import run_practice

class Game:
    starts = []; stops = 0; fail = False
    def __init__(self, name):
        assert name == "asteroid_capitalist"
        self.turns = 0
    def initialize(self, config): self.starts.append(config)
    def tools(self): return {}
    def get_observation(self): return object()
    def is_terminal(self): return self.turns >= 3
    def handle_tool(self, tool, params):
        self.turns += 1
        if self.fail: raise OSError("no wire")
        return {"ok": self.turns != 2}
    def stop(self): Game.stops += 1
class Act:
    def __init__(self, tool, params): self.tool, self.params = tool, params
class Model:
    def generate(self, *a, **kw): return [1]
class Agent:
    def __init__(self, model): self.model = model
    def step(self, obs, tools):
        self.model.generate()
        return Act("click", {})
class Test(unittest.TestCase):
    def setUp(self):
        Game.starts.clear(); Game.stops=0; Game.fail=False
    def test_paired_arms_same_budget_ack_based(self):
        m=Model()
        args=(Game, lambda:Agent(m), Act, m, 60)
        c=run_practice("noop", *args)
        a=run_practice("active", *args)
        self.assertEqual(Game.starts,[{"minutes":1.0}]*2)
        self.assertEqual(Game.stops,2)
        self.assertEqual((c["inferences"],c["accepted_skip"],c["accepted_non_skip"]),(0,2,0))
        self.assertEqual((a["inferences"],a["accepted_skip"],a["accepted_non_skip"],a["refused"]),(3,0,2,1))
        self.assertTrue(a["real_agent_evidence"])
        self.assertIsNone(a["practice_raw_score"])
    def test_cleanup_and_generate_restore_even_on_transport_error(self):
        m=Model()
        original=m.generate
        Game.fail=True
        with self.assertRaises(OSError):
            run_practice("active",Game,lambda:Agent(m),Act,m,60)
        self.assertEqual(m.generate,original)
        self.assertEqual(Game.stops,1)
