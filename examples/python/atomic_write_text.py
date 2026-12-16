"""Replace a UTF-8 text file atomically using a temporary sibling file."""

import os
import tempfile
from pathlib import Path
from tempfile import TemporaryDirectory


def atomic_write_text(path: str | Path, text: str, *, encoding: str = "utf-8") -> None:
    """Write text then replace the destination only after a complete write.

    The temporary file is created beside the destination so os.replace stays
    on the same filesystem. On failure, the original destination is retained.
    """
    destination = Path(path)
    temporary_name: str | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding=encoding, newline="", dir=destination.parent,
            prefix=f".{destination.name}.", suffix=".tmp", delete=False,
        ) as temporary:
            temporary_name = temporary.name
            temporary.write(text)
            temporary.flush()
            os.fsync(temporary.fileno())
        os.replace(temporary_name, destination)
        temporary_name = None
    finally:
        if temporary_name is not None:
            try:
                os.unlink(temporary_name)
            except FileNotFoundError:
                pass


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        output = Path(directory) / "example.txt"
        atomic_write_text(output, "written atomically\n")
        print(output.read_text(encoding="utf-8"), end="")
