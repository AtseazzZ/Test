"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
from examples.python.split_when import split_when

class SplitTests(unittest.TestCase):
    def test_empty_groups(self):
        values = [0, 1, 0, 0, 2, 0]
        self.assertEqual(list(split_when(values, lambda x: x == 0)), [[1], [2]])
        self.assertEqual(list(split_when(values, lambda x: x == 0, keep_empty=True)), [[], [1], [], [2], []])
        self.assertEqual(list(split_when([], bool)), [])
        self.assertEqual(list(split_when([], bool, keep_empty=True)), [[]])

    def test_streaming(self):
        calls = []
        groups = split_when([1, 0, 2], lambda x: calls.append(x) or x == 0)
        self.assertEqual(next(groups), [1])
        self.assertEqual(calls, [1, 0])
        self.assertEqual(list(groups), [[2]])


if __name__ == "__main__":
    unittest.main()
