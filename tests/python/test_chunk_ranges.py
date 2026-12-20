"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
from examples.python.chunk_ranges import chunk_ranges

class ChunkRangeTests(unittest.TestCase):
    def test_exhaustive_small_ranges(self):
        for length in range(30):
            for size in range(1, 10):
                bounds = list(chunk_ranges(length, size))
                self.assertEqual([i for a, b in bounds for i in range(a, b)], list(range(length)))
                self.assertTrue(all(0 < b-a <= size for a, b in bounds))

    def test_validation(self):
        for length, size in ((-1, 2), (3, 0), (3, -1)):
            with self.assertRaises(ValueError):
                list(chunk_ranges(length, size))
        for length, size in ((True, 2), (2, False), (1.5, 2)):
            with self.assertRaises(TypeError):
                list(chunk_ranges(length, size))


if __name__ == "__main__":
    unittest.main()
