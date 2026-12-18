"""Select the highest-ranked records without sorting the whole input.

>>> top_n_by(['a', 'bbb', 'cc', 'ddd'], 2, key=len)
['bbb', 'ddd']
>>> top_n_by([3, 1], 5, key=lambda x: x)
[3, 1]
>>> source = iter([1, 2])
>>> top_n_by(source, 0, key=lambda x: x), next(source)
([], 1)
>>> top_n_by([], 3, key=str)
[]
"""

from collections.abc import Callable, Iterable
from heapq import nlargest
from typing import Any, TypeVar

T = TypeVar('T')


def top_n_by(values: Iterable[T], count: int, *, key: Callable[[T], Any]) -> list[T]:
    """Return descending ranks with input order preserved for equal ranks.

    Input must be finite and keys mutually orderable (avoid NaN). Uses O(count)
    auxiliary space. A zero count consumes nothing and does not call key.
    """
    if isinstance(count, bool) or not isinstance(count, int):
        raise TypeError('count must be an integer')
    if count < 0:
        raise ValueError('count must be non-negative')
    return nlargest(count, values, key=key)
