"""Find both extremes of a nonempty iterable in one pass."""

from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")


def minmax(values: Iterable[T]) -> tuple[T, T]:
    """Return minimum and maximum values that support ordering."""
    iterator = iter(values)
    try:
        minimum = maximum = next(iterator)
    except StopIteration as error:
        raise ValueError("values must not be empty") from error
    for value in iterator:
        if value < minimum:
            minimum = value
        if value > maximum:
            maximum = value
    return minimum, maximum


if __name__ == "__main__":
    print(minmax(iter([8, -2, 12, 3])))
