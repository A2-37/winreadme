"""source venv/bin/activate"""

from ..shell import split_words
from . import Match, Rule

ENDING = "/bin/activate"


def check(command):
    for segment in command.segments:
        words = split_words(segment)
        if len(words) != 2 or words[0] not in ("source", "."):
            continue
        path = words[1].strip("\"'")
        if path.endswith(ENDING):
            folder = path[: -len(ENDING)].replace("/", "\\")
            yield Match(segment, folder + r"\Scripts\Activate.ps1")


RULE = Rule(
    "activate-venv", "Python virtual environments are activated differently on Windows", check
)
