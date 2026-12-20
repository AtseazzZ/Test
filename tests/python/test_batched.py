"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
from itertools import count
from examples.python.batched import batched

class BatchTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(list(batched(range(5), 2)), [(0, 1), (2, 3), (4,)])
        self.assertEqual(list(batched([], 2)), [])

    def test_lazy(self):
        source = count()
        batches = batched(source, 3)
        self.assertEqual(next(batches), (0, 1, 2))
        self.assertEqual(next(source), 3)

    def test_invalid_size(self):
        for size in (0, -1):
            with self.assertRaises(ValueError):
                list(batched([], size))
        for size in (True, 1.5, '2'):
            with self.assertRaises(TypeError):
                list(batched([], size))


if __name__ == "__main__":
    unittest.main()
