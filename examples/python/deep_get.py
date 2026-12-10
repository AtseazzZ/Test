"""Resolve a sequence of keys through nested mappings."""

from collections.abc import Hashable, Iterable, Mapping
from typing import Any


def deep_get(mapping: Mapping, path: Iterable[Hashable], default: Any = None) -> Any:
    """Return default when a path component is absent or cannot be traversed."""
    value: Any = mapping
    for key in path:
        if not isinstance(value, Mapping) or key not in value:
            return default
        value = value[key]
    return value


if __name__ == "__main__":
    print(deep_get({"display": {"theme": "dark"}}, ["display", "theme"]))
