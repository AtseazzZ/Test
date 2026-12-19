"""Escape user text for a SQL LIKE pattern while keeping parameters separate."""


def escape_sql_like(value: str, *, escape: str = "\\") -> str:
    """Escape %, _, and the escape character for a LIKE parameter."""
    if not isinstance(value, str) or not isinstance(escape, str):
        raise TypeError("value and escape must be strings")
    if len(escape) != 1:
        raise ValueError("escape must be one character")
    return value.replace(escape, escape + escape).replace("%", escape + "%").replace("_", escape + "_")
