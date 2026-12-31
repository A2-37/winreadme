"""curl -fsSL url"""

from ..powershell import escape_json
from ..shell import split_words
from . import Match, Rule

INSTALL_NOTE = "Windows has no sh, so this installer command will not run"
SHELLS = {"sh", "bash"}


def _piped_to_shell(command, index):
    if index >= len(command.operators) or command.operators[index] != "|":
        return False
    if index + 1 >= len(command.segments):
        return False
    words = split_words(command.segments[index + 1])
    return bool(words) and words[0] in SHELLS


def check(command):
    for index, segment in enumerate(command.segments):
        words = split_words(segment)
        if not words or words[0] != "curl":
            continue
        installer = _piped_to_shell(command, index)
        has_options = any(word.startswith("-") for word in words[1:])
        if installer:
            yield Match(segment, note=INSTALL_NOTE)
        elif has_options:
            yield Match(segment, "curl.exe" + escape_json(segment[len("curl") :]))


RULE = Rule("curl", 'In Windows PowerShell, "curl" is not the real curl command', check)
