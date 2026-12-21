"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
from examples.python.percentile import percentile

class PercentileTests(unittest.TestCase):
    def test_large_opposite_sign_samples(self):
        self.assertEqual(percentile([-1e308, 1e308], 50), 0)
        self.assertEqual(percentile([-1e308, 1e308], 0), -1e308)
        self.assertEqual(percentile([-1e308, 1e308], 100), 1e308)

    def test_rejects_nonfinite_samples(self):
        for value in (float('nan'), float('inf'), float('-inf')):
            with self.assertRaises(ValueError):
                percentile([1, value], 50)

    def test_interpolation_and_endpoints(self):
        data = [40, 10, 30, 20]
        self.assertEqual(percentile(iter(data), 25), 17.5)
        self.assertEqual(percentile(data, 0), 10)
        self.assertEqual(percentile(data, 100), 40)
        self.assertEqual(data, [40, 10, 30, 20])
        self.assertEqual(percentile([7], 50), 7)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            percentile([], 50)
        for p in (-1, 101, float('nan')):
            with self.assertRaises(ValueError):
                percentile([1, 2], p)


if __name__ == "__main__":
    unittest.main()
