"""A backslash that carries a command onto the next line"""

from . import Match, Rule


def check(command):
    # Splitting at "&&" already puts each command on one line.
    if command.continued and "&&" not in command.operators:
        yield Match(command.text, command.text, "Type it all on one line")


RULE = Rule(
    "line-continuation", 'PowerShell doesn\'t continue lines with "\\"', check, whole_command=True
)
