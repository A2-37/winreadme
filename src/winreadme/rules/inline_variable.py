"""NAME=value command"""

from ..powershell import read_assignment, set_variable
from ..shell import split_words
from . import Match, Rule


def check(command):
    for segment in command.segments:
        words = split_words(segment)
        lines = []
        while words and read_assignment(words[0]):
            lines.append(set_variable(*read_assignment(words.pop(0))))
        # With nothing after it, NAME=value only sets a shell variable.
        if lines and words:
            yield Match(segment, "\n".join(lines + [" ".join(words)]))


RULE = Rule(
    "inline-variable", "PowerShell can't set a variable in front of a command", check
)
