"""Aggregate-only evidence for one public practice run."""
import math
from time import perf_counter

class Evidence:
    def __init__(self, arm):
        if arm not in {"active", "noop"}:
            raise ValueError("invalid arm")
        self.arm = arm
        self.obs = self.inference_errors = self.dispatch_errors = self.dispatched = 0
        self.ms = []
        self.score = None

    def observe(self):
        self.obs += 1

    def call_inference(self, fn):
        start = perf_counter()
        try:
            result = fn()
        except Exception:
            self.inference_errors += 1
            raise
        self.ms.append((perf_counter() - start) * 1000)
        return result

    def call_dispatch(self, fn):
        try:
            result = fn()
        except Exception:
            self.dispatch_errors += 1
            raise
        if result is not False:
            self.dispatched += 1
        return result

    def record_practice_score(self, value):
        if type(value) in (int, float) and math.isfinite(value):
            self.score = value

    def summary(self):
        durations = sorted(self.ms)
        return {"arm": self.arm, "observations": self.obs, "inferences": len(durations),
                "inference_errors": self.inference_errors,
                "dispatch_completed": self.dispatched, "dispatch_errors": self.dispatch_errors,
                "inference_ms_p95": round(durations[math.ceil(len(durations) * .95) - 1], 2) if durations else None,
                "practice_raw_score": self.score,
                "real_agent_evidence": self.arm == "active" and bool(self.obs and durations and self.dispatched)}
