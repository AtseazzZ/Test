"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
from io import StringIO
from examples.python.write_json_lines import write_json_lines
from examples.python.read_json_lines import read_json_lines

class JsonLinesTests(unittest.TestCase):
    def test_round_trip(self):
        values = [{'text': '中文\nnext'}, None, [1, True]]
        stream = StringIO()
        self.assertEqual(write_json_lines(iter(values), stream), 3)
        self.assertEqual(list(read_json_lines(StringIO(stream.getvalue()))), values)
        self.assertFalse(stream.closed)

    def test_failure_preserves_complete_previous_records(self):
        for bad in (float('nan'), float('inf'), float('-inf'), object()):
            stream = StringIO()
            with self.assertRaises((TypeError, ValueError)):
                write_json_lines([1, bad], stream)
            self.assertEqual(stream.getvalue(), '1\n')


if __name__ == "__main__":
    unittest.main()
