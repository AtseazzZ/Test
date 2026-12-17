"""Report each repeated hashable value once, in second-occurrence order.

>>> list(find_duplicates(['a', 'b', 'b', 'a', 'b', 'c', 'c']))
['b', 'a', 'c']
>>> list(find_duplicates([]))
[]
>>> list(find_duplicates([None, None, None]))
[None]
"""

from collections.abc import Hashable, Iterable, Iterator
from typing import TypeVar

T = TypeVar("T", bound=Hashable)


def find_duplicates(values: Iterable[T]) -> Iterator[T]:
    """Consume once, using O(number of distinct values) memory.

    Equality follows set semantics, so values such as 1 and True are equal.
    """
    seen: set[T] = set()
    reported: set[T] = set()
    for value in values:
        if value in seen:
            if value not in reported:
                reported.add(value)
                yield value
        else:
            seen.add(value)
