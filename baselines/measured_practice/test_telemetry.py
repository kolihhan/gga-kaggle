import unittest
from telemetry import Evidence

class Tests(unittest.TestCase):
    def test_noop_and_missing_score_are_not_win(self):
        v = Evidence("noop")
        v.observe(); v.observe()
        d = v.summary()
        self.assertEqual(d["observations"], 2)
        self.assertIsNone(d["practice_raw_score"])
        self.assertFalse(d["real_agent_evidence"])

    def test_counts_only_successful_generation_and_dispatch(self):
        v = Evidence("active")
        v.observe()
        with self.assertRaises(RuntimeError): v.call_inference(lambda: (_ for _ in ()).throw(RuntimeError()))
        self.assertEqual(v.summary()["inferences"], 0)
        with self.assertRaises(RuntimeError): v.call_dispatch(lambda: (_ for _ in ()).throw(RuntimeError()))
        v.call_dispatch(lambda: True)
        self.assertFalse(v.summary()["real_agent_evidence"])
        v.call_inference(lambda: [1])
        self.assertTrue(v.summary()["real_agent_evidence"])
        self.assertEqual(v.summary()["dispatch_completed"], 1)
        self.assertEqual(v.summary()["inference_errors"], 1)
        self.assertEqual(v.summary()["dispatch_errors"], 1)
        self.assertIsNotNone(v.summary()["inference_ms_p95"])

    def test_score_rejects_invalid_non_numeric(self):
        v = Evidence("active")
        for x in (False, "100", float("nan"), float("inf")):
            v.record_practice_score(x)
            self.assertIsNone(v.summary()["practice_raw_score"])
        v.record_practice_score(0)
        self.assertEqual(v.summary()["practice_raw_score"], 0)
        self.assertFalse(v.summary()["real_agent_evidence"])

if __name__ == "__main__":
    unittest.main()
