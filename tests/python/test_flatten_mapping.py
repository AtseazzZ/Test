"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
from examples.python.flatten_mapping import flatten_mapping

class FlattenTests(unittest.TestCase):
    def test_shared_subtrees_and_paths(self):
        shared = {'x': 1}
        self.assertEqual(flatten_mapping({'a': shared, 'b': shared}), {('a', 'x'): 1, ('b', 'x'): 1})
        self.assertEqual(flatten_mapping({'a.b': 1, 'a': {'b': 2}}), {('a.b',): 1, ('a', 'b'): 2})

    def test_leaves_and_cycles(self):
        leaf = []
        self.assertIs(flatten_mapping({'x': leaf})[('x',)], leaf)
        self.assertEqual(flatten_mapping({'empty': {}}), {('empty',): {}})
        cycle = {}
        cycle['self'] = cycle
        with self.assertRaises(ValueError):
            flatten_mapping(cycle)
        with self.assertRaises(TypeError):
            flatten_mapping({1: 'bad'})


if __name__ == "__main__":
    unittest.main()
