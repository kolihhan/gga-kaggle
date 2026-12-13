import json
from collections import defaultdict
from pathlib import Path

rows = [json.loads(line) for line in Path("run.jsonl").read_text().splitlines()]
assert rows[-1]["stage"] == "complete"
steps = defaultdict(list)
for row in rows:
    if row["stage"] == "step":
        steps[row["game"], row["arm"]].append(row)
for row in rows:
    if row["stage"] != "aa":
        continue
    arms = [row[label] for label in ("A1", "A2")]
    for arm in arms:
        trace = steps[arm["game"], arm["arm"]]
        if "error" not in arm:
            assert trace[-1]["i"] == arm["steps"] == len(trace)
            assert trace[-1]["state"] == arm["end"]
            assert max(r["state"]["native"] or 0 for r in trace) == arm["peak"]
    a, b = (steps[arm["game"], arm["arm"]] for arm in arms)
    score_mismatches = sum(x["state"]["native"] != y["state"]["native"] for x, y in zip(a, b))
    print(json.dumps(dict(game=arms[0]["game"], passed=row["passed"],
                          shared_steps=min(len(a), len(b)), score_mismatches=score_mismatches,
                          arms=arms)))
print(json.dumps(rows[-1]))
