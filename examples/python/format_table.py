"""Render small tabular data with aligned columns."""

from collections.abc import Iterable, Sequence


def format_table(headers: Sequence[str], rows: Iterable[Sequence[object]]) -> str:
    """Return a pipe-delimited table; reject rows with the wrong width."""
    if not headers:
        raise ValueError("headers must not be empty")
    width = len(headers)
    matrix = [[str(item) for item in headers]]
    for row in rows:
        if len(row) != width:
            raise ValueError(f"row has {len(row)} cells; expected {width}")
        matrix.append([str(item) for item in row])
    sizes = [max(len(row[i]) for row in matrix) for i in range(width)]
    return "\n".join(" | ".join(cell.ljust(sizes[i]) for i, cell in enumerate(row)) for row in matrix)
