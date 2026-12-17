"""Reverse a mapping without dropping keys that share the same value.

>>> invert_multimap({'alice': 'ops', 'bob': 'dev', 'carol': 'ops'})
{'ops': ['alice', 'carol'], 'dev': ['bob']}
>>> invert_multimap({})
{}
>>> invert_multimap({1: None, 2: None})
{None: [1, 2]}
"""

from collections.abc import Hashable, Mapping
from typing import TypeVar

K = TypeVar("K", bound=Hashable)
V = TypeVar("V", bound=Hashable)


def invert_multimap(mapping: Mapping[K, V]) -> dict[V, list[K]]:
    """Group original keys by hashable value, preserving encounter order."""
    inverted: dict[V, list[K]] = {}
    for key, value in mapping.items():
        inverted.setdefault(value, []).append(key)
    return inverted
