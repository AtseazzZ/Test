"""Lazily divide a stream into bounded tuples; retain the final short batch.

>>> list(batched(range(5), 2))
[(0, 1), (2, 3), (4,)]
>>> list(batched([], 3))
[]
>>> list(batched([1], 0))
Traceback (most recent call last):
...
ValueError: size must be positive
"""

from collections.abc import Iterable, Iterator
from itertools import islice
from typing import TypeVar

T = TypeVar("T")


def batched(values: Iterable[T], size: int) -> Iterator[tuple[T, ...]]:
    """Consume at most size items per batch, using O(size) memory."""
    if isinstance(size, bool) or not isinstance(size, int):
        raise TypeError("size must be an integer")
    if size < 1:
        raise ValueError("size must be positive")
    source = iter(values)
    while batch := tuple(islice(source, size)):
        yield batch
