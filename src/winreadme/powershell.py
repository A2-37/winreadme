"""Helpers for writing the PowerShell version of a shell command."""

import re
from typing import List, Optional, Tuple

_ASSIGNMENT = re.compile(r"^([A-Za-z_]\w*)=(.*)$", re.DOTALL)
_VARIABLE = re.compile(r"\$(?:\{(\w+)\}|([A-Za-z_]\w*))")
# PowerShell has these under the same name, so they can stay as they are.
_SHARED_VARIABLES = {"HOME", "PWD"}


def read_assignment(word: str) -> Optional[Tuple[str, str]]:
    """Split "NAME=value", or return None for anything else."""
    match = _ASSIGNMENT.match(word)
    return (match.group(1), match.group(2)) if match else None


def set_variable(name: str, value: str) -> str:
    """Write NAME=value the PowerShell way."""
    return f"$env:{name} = {_quote(name, value)}"


def _quote(name: str, value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value  # single quotes mean the same thing in both shells
    if len(value) >= 2 and value[0] == value[-1] == '"':
        value = value[1:-1]
    if name.endswith("PATH"):
        value = value.replace(":", ";")  # Windows separates folders with ";"

    def convert(match: "re.Match[str]") -> str:
        variable = match.group(1) or match.group(2)
        if variable in _SHARED_VARIABLES:
            return f"${{{variable}}}" if value[match.end() :][:1] == ":" else f"${variable}"
        return f"${{env:{variable}}}"

    converted = _VARIABLE.sub(convert, value)
    # Too shell-specific to translate safely, so show the shape instead.
    if any(mark in value for mark in ('"', "`", "$(", ":-")):
        return '"value"'
    return f'"{converted}"'


def as_list(items: List[str]) -> str:
    """PowerShell separates several items with commas."""
    return ", ".join(items)
