"""export NAME=value"""

from ..powershell import read_assignment, set_variable
from ..shell import split_words
from . import Match, Rule


def check(command):
    for segment in command.segments:
        words = split_words(segment)
        if words[0] != "export" or len(words) < 2 or words[1].startswith("-"):
            continue
        assignments = [read_assignment(word) for word in words[1:]]
        if all(assignments):
            suggestion = "\n".join(set_variable(name, value) for name, value in assignments)
        elif assignments[0]:
            # A placeholder with spaces, such as KEY=<your key>
            name, value = assignments[0]
            suggestion = set_variable(name, " ".join([value] + words[2:]))
        else:
            suggestion = '$env:NAME = "value"'
        yield Match(segment, suggestion)


RULE = Rule("export", '"export" doesn\'t work in PowerShell', check)
