import csv
import json
from collections import defaultdict
from statistics import mean


def summarize(rows):
    a = [int(r["A_score"]) for r in rows]
    b = [int(r["B_score"]) for r in rows]
    d = [right - left for left, right in zip(a, b)]
    return {
        "n": len(d),
        "A": mean(a),
        "B": mean(b),
        "delta": mean(d),
        "wins": sum(x > 0 for x in d),
        "losses": sum(x < 0 for x in d),
        "ties": d.count(0),
        "terminal": [sum(r[f"{arm}_terminal"] == "True" for r in rows) for arm in ("A", "B")],
    }


def main():
    with open("aa.csv", newline="") as f:
        aa = list(csv.DictReader(f))
    with open("pairs.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(aa) == 16 and all(r["matched_evaluations"] == r["evaluation_count"] == "32" for r in aa)
    assert len(rows) == 512 and len({(r["order"], r["game"], r["seed"]) for r in rows}) == 512
    identity = [r for r in rows if r["position"] == "1"]
    assert len(identity) == 128
    assert all(r[f"A_{k}"] == r[f"B_{k}"] for r in identity for k in ("score", "ticks", "terminal"))
    groups = defaultdict(lambda: defaultdict(list))
    for r in rows:
        if r["position"] != "1":
            groups[r["game"]][r["previous"]].append(r)
    games = {}
    approved = 0
    veto = False
    assert len(groups) == 4
    for game, predecessors in sorted(groups.items()):
        assert len(predecessors) == 3 and all(len(chunk) == 32 for chunk in predecessors.values())
        subgroup = {prev: summarize(chunk) for prev, chunk in sorted(predecessors.items())}
        total = summarize([r for chunk in predecessors.values() for r in chunk])
        signs = [v["delta"] for v in subgroup.values()]
        approved += total["delta"] >= .10 and sum(d > 0 for d in signs) >= 2
        veto |= total["delta"] <= -.10 or all(d < 0 for d in signs)
        games[game] = dict(total, predecessors=subgroup)
    print(json.dumps(dict(aa_episodes=512, identity_pairs=128, transfer_pairs=384,
                          games_passing=approved, regression_veto=veto,
                          decision="REVIEW" if approved >= 3 and not veto else "STOP",
                          games=games), indent=2))


if __name__ == "__main__":
    main()
