"""Write one standards-compliant JSON value per line to a text stream.

>>> from io import StringIO
>>> target = StringIO()
>>> write_json_lines([{'name': 'café'}, None, [1, 2]], target)
3
>>> target.getvalue().splitlines()
['{"name":"café"}', 'null', '[1,2]']
>>> write_json_lines([], target)
0
>>> write_json_lines([float('nan')], StringIO())
Traceback (most recent call last):
...
ValueError: Out of range float values are not JSON compliant: nan
"""

from collections.abc import Iterable
import json
from typing import Any, TextIO


def write_json_lines(records: Iterable[Any], stream: TextIO) -> int:
    """Return the number of records written, using one record's memory at a time.

    Open files with encoding='utf-8' and newline='\n'. NaN and infinity are
    rejected. Serialize before writing each record, but previous records remain
    if a later record fails. The caller owns flushing and closing the stream.
    """
    count = 0
    for record in records:
        line = json.dumps(record, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
        stream.write(line + "\n")
        count += 1
    return count
