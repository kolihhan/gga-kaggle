"""Recompute a public score sensitivity check when four-game A/A is unstable.

Input: PlayBench dc7ac3c three-stage runs.csv. C1 starts and raw max_x are
transcribed from arXiv 2612.17023v1, Appendix D, Table S8.
"""
import csv
import json
from collections import Counter, defaultdict
from statistics import fmean, harmonic_mean
import sys

BASELINE_X = {"1-1": (1996, 898, 882), "2-1": (440, 493, 450), "1-4": (478, 487, 228)}
GOALS = {"1-1": 3161, "2-1": 3193, "1-4": 2244}


def score(stage, x):
    return min(69.9, round(70 * max(0, min(1, (x-40)/(GOALS[stage]-40))), 2))


with open(sys.argv[1], newline="") as file:
    rows=[row for row in csv.DictReader(file) if row["phase"]=="blind"]
baseline = {(stage,warmup):score(stage,x)
            for stage,xs in BASELINE_X.items() for warmup,x in zip((11,29,47),xs)}
assert len(rows)==81
assert len({(r["model"],r["stage"],r["warmup_ticks"]) for r in rows})==81
assert {(r["stage"],int(r["warmup_ticks"])) for r in rows}==set(baseline)
for subset in ("all_frozen", "exclude_replaced_and_known_empty"):
    a,b,deltas=defaultdict(list),defaultdict(list),[]
    for row in rows:
        stage=row["stage"]
        if subset!="all_frozen" and (row["supplemental_replay"]=="1" or
                (row["model"]=="kimi-k3.1-pro" and stage in ("2-1","1-4"))):
            continue
        assert row["cleared"]=="0"
        value=score(stage,int(row["max_x"]))
        assert value==float(row["score"])
        control=baseline[stage,int(row["warmup_ticks"])]
        a[row["model"],stage].append(control)
        b[row["model"],stage].append(value)
        deltas.append(value-control)
    model_names=sorted({key[0] for key in a})
    gains=[harmonic_mean(fmean(b[m,s]) for s in GOALS)-harmonic_mean(fmean(a[m,s]) for s in GOALS)
           for m in model_names if all((m,s) in a for s in GOALS)]
    print(json.dumps(dict(subset=subset,pairs=len(deltas),mean_delta=fmean(deltas),
                          wins=sum(d>0 for d in deltas),losses=sum(d<0 for d in deltas),
                          ties=sum(d==0 for d in deltas),harmonic_models=len(gains),
                          mean_harmonic_delta=fmean(gains))))
