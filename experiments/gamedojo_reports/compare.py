"""Easy/hard duration discrimination within publicly released demonstrations.

Frozen: five seeds 1–5, fixed four cases. Only keep duration as a descriptive
difficulty discriminator if >=3 cases have positive median hard-minus-easy
gameplay seconds among matched wins, with all 20 pairs present. No videos.
"""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from statistics import median
from time import perf_counter
from urllib.error import HTTPError
from urllib.request import urlopen

REV = "59a134e6d6a88c9cd419dfd871db660870a9d271"
ROOT = f"https://huggingface.co/datasets/THUSI-Lab/GameDojo/resolve/{REV}/dataset"
CASES = ("battlecity/brick_front", "doom/cyberdemon", "terraria/king_slime",
         "minecraft/minecraft_iron_golem")
SEEDS = range(1,6)


def fetch(key):
    case, tier, seed = key
    try:
        with urlopen(f"{ROOT}/{case}/{tier}/seed-{seed:04d}/report.json",timeout=8) as response:
            raw=response.read(100000)
    except HTTPError as exc:
        if exc.code != 404:
            raise
        return key, {"outcome": None, "missing_http": 404}
    report=json.loads(raw)
    canonical = "3d/minecraft_iron_golem" if case == "minecraft/minecraft_iron_golem" else case
    assert (report["case"],report["tier"],report["seed"]) == (canonical,tier,seed), (key,report["case"],report["tier"],report["seed"])
    result={k:report.get(k) for k in ("outcome","seconds","wall_seconds","rules","boss_damage")}
    return key, dict(**result,sha256=hashlib.sha256(raw).hexdigest())


start=perf_counter()
keys=[(case,tier,seed) for case in CASES for tier in ("easy","hard") for seed in SEEDS]
with ThreadPoolExecutor(max_workers=8) as pool:
    reports=dict(pool.map(fetch,keys))
passed=0
for case in CASES:
    deltas=[]
    for seed in SEEDS:
        a,b=(reports[case,tier,seed] for tier in ("easy","hard"))
        if a["outcome"]==b["outcome"]=="win":
            deltas.append(b["seconds"]-a["seconds"])
        print(json.dumps(dict(case=case,seed=seed,easy=a,hard=b)))
    change=median(deltas) if deltas else None
    passed+=len(deltas)==5 and change>0
    print(json.dumps(dict(case=case,win_pairs=len(deltas),median_delta_s=change,
                          longer=sum(d>0 for d in deltas),shorter=sum(d<0 for d in deltas),
                          ties=sum(d==0 for d in deltas))))
print(json.dumps(dict(revision=REV,positive_games=passed,complete_pairs=sum(all(reports[c,t,s]["outcome"] is not None for t in ("easy","hard")) for c in CASES for s in SEEDS),
                      keep=passed>=3 and all(r["outcome"] is not None for r in reports.values()),wall_s=perf_counter()-start)))
