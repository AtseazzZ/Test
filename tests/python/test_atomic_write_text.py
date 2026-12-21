"""Regression tests for replacement and cleanup; only temporary files are used."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from examples.python.atomic_write_text import atomic_write_text


class AtomicWriteTests(unittest.TestCase):
    def test_create_and_replace_unicode(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'output.txt'
            atomic_write_text(path, 'first')
            atomic_write_text(path, '中文\nsecond')
            self.assertEqual(path.read_bytes(), '中文\nsecond'.encode('utf-8'))
            self.assertEqual(list(Path(directory).iterdir()), [path])

    def test_encoding_failure_preserves_original(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'output.txt'
            atomic_write_text(path, 'original')
            with self.assertRaises(UnicodeEncodeError):
                atomic_write_text(path, '中文', encoding='ascii')
            self.assertEqual(path.read_bytes(), b'original')
            self.assertEqual(list(Path(directory).iterdir()), [path])

    def test_replace_failure_cleans_temporary_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'output.txt'
            atomic_write_text(path, 'original')
            with patch('examples.python.atomic_write_text.os.replace', side_effect=OSError('simulated')):
                with self.assertRaises(OSError):
                    atomic_write_text(path, 'replacement')
            self.assertEqual(path.read_bytes(), b'original')
            self.assertEqual(list(Path(directory).iterdir()), [path])


if __name__ == '__main__':
    unittest.main()
