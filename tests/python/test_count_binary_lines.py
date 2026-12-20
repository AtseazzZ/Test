"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
from io import BytesIO, StringIO
from examples.python.count_binary_lines import count_binary_lines

class LineCountTests(unittest.TestCase):
    def test_block_boundaries(self):
        for data, expected in ((b'', 0), (b'a', 1), (b'a\n', 1), (b'\n\n', 2), (b'a\r\nb', 2), (b'a\rb', 1)):
            for size in range(1, 8):
                self.assertEqual(count_binary_lines(BytesIO(data), block_size=size), expected)

    def test_current_position_and_ownership(self):
        stream = BytesIO(b'ignored\nremaining')
        stream.seek(8)
        self.assertEqual(count_binary_lines(stream), 1)
        self.assertFalse(stream.closed)

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            count_binary_lines(StringIO('text'))
        with self.assertRaises(ValueError):
            count_binary_lines(BytesIO(), block_size=0)


if __name__ == "__main__":
    unittest.main()
