"""Keep the first record for each computed key without copying the records.

>>> list(unique_by(['Alice', 'ALICE', 'Bob'], str.casefold))
['Alice', 'Bob']
>>> list(unique_by([[1, 'a'], [1, 'b'], [2, 'c']], lambda row: row[0]))
[[1, 'a'], [2, 'c']]
>>> list(unique_by([], str))
[]
"""

from collections.abc import Callable, Hashable, Iterable, Iterator
from typing import TypeVar

T = TypeVar('T')
K = TypeVar('K', bound=Hashable)


def unique_by(values: Iterable[T], key: Callable[[T], K]) -> Iterator[T]:
    """Yield lazily in input order; remember one hashable key per distinct key.

    The key function is called exactly once per consumed record. Keys follow
    set equality rules (for example, 1 and True are equal).
    """
    seen: set[K] = set()
    for value in values:
        identity = key(value)
        if identity not in seen:
            seen.add(identity)
            yield value
