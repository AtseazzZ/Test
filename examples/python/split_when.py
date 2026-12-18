"""Split a stream at delimiter records selected by a predicate.

>>> list(split_when([0, 1, 0, 0, 2, 0], lambda x: x == 0))
[[1], [2]]
>>> list(split_when([0, 1, 0, 0], lambda x: x == 0, keep_empty=True))
[[], [1], [], []]
>>> list(split_when([], bool))
[]
>>> list(split_when([], bool, keep_empty=True))
[[]]
"""

from collections.abc import Callable, Iterable, Iterator
from typing import TypeVar

T = TypeVar('T')


def split_when(values: Iterable[T], delimiter: Callable[[T], bool], *,
               keep_empty: bool = False) -> Iterator[list[T]]:
    """Exclude delimiters; buffer only the current group, which may be large.

    With keep_empty, leading/trailing and consecutive delimiters create empty
    groups. The predicate is called once per consumed item.
    """
    group: list[T] = []
    for value in values:
        if delimiter(value):
            if group or keep_empty:
                yield group
            group = []
        else:
            group.append(value)
    if group or keep_empty:
        yield group
