"""Describe additions, removals and changed values between flat mappings.

>>> diff = mapping_diff({'a': 1, 'b': 2}, {'b': 3, 'c': None})
>>> diff.added, diff.removed, diff.changed
({'c': None}, {'a': 1}, {'b': (2, 3)})
>>> mapping_diff({'x': None}, {}).removed
{'x': None}
>>> mapping_diff({'a': [1]}, {'a': [1]}).changed
{}
"""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


@dataclass
class MappingDiff:
    """Shallow differences; changed entries contain (old value, new value)."""

    added: dict[Any, Any]
    removed: dict[Any, Any]
    changed: dict[Any, tuple[Any, Any]]


def mapping_diff(before: Mapping, after: Mapping) -> MappingDiff:
    """Compare membership explicitly so a missing key differs from None."""
    return MappingDiff(
        added={k: v for k, v in after.items() if k not in before},
        removed={k: v for k, v in before.items() if k not in after},
        changed={k: (before[k], v) for k, v in after.items()
                 if k in before and before[k] != v},
    )
