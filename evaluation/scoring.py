"""Normalized score arithmetic; not an official evaluation harness."""
from math import isfinite
from statistics import fmean

def normalize(value: float, floor: float, human: float) -> float:
    if not all(isfinite(x) for x in (value, floor, human)):
        raise ValueError("non-finite score")
    if human == floor:
        raise ValueError("human reference equals floor")
    return max(0.0, min(1.0, (value - floor) / (human - floor)))

def mean_score(rows):
    scores = [normalize(*row) for row in rows]
    if not scores:
        raise ValueError("empty evaluation")
    return fmean(scores)
