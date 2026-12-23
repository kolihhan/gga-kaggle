"""GoClick 1600x1000 explicit per-axis coordinate scaling fix + 6 boundary test vectors.

Bug fixed (from gga-kaggle commit 92318c1e):
- Previous GoClick treated normalized 0..999 tokens directly as pixels, which only works
  for 1000x1000 viewports and makes x >= 1000 (right 37.5% of a 1600x1000 viewport)
  completely unreachable (e.g., (750, 500) landed 450px short).

Verified mapping spec:
    px_x = math.floor(x * width / 1000)
    px_y = math.floor(y * height / 1000)
"""

from __future__ import annotations

import math
import unittest
from typing import Tuple


def map_goclick_coords(
    x: float,
    y: float,
    width: int = 1600,
    height: int = 1000,
    *,
    clamp: bool = True,
) -> Tuple[int, int]:
    """Map normalized 0..1000 GoClick coordinates explicitly per-axis into viewport pixels."""
    if width <= 0 or height <= 0:
        raise ValueError(f"Viewport dimensions must be positive, got ({width}, {height})")

    if clamp:
        x = max(0.0, min(999.0, float(x)))
        y = max(0.0, min(999.0, float(y)))
    else:
        if not (0.0 <= float(x) < 1000.0 and 0.0 <= float(y) < 1000.0):
            raise ValueError(f"Normalized coords out of [0, 1000): ({x}, {y})")

    px_x = math.floor(x * width / 1000.0)
    px_y = math.floor(y * height / 1000.0)
    return px_x, px_y


class TestGoClickScaling1600x1000(unittest.TestCase):
    """6 boundary & regression test vectors for 1600x1000 viewport."""

    def test_six_boundary_vectors(self) -> None:
        cases = [
            # (label, norm_x, norm_y, expected_px_x, expected_px_y)
            ("origin_top_left", 0, 0, 0, 0),
            ("right_edge_max_999", 999, 0, 1598, 0),
            ("bottom_right_corner_999", 999, 999, 1598, 999),
            ("viewport_center_500", 500, 500, 800, 500),
            ("regression_750_500_old_bug_450px_short", 750, 500, 1200, 500),
            ("former_unreachable_cutoff_x625", 625, 999, 1000, 999),
        ]
        for label, nx, ny, exp_x, exp_y in cases:
            with self.subTest(case=label):
                self.assertEqual(
                    map_goclick_coords(nx, ny, width=1600, height=1000),
                    (exp_x, exp_y),
                )

    def test_floor_truncation_not_rounding(self) -> None:
        # 1 * 1600 / 1000 = 1.6 -> floor is 1 (not round -> 2)
        # 3 * 1600 / 1000 = 4.8 -> floor is 4 (not round -> 5)
        self.assertEqual(map_goclick_coords(1, 1, 1600, 1000), (1, 1))
        self.assertEqual(map_goclick_coords(3, 999, 1600, 1000), (4, 999))

    def test_clamp_vs_strict(self) -> None:
        self.assertEqual(map_goclick_coords(1000, 1200, 1600, 1000, clamp=True), (1598, 999))
        self.assertEqual(map_goclick_coords(-5, -1, 1600, 1000, clamp=True), (0, 0))
        with self.assertRaises(ValueError):
            map_goclick_coords(1000, 500, 1600, 1000, clamp=False)


if __name__ == "__main__":
    unittest.main(verbosity=2)
