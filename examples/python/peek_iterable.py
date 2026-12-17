"""Inspect the first item without losing it from a one-shot iterator.

>>> first, replay = peek_iterable(iter([None, 2]))
>>> first is None, list(replay)
(True, [None, 2])
>>> first, replay = peek_iterable("abc")
>>> first, ''.join(replay)
('a', 'abc')
>>> peek_iterable([])
Traceback (most recent call last):
...
ValueError: cannot peek at an empty iterable
"""

from collections.abc import Iterable, Iterator
from itertools import chain
from typing import TypeVar

T = TypeVar("T")


def peek_iterable(values: Iterable[T]) -> tuple[T, Iterator[T]]:
    """Return the first item and an iterator replaying it before the rest.

    Continue with the returned iterator, not the original source.
    """
    source = iter(values)
    try:
        first = next(source)
    except StopIteration:
        raise ValueError("cannot peek at an empty iterable") from None
    return first, chain((first,), source)
