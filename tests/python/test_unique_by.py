"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
from examples.python.unique_by import unique_by

class UniqueTests(unittest.TestCase):
    def test_first_record_and_lazy_key(self):
        calls = []
        values = ['A', 'a', 'B']
        result = unique_by(values, lambda x: calls.append(x) or x.lower())
        self.assertEqual(calls, [])
        self.assertEqual(next(result), 'A')
        self.assertEqual(calls, ['A'])
        self.assertEqual(list(result), ['B'])
        self.assertEqual(calls, values)

    def test_unhashable_records(self):
        first = [1, 'first']
        result = list(unique_by([first, [1, 'second']], lambda x: x[0]))
        self.assertIs(result[0], first)
        with self.assertRaises(TypeError):
            list(unique_by([[1]], lambda x: x))


if __name__ == "__main__":
    unittest.main()
