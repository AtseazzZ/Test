r"""Count LF-delimited lines from a binary stream in bounded memory.

>>> from io import BytesIO
>>> [count_binary_lines(BytesIO(data), block_size=1) for data in
...  (b'', b'a', b'a\n', b'\n\n', b'a\nb', b'a\r\nb\r\n')]
[0, 1, 1, 2, 2, 2]
>>> count_binary_lines(BytesIO(b'one\rtwo'))
1
"""

from typing import BinaryIO


def count_binary_lines(stream: BinaryIO, *, block_size: int = 65536) -> int:
    """Consume from the current position; count a final unterminated line.

    Only LF is a delimiter (not lone CR). Suitable for bytes/UTF-8 files, not
    UTF-16. The caller owns the blocking binary stream and its lifetime.
    """
    if isinstance(block_size, bool) or not isinstance(block_size, int):
        raise TypeError('block_size must be an integer')
    if block_size < 1:
        raise ValueError('block_size must be positive')
    lines = 0
    last = b''
    while True:
        block = stream.read(block_size)
        if not isinstance(block, bytes):
            raise TypeError('stream must return bytes')
        if not block:
            break
        lines += block.count(b'\n')
        last = block[-1:]
    return lines + int(bool(last) and last != b'\n')
