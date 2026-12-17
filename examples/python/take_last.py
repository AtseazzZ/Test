"""Retain the last N items of a finite stream without storing its history.

>>> take_last(iter(range(10)), 3)
[7, 8, 9]
>>> take_last([1], 4)
[1]
>>> take_last([], 3)
[]
>>> source = iter([1, 2])
>>> take_last(source, 0), next(source)
([], 1)
"""

from collections import deque
from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")


def take_last(values: Iterable[T], count: int) -> list[T]:
    """Consume a finite iterable in O(count) memory; zero consumes nothing."""
    if isinstance(count, bool) or not isinstance(count, int):
        raise TypeError("count must be an integer")
    if count < 0:
        raise ValueError("count must be non-negative")
    if count == 0:
        return []
    return list(deque(values, maxlen=count))
