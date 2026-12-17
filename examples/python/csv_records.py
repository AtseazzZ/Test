r"""Read CSV dictionaries while rejecting duplicate headers and ragged rows.

>>> from io import StringIO
>>> list(csv_records(StringIO('name,role\n"Lee, Ann",dev\n')))
[{'name': 'Lee, Ann', 'role': 'dev'}]
>>> list(csv_records([]))
[]
>>> list(csv_records(['a,a\n']))
Traceback (most recent call last):
...
ValueError: CSV header contains duplicate names
>>> list(csv_records(['a,b\n', '1\n']))
Traceback (most recent call last):
...
ValueError: CSV record ending at line 2 has 1 fields; expected 2
"""

from collections.abc import Iterable, Iterator
import csv


def csv_records(lines: Iterable[str]) -> Iterator[dict[str, str]]:
    """Use the first record as headers; skip subsequent blank records.

    Open real files with newline='' to preserve quoted line endings. Header
    spelling and all field values are preserved, including whitespace.
    Malformed quoting raises csv.Error. No type coercion is performed.
    """
    reader = csv.reader(lines, strict=True)
    headers = next(reader, None)
    if headers is None:
        return
    if not headers or any(not name.strip() for name in headers):
        raise ValueError("CSV header names must be nonempty")
    if len(set(headers)) != len(headers):
        raise ValueError("CSV header contains duplicate names")
    for row in reader:
        if not row:
            continue
        if len(row) != len(headers):
            raise ValueError(
                f"CSV record ending at line {reader.line_num} has {len(row)} fields; "
                f"expected {len(headers)}"
            )
        yield dict(zip(headers, row))
