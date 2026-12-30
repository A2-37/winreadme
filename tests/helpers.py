"""Shared by the rule tests."""

from winreadme.checker import check_text


def findings(command, language="bash"):
    return check_text(f"```{language}\n{command}\n```\n")


def suggestions(rule_id, command):
    """What one rule suggests for a command in a bash block."""
    return [f.suggestion for f in findings(command) if f.rule_id == rule_id]


def notes(rule_id, command):
    """The advice one rule gives for a command in a bash block."""
    return [f.note for f in findings(command) if f.rule_id == rule_id]
