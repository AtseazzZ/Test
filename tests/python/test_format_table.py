"""Regression tests for small plain-text tables."""

import unittest

from examples.python.format_table import format_table


class TableTests(unittest.TestCase):
    def test_alignment_and_conversion(self):
        self.assertEqual(format_table(['name', 'n'], [['a', 1], ['long', 20]]),
                         'name | n \na    | 1 \nlong | 20')
        self.assertEqual(format_table(['value'], [[None], [True]]), 'value\nNone \nTrue ')

    def test_header_only_and_generator(self):
        self.assertEqual(format_table(['a', 'bb'], []), 'a | bb')
        self.assertEqual(format_table(['x'], ([i] for i in range(3))), 'x\n0\n1\n2')

    def test_inputs_unchanged(self):
        headers = ['a', 'b']
        rows = [[1, 2]]
        format_table(headers, rows)
        self.assertEqual(headers, ['a', 'b'])
        self.assertEqual(rows, [[1, 2]])

    def test_wrong_width_and_empty_headers(self):
        with self.assertRaises(ValueError):
            format_table([], [])
        for row in ([], [1, 2]):
            with self.assertRaises(ValueError):
                format_table(['x'], [row])


if __name__ == '__main__':
    unittest.main()
