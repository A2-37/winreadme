"""first && second"""

from . import Match, Rule


def check(command):
    # "||" needs a different answer, so leave commands that mix the two.
    if "&&" in command.operators and "||" not in command.operators:
        # A pipe has to stay on one line, so only split when there are none.
        only_and = set(command.operators) == {"&&"}
        suggestion = "\n".join(command.segments) if only_and else ""
        yield Match(command.text, suggestion, "Run each command on its own line")


RULE = Rule(
    "and-operator", '"&&" doesn\'t work in Windows PowerShell 5.1', check, whole_command=True
)
