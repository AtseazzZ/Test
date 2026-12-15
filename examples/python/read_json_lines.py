"""Read JSON Lines incrementally with physical line numbers in errors."""

import json
from collections.abc import Iterable, Iterator
from typing import Any


def read_json_lines(lines: Iterable[str]) -> Iterator[Any]:
    """Decode one JSON value per nonblank line, skipping blank lines."""
    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            yield json.loads(line)
        except json.JSONDecodeError as error:
            raise ValueError(f"Invalid JSON on line {line_number}: {error.msg}") from error


if __name__ == "__main__":
    print(list(read_json_lines(['{"status": "ready"}\n', '\n', '42\n'])))
