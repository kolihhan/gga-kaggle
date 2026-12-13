import csv
import json
from collections import defaultdict
from statistics import mean


def metrics(rows):
    a, b = ([int(r[f"{side}_score"]) for r in rows] for side in "AB")
    d = [y - x for x, y in zip(a, b)]
    return dict(n=len(d), A=mean(a), B=mean(b), delta=mean(d),
                wins=sum(x > 0 for x in d), losses=sum(x < 0 for x in d), ties=d.count(0),
                positive=[sum(x > 0 for x in side) for side in (a, b)],
                terminal=[sum(r[f"{side}_terminal"] == "True" for r in rows) for side in "AB"],
                ticks=[sum(int(r[f"{side}_ticks"]) for r in rows) for side in "AB"])


def main():
    with open("aa.csv", newline="") as f:
        aa = list(csv.DictReader(f))
    assert len(aa) == 12 and all(r["matched_evaluations"] == "32" for r in aa)
    with open("pairs.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 384 and len({(r["game"], r["train_seed"], r["seed"]) for r in rows}) == 384
    groups = defaultdict(lambda: defaultdict(list))
    for r in rows:
        groups[r["game"]][r["train_seed"]].append(r)
    games = {}
    veto = False
    for game, seeds in sorted(groups.items()):
        assert len(seeds) == 3 and all(len(rs) == 32 for rs in seeds.values())
        subgroups = {seed: metrics(rs) for seed, rs in sorted(seeds.items())}
        pooled = metrics([r for rs in seeds.values() for r in rs])
        informative = pooled["delta"] >= .10 and sum(v["positive"][1] >= 8 for v in subgroups.values()) >= 2
        veto |= pooled["delta"] <= -.10 or all(v["delta"] < 0 for v in subgroups.values())
        games[game] = dict(pooled, per_seed=subgroups, informative=informative)
    keep = all(games[game]["informative"] for game in ("breakout", "freeway")) and not veto
    print(json.dumps(dict(aa_fits=12, aa_evaluations=384, pairs=384, decision="REVIEW" if keep else "RETIRE",
                          regression_veto=veto, games=games), indent=2))


if __name__ == "__main__":
    main()
