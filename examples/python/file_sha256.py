"""Compute a file checksum using bounded memory."""

import hashlib
from pathlib import Path


def file_sha256(path: str | Path, block_size: int = 65536) -> str:
    """Read a file in binary blocks and return its SHA-256 hex digest."""
    if not isinstance(block_size, int) or isinstance(block_size, bool) or block_size < 1:
        raise ValueError("block_size must be a positive integer")
    digest = hashlib.sha256()
    with open(path, "rb") as source:
        for block in iter(lambda: source.read(block_size), b""):
            digest.update(block)
    return digest.hexdigest()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    print(file_sha256(args.path))
