"""Create half-open index ranges for processing slices in bounded chunks.

>>> list(chunk_ranges(10, 4))
[(0, 4), (4, 8), (8, 10)]
>>> list(chunk_ranges(0, 4))
[]
>>> list(chunk_ranges(2, 10))
[(0, 2)]
>>> list(chunk_ranges(3, 0))
Traceback (most recent call last):
...
ValueError: size must be positive
"""

from collections.abc import Iterator


def chunk_ranges(length: int, size: int) -> Iterator[tuple[int, int]]:
    """Yield (start, stop) slice bounds without allocating the underlying data."""
    for name, value in (('length', length), ('size', size)):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f'{name} must be an integer')
    if length < 0:
        raise ValueError('length must be non-negative')
    if size < 1:
        raise ValueError('size must be positive')
    for start in range(0, length, size):
        yield start, min(start + size, length)
