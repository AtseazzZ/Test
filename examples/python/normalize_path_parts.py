"""Normalize slash separated path segments lexically."""


def normalize_path_parts(path: str) -> str:
    """Resolve '.' and '..' while preserving whether the path is absolute."""
    absolute = path.startswith("/")
    parts: list[str] = []
    for part in path.split("/"):
        if part in {"", "."}:
            continue
        if part == "..":
            if parts and parts[-1] != "..":
                parts.pop()
            elif not absolute:
                parts.append(part)
        else:
            parts.append(part)
    prefix = "/" if absolute else ""
    return prefix + "/".join(parts)


if __name__ == "__main__":
    print(normalize_path_parts("/srv/./logs/../data"))
