r"""Normalize CRLF, CR and LF without changing other whitespace.

>>> normalize_newlines('a\r\nb\rc\n') == 'a\nb\nc\n'
True
>>> normalize_newlines('a\nb', newline='\r\n') == 'a\r\nb'
True
>>> normalize_newlines('no trailing newline')
'no trailing newline'
>>> normalize_newlines('')
''
"""


def normalize_newlines(text: str, *, newline: str = "\n") -> str:
    """Keep trailing-newline presence; leave Unicode line separators unchanged.

    Use newline='' when opening files if original newline sequences matter.
    """
    if newline not in ("\n", "\r\n", "\r"):
        raise ValueError("newline must be LF, CRLF or CR")
    return text.replace("\r\n", "\n").replace("\r", "\n").replace("\n", newline)
