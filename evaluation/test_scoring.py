import unittest
from scoring import normalize, mean_score

class ScoringTests(unittest.TestCase):
    def test_clamp(self):
        self.assertEqual(normalize(-1, 0, 10), 0)
        self.assertEqual(normalize(15, 0, 10), 1)
    def test_interpolation(self):
        self.assertEqual(normalize(5, 0, 10), .5)
        self.assertEqual(normalize(5, 10, 0), .5)
    def test_equal_weight(self):
        self.assertEqual(mean_score([(10, 0, 10), (0, 0, 100)]), .5)
    def test_invalid(self):
        for rows in ([], [(1, 1, 1)], [(float("nan"), 0, 1)]):
            with self.assertRaises(ValueError):
                mean_score(rows)

if __name__ == "__main__":
    unittest.main()
