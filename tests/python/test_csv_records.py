"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
import csv
from io import StringIO
from examples.python.csv_records import csv_records

class CsvTests(unittest.TestCase):
    def test_multiline_and_blank_records(self):
        source = StringIO('a,b\r\n"line1\r\nline2",z\r\n\r\n', newline='')
        self.assertEqual(list(csv_records(source)), [{'a': 'line1\r\nline2', 'b': 'z'}])
        self.assertEqual(list(csv_records([])), [])

    def test_invalid_records(self):
        for text in ('a,a\n', 'a, \n', 'a,b\n1\n', 'a,b\n1,2,3\n'):
            with self.assertRaises(ValueError):
                list(csv_records(StringIO(text)))
        with self.assertRaises(csv.Error):
            list(csv_records(StringIO('a,b\n"unfinished')))


if __name__ == "__main__":
    unittest.main()
