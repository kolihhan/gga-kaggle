"""Synthetic CLI fixtures only. These are not GGA experiment results."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

GAMES = ("asteroid_capitalist", "blarglike", "cavebots", "off_line")
BASE = "489780498b9a9a18b378b7fa6b7325aae7647662e4d5d34b38a4d1364965186c"


class GateTest(unittest.TestCase):
    def setUp(self):
        self.plan = dict(hypothesis="A single mechanism increases score", mechanism="one toggle",
                         frozen_at=10, baseline=BASE, candidate="b" * 64,
                         implementation="fixture:diff", harness="c" * 64, runtime="d" * 64,
                         budget_s=600, wall_cap_s=650, minimum_gain=0.02,
                         starts=dict.fromkeys(GAMES, "start-1"), ab_pairs=1)
        self.evidence = dict(source="official_sample_export",
                             attestations=dict(spec="fixture:spec", rights="fixture:rights",
                                               provenance="fixture:export", single_change="fixture:review"),
                             runs=[])
        for i in range(12):
            phase, arm = ("AA", "A") if i < 10 else ("AB", "A" if i == 10 else "B")
            self.evidence["runs"].append(dict(
                phase=phase, arm=arm, pair=1 if phase == "AB" else None,
                run_id=str(i), receipt=f"fixture:run{i}", started_at=11+i*10, ended_at=20+i*10,
                implementation=self.plan["baseline" if arm == "A" else "candidate"],
                harness=self.plan["harness"], runtime=self.plan["runtime"], budget_s=600,
                games=[dict(game=g, start="start-1", score=0.5 if arm == "A" else 0.6,
                            wall_s=610, status="completed") for g in GAMES]))

    def run_gate(self, *, tamper=False, evidence=True):
        with tempfile.TemporaryDirectory() as folder:
            plan = Path(folder) / "plan.json"
            export = Path(folder) / "export.json"
            plan.write_text(json.dumps(self.plan))
            digest = hashlib.sha256(plan.read_bytes()).hexdigest()
            if tamper:
                plan.write_text(plan.read_text() + " ")
            if evidence:
                export.write_text(json.dumps(self.evidence))
            result = subprocess.run([sys.executable, "evaluation/official_gate.py", str(plan),
                                     digest, str(export)], capture_output=True, text=True)
            return json.loads(result.stdout)

    def test_recomputes_scores(self):
        result = self.run_gate()
        self.assertEqual(result["disposition"], "REVIEW")
        self.assertAlmostEqual(result["mean_gain"], 0.1)

    def test_stops_when_gain_does_not_exceed_noise(self):
        for row in self.evidence["runs"][-1]["games"]:
            row["score"] = 0.51
        for row in self.evidence["runs"][0]["games"]:
            row["score"] = 0.53
        self.assertEqual(self.run_gate()["disposition"], "STOP")

    def test_blocks_unmatched_incomplete_or_unattested_evidence(self):
        self.assertEqual(self.run_gate(evidence=False)["disposition"], "BLOCKED")
        self.assertEqual(self.run_gate(tamper=True)["disposition"], "BLOCKED")
        self.evidence["runs"][-1]["games"].pop()
        self.assertEqual(self.run_gate()["disposition"], "BLOCKED")
        self.setUp()
        self.evidence["runs"][-1]["games"][0]["start"] = "other"
        self.assertEqual(self.run_gate()["disposition"], "BLOCKED")
        self.setUp()
        del self.evidence["attestations"]["rights"]
        self.assertEqual(self.run_gate()["disposition"], "BLOCKED")

    def test_blocks_invalid_runtime_score_or_stage_order(self):
        for field, value in (("score", 1.1), ("wall_s", 651), ("status", "timeout")):
            with self.subTest(field=field):
                self.setUp()
                self.evidence["runs"][-1]["games"][0][field] = value
                self.assertEqual(self.run_gate()["disposition"], "BLOCKED")
        self.setUp()
        self.evidence["runs"][-1]["started_at"] = 15
        self.assertEqual(self.run_gate()["disposition"], "BLOCKED")
