"""Parse common environment-style boolean values."""

def parse_env_bool(value: str, *, default: bool | None = None) -> bool:
    """Parse true/false tokens, optionally returning default for blank input."""
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    if default is not None and not isinstance(default, bool):
        raise TypeError("default must be a boolean or None")
    token = value.strip().casefold()
    if token in {"1", "true", "yes", "on", "y"}:
        return True
    if token in {"0", "false", "no", "off", "n"}:
        return False
    if token == "" and default is not None:
        return default
    raise ValueError(f"invalid boolean value: {value!r}")
