"""Index records by a unique key for direct lookup."""

from collections.abc import Callable, Hashable, Iterable
from typing import TypeVar

T = TypeVar("T")
K = TypeVar("K", bound=Hashable)


def index_by_key(values: Iterable[T], key: Callable[[T], K]) -> dict[K, T]:
    """Raise ValueError if multiple records produce the same key."""
    indexed: dict[K, T] = {}
    for value in values:
        identifier = key(value)
        if identifier in indexed:
            raise ValueError(f"Duplicate key: {identifier!r}")
        indexed[identifier] = value
    return indexed


if __name__ == "__main__":
    records = [(101, "blue"), (102, "green")]
    print(index_by_key(records, lambda record: record[0])[102])
