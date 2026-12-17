"""Encode consecutive equal values, or lazily expand (value, count) pairs.

>>> list(encode_runs("aaabbca"))
[('a', 3), ('b', 2), ('c', 1), ('a', 1)]
>>> ''.join(decode_runs(encode_runs("aaabbca")))
'aaabbca'
>>> list(encode_runs([[1], [1], [2]]))
[([1], 2), ([2], 1)]
>>> list(decode_runs([('x', 0)]))
Traceback (most recent call last):
...
ValueError: run count must be positive
"""

from collections.abc import Iterable, Iterator
from itertools import groupby, repeat
from typing import TypeVar

T = TypeVar("T")


def encode_runs(values: Iterable[T]) -> Iterator[tuple[T, int]]:
    """Count each finite run using equality; hashing is not required."""
    for value, group in groupby(values):
        yield value, sum(1 for _ in group)


def decode_runs(runs: Iterable[tuple[T, int]]) -> Iterator[T]:
    """Expand runs lazily, returning repeated references to each value."""
    for value, count in runs:
        if isinstance(count, bool) or not isinstance(count, int):
            raise TypeError("run count must be an integer")
        if count < 1:
            raise ValueError("run count must be positive")
        yield from repeat(value, count)
