"""Redirect output to $null instead of /dev/null."""

import re

from ..shell import _scan
from . import Match, Rule

_REDIRECT = re.compile(r"(?<![&>])>>?\s*/dev/null(?=\s|$|[<>])")


def check(command):
    for segment in command.segments:
        if "/dev/null" not in segment:
            continue
        plain = {i for i, outside in _scan(segment) if outside}

        def replace(match):
            if match.start() not in plain:
                return match.group()
            return match.group().replace("/dev/null", "$null")

        suggestion = _REDIRECT.sub(replace, segment)
        if suggestion != segment:
            yield Match(segment, suggestion)


RULE = Rule("dev-null", "Windows PowerShell treats /dev/null as a file path", check)
