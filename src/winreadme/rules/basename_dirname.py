"""basename path and dirname path"""

from ..shell import split_words
from . import Match, Rule


def check(command):
    for segment in command.segments:
        words = split_words(segment)
        if not words or words[0] not in ("basename", "dirname"):
            continue
        name, args = words[0], words[1:]
        # Options such as "basename -a a.md b.md" have no direct match here.
        if not args or any(arg.startswith("-") for arg in args):
            continue
        if name == "basename" and len(args) == 2:
            # The second value is a suffix to strip, which Split-Path cannot do.
            yield Match(
                segment,
                note=f'Split-Path -Leaf {args[0]} keeps the "{args[1]}" ending; '
                "remove it as a separate step",
            )
        elif len(args) == 1:
            suggestion = (
                f"Split-Path -Leaf {args[0]}" if name == "basename" else f"Split-Path {args[0]}"
            )
            yield Match(segment, suggestion)


RULE = Rule(
    "basename-dirname", 'PowerShell has no "basename" or "dirname" command', check
)
