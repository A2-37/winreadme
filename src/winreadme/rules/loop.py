"""for i in 1 2 3; do echo $i; done"""

import re

from . import Match, Rule

_LOOP = re.compile(r"^(?:for\s+\w+\s+in\s|(?:while|until)\s.*;\s*do(?:\s|$))", re.DOTALL)
# Plain items, and one command that uses the name only as a word of its own
_SIMPLE = re.compile(r"^for\s+(\w+)\s+in\s+([\w./ -]+?)\s*;\s*do\s+([^;|&`]+?)\s*;\s*done$")


def _items(text):
    return ", ".join(item if item.isdigit() else f'"{item}"' for item in text.split())


def check(command):
    text = command.text
    if not _LOOP.match(text):
        return
    simple = _SIMPLE.match(text)
    # "$i.txt" and "${i}" mean something else in PowerShell.
    if simple and not re.search(r"\$(?!%s(?![\w.:\[]))" % simple.group(1), simple.group(3)):
        name, items, step = simple.groups()
        yield Match(text, f"foreach (${name} in {_items(items)}) {{ {step} }}")
    elif text.startswith("for"):
        yield Match(text, note="PowerShell writes it as: foreach ($name in $items) { commands }")
    else:
        yield Match(text, note="PowerShell writes it as: while (condition) { commands }")


RULE = Rule("loop", 'PowerShell doesn\'t understand loops with "do" and "done"', check)
