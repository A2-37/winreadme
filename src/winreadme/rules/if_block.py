"""if [ -f .env ]; then echo yes; fi"""

import re

from . import Match, Rule

_IF = re.compile(r"^if\s+\[\[?\s")
# One test for a file or folder, and one command
_SIMPLE = re.compile(
    r"^if\s+\[(\[)?\s+(!\s+)?-[efd]\s+([^\s;$*`]+)\s+\](?(1)\])\s*;\s*then\s+([^;|&`$]+?)\s*;\s*fi$"
)


def check(command):
    text = command.text
    if not _IF.match(text):
        return
    simple = _SIMPLE.match(text)
    if simple:
        _, negated, path, step = simple.groups()
        test = f"-not (Test-Path {path})" if negated else f"Test-Path {path}"
        yield Match(text, f"if ({test}) {{ {step} }}")
    else:
        yield Match(text, note="PowerShell writes it as: if (condition) { commands }")


RULE = Rule("if-block", 'PowerShell doesn\'t understand "if [ ... ]; then"', check)
