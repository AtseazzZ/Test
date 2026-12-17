"""Sample positions uniformly from a finite stream using O(size) memory.

>>> import random
>>> reservoir_sample(range(3), 5, rng=random.Random(7))
[0, 1, 2]
>>> a = reservoir_sample(range(100), 5, rng=random.Random(7))
>>> a == reservoir_sample(iter(range(100)), 5, rng=random.Random(7))
True
>>> len(a), len(set(a)), all(0 <= x < 100 for x in a)
(5, 5, True)
>>> reservoir_sample([], 2)
[]
"""

from collections.abc import Iterable
import random
from typing import TypeVar

T = TypeVar("T")


def reservoir_sample(values: Iterable[T], size: int, *, rng: random.Random | None = None) -> list[T]:
    """Sample without replacement by position; output order is unspecified.

    The source must be finite. Duplicate input values can appear more than
    once. A zero size consumes nothing. This is not a cryptographic sampler.
    """
    if isinstance(size, bool) or not isinstance(size, int):
        raise TypeError("size must be an integer")
    if size < 0:
        raise ValueError("size must be non-negative")
    if size == 0:
        return []
    generator = rng if rng is not None else random.Random()
    sample: list[T] = []
    for index, value in enumerate(values):
        if index < size:
            sample.append(value)
        else:
            replacement = generator.randrange(index + 1)
            if replacement < size:
                sample[replacement] = value
    return sample
