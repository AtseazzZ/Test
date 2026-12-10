"""Yield distinct hashable values without changing their order."""

from collections.abc import Hashable, Iterable, Iterator
from typing import TypeVar

T = TypeVar("T", bound=Hashable)


def stable_unique(values: Iterable[T]) -> Iterator[T]:
    seen: set[T] = set()
    for value in values:
        if value not in seen:
            seen.add(value)
            yield value


if __name__ == "__main__":
    print(list(stable_unique(["blue", "red", "blue", "green"])))
