"""Flatten nested mappings into tuple paths without separator collisions.

>>> flatten_mapping({'db': {'port': 1234}, 'db.port': 5678})
{('db', 'port'): 1234, ('db.port',): 5678}
>>> flatten_mapping({'empty': {}, 'items': [1, 2]})
{('empty',): {}, ('items',): [1, 2]}
>>> flatten_mapping({})
{}
>>> shared = {'value': 1}
>>> flatten_mapping({'a': shared, 'b': shared})
{('a', 'value'): 1, ('b', 'value'): 1}
"""

from collections.abc import Mapping
from typing import Any


def flatten_mapping(mapping: Mapping[str, Any]) -> dict[tuple[str, ...], Any]:
    """Flatten string-keyed mappings; retain lists and empty mappings as leaves.

    Leaf objects are shared with the input. Cycles raise ValueError; shared
    subtrees are allowed. Very deep input is subject to Python's recursion limit.
    """
    if not isinstance(mapping, Mapping):
        raise TypeError("expected a mapping")
    result: dict[tuple[str, ...], Any] = {}
    ancestors: set[int] = set()

    def visit(node: Mapping, path: tuple[str, ...]) -> None:
        identity = id(node)
        if identity in ancestors:
            raise ValueError("mapping contains a cycle")
        if not node and path:
            result[path] = node
            return
        ancestors.add(identity)
        try:
            for key, value in node.items():
                if not isinstance(key, str):
                    raise TypeError("mapping keys must be strings")
                child_path = path + (key,)
                if isinstance(value, Mapping):
                    visit(value, child_path)
                else:
                    result[child_path] = value
        finally:
            ancestors.remove(identity)

    visit(mapping, ())
    return result
