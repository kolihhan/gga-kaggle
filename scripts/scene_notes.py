# Source under test: Ozertuu GGA V21 (Apache-2.0), Kaggle scriptVersionId 378721190.
# Change: project only LEARNED into actor notes for action-ineligible advice.
"""GGA-24 engineering preflight for the pinned V21 generic-only source.

Hypothesis: delayed advice marked ineligible for direct actions can still put
obsolete PLAN and SCREEN text in the next actor request. Compare only the actor
notes projection. Preserve learned text, scorer history, journal and fresh
advice. Stop on any fresh difference, remaining stale field or lost LEARNED.
Does not run a game, load the model or measure frequency or score.
"""
import ast
import hashlib
import json
import re
import sys
from itertools import product
from pathlib import Path
from types import SimpleNamespace

PIN = "fd3ffb6f32e7e93a091176e6c5a5b443cf289651f1ac5596dee83a72ce6e407a"
BEFORE = "        if notes:\n            self.notes = '\\n'.join(notes)"
AFTER = """        if not allow_actions:
            self.notes = '\\n'.join(n for n in notes if n.startswith('LEARNED: '))
        elif notes:
            self.notes = '\\n'.join(notes)"""


def candidate(source):
    assert source.count(BEFORE) == 1 and AFTER not in source
    changed = source.replace(BEFORE, AFTER, 1)
    assert changed.replace(AFTER, BEFORE, 1) == source
    ast.parse(changed)
    return changed


def read_methods(source):
    # Use the two real methods only. No notebook initialization or model code.
    tree = ast.parse(source)
    agent, = [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "QwenAgent"]
    methods = [n for n in agent.body if isinstance(n, ast.FunctionDef)
               and n.name in {"_read_advice", "_act_prompt"}]
    assert len(methods) == 2
    scope = {"re": re}
    for n in tree.body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name):
            k = n.targets[0].id
            if k in {"JOURNAL_NOTE_MAX", "JOURNAL_N", "JOURNAL_FIELD_MAX"}:
                scope[k] = ast.literal_eval(n.value)
    exec(compile(ast.Module(body=methods, type_ignores=[]), "v21_pinned", "exec"), scope)
    return scope


def project(scope, message, fresh):
    called = []
    state = SimpleNamespace(notes="PLAN: PREVIOUS", journal=[], scores=[],
        _brief=lambda *_: "", _time=lambda *_: "", _warnings=lambda *_: "",
        _log_text=lambda *_: "", _turn_advice=lambda *_: called.append("turn"),
        _ctl_advice=lambda *_: called.append("ctl"))
    scope["_read_advice"](state, message, 5., allow_actions=fresh)
    prompt = scope["_act_prompt"](state, {}, 6., "", "")
    return prompt, state.journal, state.scores, called


def check(path):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != PIN:
        raise ValueError("V21 generic-only source hash mismatch")
    src, = [s for c in json.loads(raw)["cells"] if "class QwenAgent:" in (s := "".join(c["source"]))]
    arms = [read_methods(s) for s in (src, candidate(src))]
    fields = ("SCREEN: OBSOLETE_VIEW", "PLAN: OBSOLETE_MOVE", "LEARNED: RULE", "SCORE: 4")
    counts = [0, 0]
    for bits in product([False, True], repeat=len(fields)):
        message = "\n".join(field for field, present in zip(fields, bits) if present)
        for fresh in (True, False):
            a, b = [project(s, message, fresh) for s in arms]
            assert a[1:] == b[1:]
            if fresh:
                assert a == b and a[-1] == ["ctl", "turn"]
            else:
                assert b[-1] == [] and ("LEARNED: RULE" in b[0]) == bits[2]
                for i, row in enumerate((a, b)):
                    counts[i] += int("OBSOLETE_" in row[0])
                assert "PREVIOUS" not in b[0]
    assert counts == [12, 0]
    print("fresh identical=16/16, ineligible field propagation=%s/16 -> %s/16" % tuple(counts))


if __name__ == "__main__":
    check(sys.argv[1])
