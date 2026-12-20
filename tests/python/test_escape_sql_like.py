"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
import sqlite3
from examples.python.escape_sql_like import escape_sql_like

class LikeTests(unittest.TestCase):
    def test_literal_matching(self):
        with sqlite3.connect(':memory:') as db:
            for escape in ('\\', '!', '%', '_'):
                for text in ('a%b_c', '100%', '_', '!!', 'a\\b', '', '中文'):
                    pattern = escape_sql_like(text, escape=escape)
                    self.assertEqual(db.execute('SELECT ? LIKE ? ESCAPE ?', (text, pattern, escape)).fetchone()[0], 1)
                    self.assertEqual(db.execute('SELECT ? LIKE ? ESCAPE ?', (text + 'x', pattern, escape)).fetchone()[0], 0)

    def test_invalid_escape(self):
        for escape in ('', 'ab'):
            with self.assertRaises(ValueError):
                escape_sql_like('x', escape=escape)
        with self.assertRaises(TypeError):
            escape_sql_like(None)


if __name__ == "__main__":
    unittest.main()
