"""sudo command"""

from ..shell import split_words
from . import Match, Rule


def check(command):
    for segment in command.segments:
        words = split_words(segment)
        if words[0] != "sudo" or len(words) < 2:
            continue
        # With options such as "-u web", the rest is not simply a command.
        suggestion = "" if words[1].startswith("-") else " ".join(words[1:])
        yield Match(segment, suggestion, 'Open PowerShell with "Run as administrator" first')


RULE = Rule("sudo", '"sudo" is missing or turned off on most Windows PCs', check)
