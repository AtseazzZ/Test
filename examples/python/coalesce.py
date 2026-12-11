"""Return the first present value from a sequence of options."""


from collections.abc import Iterable
from typing import TypeVar


T = TypeVar("T")


def coalesce(values: Iterable[T | None]) -> T | None:
    """Return the first value that is not None, or None when absent."""
    for value in values:
        if value is not None:
            return value
    return None


if __name__ == "__main__":
    print(coalesce([None, "", "fallback"]))
