"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
import random
from examples.python.top_n_by import top_n_by

class TopNTests(unittest.TestCase):
    def test_stable_against_sort(self):
        for seed in range(20):
            rng = random.Random(seed)
            rows = [{'id': i, 'rank': rng.randrange(5)} for i in range(30)]
            for n in (0, 1, 5, 30, 40):
                self.assertEqual(top_n_by(iter(rows), n, key=lambda x: x['rank']),
                                 sorted(rows, key=lambda x: x['rank'], reverse=True)[:n])

    def test_zero_does_not_consume(self):
        source = iter([1, 2])
        self.assertEqual(top_n_by(source, 0, key=lambda x: self.fail('key called')), [])
        self.assertEqual(next(source), 1)
        with self.assertRaises(ValueError):
            top_n_by([], -1, key=str)


if __name__ == "__main__":
    unittest.main()
