"""Partition values into predicate matches and non-matches."""


from collections.abc import Callable, Iterable
from typing import TypeVar


T = TypeVar("T")


def partition(values: Iterable[T], predicate: Callable[[T], bool]) -> tuple[list[T], list[T]]:
    """Return matching values first and non-matching values second."""
    matches: list[T] = []
    others: list[T] = []
    for value in values:
        (matches if predicate(value) else others).append(value)
    return matches, others


if __name__ == "__main__":
    print(partition(range(6), lambda value: value % 2 == 0))
