"""Classify one exact native receipt. No network, launches or submission permissions."""
import json
import math
import sys

GAMES = {"asteroid_capitalist", "blarglike", "cavebots", "off_line"}

def classify(r):
    if r.get("exact_match") is not True:
        return "RECONCILE"
    state = str(r.get("native", "")).upper().split(".")[-1]
    if state in {"QUEUED", "RUNNING", "PENDING"}:
        return "WAIT"
    if state in {"ERROR", "FAILED", "CANCELLED", "CANCELED"}:
        return "INSPECT_FAILURE"
    if state != "COMPLETE" or r.get("version_verified") is not True:
        return "RECONCILE"
    rows = r.get("rows")
    if not isinstance(rows, list) or len(rows) != 4 or not all(isinstance(x, dict) for x in rows):
        return "INCOMPLETE"
    if {x.get("game") for x in rows} != GAMES:
        return "INCOMPLETE"
    for x in rows:
        t, n, d = x.get("turns"), x.get("refused"), x.get("wall_seconds")
        if type(t) != int or t <= 0 or type(n) != int or not 0 <= n <= t:
            return "INCOMPLETE"
        if type(d) not in (float, int) or not math.isfinite(d) or d <= 0:
            return "INCOMPLETE"
        if n or d > 600:
            return "STOP"
    if any(r.get(k) is not True for k in ("gateway_parquet", "startup_ok", "total_time_ok", "environment_verified")):
        return "CHECK_RUNTIME"
    count = r.get("replacements")
    if type(count) != int or count < 0:
        return "INCOMPLETE"
    return "REVIEW_19B" if count else "NO_EFFECT"

if __name__ == "__main__":
    print(classify(json.load(sys.stdin)))
