"""Read fields from a single CSV record, including quoted commas."""

import csv
import io


def split_csv_row(record: str) -> list[str]:
    """Accept one record with optional quoted line breaks."""
    rows = csv.reader(io.StringIO(record, newline=""), strict=True)
    fields = next(rows, None)
    if fields is None or next(rows, None) is not None:
        raise ValueError("Expected exactly one CSV record")
    return fields


if __name__ == "__main__":
    print(split_csv_row('42,"Smith, Alex",active'))
