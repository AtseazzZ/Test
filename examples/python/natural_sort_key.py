"""Sort labels by embedded ASCII numbers instead of digit-by-digit order.

>>> sorted(['item10', 'item2', 'Item1'], key=natural_sort_key)
['Item1', 'item2', 'item10']
>>> sorted(['a002', 'a2', 'a01'], key=natural_sort_key)
['a01', 'a002', 'a2']
>>> sorted(['', '9', '12', 'a'], key=natural_sort_key)
['', '9', '12', 'a']
"""

import re


def natural_sort_key(text: str) -> tuple:
    """Return a case-insensitive key for nonnegative embedded integers.

    Signs and decimal separators are text. Equal numbers with different
    leading zeros keep their original order in Python's stable sort.
    Numeric runs compare by length and digits to support very long labels.
    """
    parts = []
    for index, part in enumerate(re.split(r"([0-9]+)", text.casefold())):
        if index % 2:
            digits = part.lstrip("0") or "0"
            parts.append((1, len(digits), digits))
        else:
            parts.append((0, part))
    return tuple(parts)
