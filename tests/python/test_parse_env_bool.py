"""Regression tests; run: python -m unittest discover -s tests/python."""

import unittest
from examples.python.parse_env_bool import parse_env_bool

class EnvBoolTests(unittest.TestCase):
    def test_tokens(self):
        for token in ('1', 'TRUE', ' Yes ', 'on', 'y'):
            self.assertIs(parse_env_bool(token), True)
        for token in ('0', 'FALSE', ' no ', 'off', 'n'):
            self.assertIs(parse_env_bool(token), False)

    def test_defaults(self):
        for default in (True, False):
            self.assertIs(parse_env_bool('  ', default=default), default)
        for default in (0, 1, 'false'):
            with self.assertRaises(TypeError):
                parse_env_bool('', default=default)

    def test_rejects_unknown(self):
        for token in ('', 'maybe', '2'):
            with self.assertRaises(ValueError):
                parse_env_bool(token)
        with self.assertRaises(TypeError):
            parse_env_bool(None)


if __name__ == "__main__":
    unittest.main()
