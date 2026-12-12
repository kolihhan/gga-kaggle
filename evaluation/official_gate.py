"""Review a local evidence manifest for one official four-sample GGA experiment."""
import argparse
import hashlib
import json
from math import isfinite
from pathlib import Path
import re
from statistics import fmean

GAMES = ("asteroid_capitalist", "blarglike", "cavebots", "off_line")
V21 = "489780498b9a9a18b378b7fa6b7325aae7647662e4d5d34b38a4d1364965186c"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def number(value, low, high=float("inf")):
    return type(value) in (float, int) and isfinite(value) and low <= value <= high


def text(value):
    return isinstance(value, str) and bool(value.strip())


def review(plan_path, digest, export_path):
    require(export_path.is_file(), "missing sanctioned official four-sample score export")
    data = plan_path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == digest, "preregistration hash mismatch")
    plan = json.loads(data)
    export = json.loads(export_path.read_bytes())
    require(export["source"] == "official_sample_export", "official export required")
    for key in ("provenance", "spec", "rights", "single_change"):
        require(text(export["attestations"].get(key)), f"missing human attestation: {key}")
    for key in ("hypothesis", "mechanism", "implementation"):
        require(text(plan.get(key)), f"missing preregistration field: {key}")
    for key in ("candidate", "harness", "runtime"):
        require(re.fullmatch(r"[0-9a-f]{64}", plan[key]), f"invalid {key} digest")
    require(plan["baseline"] == V21 and plan["candidate"] != V21, "pin unchanged V21 as A")
    require(set(plan["starts"]) == set(GAMES), "all four registered starts required")
    require(all(map(text, plan["starts"].values())), "empty registered start")
    require(number(plan["frozen_at"], 0) and number(plan["minimum_gain"], 0, 1),
            "invalid freeze time or gain threshold")
    require(number(plan["budget_s"], 1) and number(plan["wall_cap_s"], plan["budget_s"]),
            "invalid registered runtime budget")
    count = plan["ab_pairs"]
    require(type(count) is int and count > 0, "register at least one A/B pair")

    ids, receipts, aa, ab = set(), set(), [], {}
    for run in export["runs"]:
        run_id, receipt = run["run_id"], run["receipt"]
        require(text(run_id) and run_id not in ids, "missing or duplicate run ID")
        require(text(receipt) and receipt not in receipts, "missing or duplicate run receipt")
        ids.add(run_id)
        receipts.add(receipt)
        for key in ("harness", "runtime", "budget_s"):
            require(run[key] == plan[key], f"{run_id}: mismatched {key}")
        start, end = run["started_at"], run["ended_at"]
        require(number(start, plan["frozen_at"]) and start > plan["frozen_at"]
                and number(end, start) and end > start, f"{run_id}: invalid run timing")
        arm = run["arm"]
        require(arm in ("A", "B"), "invalid arm")
        require(run["implementation"] == (V21 if arm == "A" else plan["candidate"]),
                f"{run_id}: implementation mismatch")
        rows = run["games"]
        require([row["game"] for row in rows] == list(GAMES), f"{run_id}: four ordered samples required")
        for row in rows:
            require(row["start"] == plan["starts"][row["game"]], f"{run_id}: unmatched start")
            require(row["status"] == "completed" and number(row["wall_s"], 0.001, plan["wall_cap_s"]),
                    f"{run_id}: incomplete, timed out or over budget")
            require(number(row["score"], 0, 1), f"{run_id}: invalid normalized score")
        if run["phase"] == "AA":
            require(arm == "A" and run.get("pair") is None, "A/A must repeat unchanged A")
            aa.append(run)
        else:
            pair = run["pair"]
            require(run["phase"] == "AB" and type(pair) is int and 1 <= pair <= count,
                    "invalid stage or unregistered pair")
            arms = ab.setdefault(pair, {})
            require(arm not in arms, "duplicate pair arm")
            arms[arm] = run

    require(len(aa) == 10, "ten actual four-game A/A repeats required")
    require(len(ab) == count and all(set(arms) == {"A", "B"} for arms in ab.values()),
            "registered four-game A/B pairs incomplete")
    require(max(run["ended_at"] for run in aa) <= min(
        run["started_at"] for arms in ab.values() for run in arms.values()),
        "A/B began before A/A completed")

    def mean(run):
        return fmean(row["score"] for row in run["games"])

    aa_means = [mean(run) for run in aa]
    noise = max(aa_means) - min(aa_means)
    pairs = []
    for pair, arms in sorted(ab.items()):
        a, b = arms["A"], arms["B"]
        deltas = {x["game"]: y["score"] - x["score"] for x, y in zip(a["games"], b["games"])}
        pairs.append(dict(pair=pair, a=a["run_id"], b=b["run_id"], deltas=deltas,
                          mean_gain=fmean(deltas.values()),
                          wall_s={arm: sum(row["wall_s"] for row in run["games"])
                                  for arm, run in arms.items()}))
    gain = fmean(pair["mean_gain"] for pair in pairs)
    reviewable = gain - max(noise, plan["minimum_gain"]) > 1e-12
    return dict(disposition="REVIEW" if reviewable else "STOP", aa_noise=noise, aa_scores=aa_means,
                mean_gain=gain, pairs=pairs, implementation=plan["implementation"],
                evidence=str(export_path), evidence_sha256=hashlib.sha256(export_path.read_bytes()).hexdigest(),
                prereg_sha256=digest, attestations=export["attestations"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("frozen_sha256")
    parser.add_argument("official_export_manifest", type=Path)
    args = parser.parse_args()
    try:
        result = review(args.plan, args.frozen_sha256, args.official_export_manifest)
    except (ValueError, OSError, TypeError, KeyError, AttributeError) as exc:
        result = dict(disposition="BLOCKED", reason=str(exc))
    print(json.dumps(result, indent=2))
    return 2 if result["disposition"] == "BLOCKED" else 0


if __name__ == "__main__":
    raise SystemExit(main())
