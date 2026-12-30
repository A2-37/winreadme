import pytest
from helpers import suggestions


@pytest.mark.parametrize(
    "command, expected",
    [
        ("npm test 2>/dev/null", "npm test 2>$null"),
        ("npm test > /dev/null", "npm test > $null"),
        ("echo ok >>/dev/null", "echo ok >>$null"),
        ("npm test >/dev/null 2>/dev/null", "npm test >$null 2>$null"),
        ('echo ">/dev/null" >/dev/null', 'echo ">/dev/null" >$null'),
        ("npm test 2>/dev/null | more", "npm test 2>$null"),
    ],
)
def test_flags(command, expected):
    assert suggestions("dev-null", command) == [expected]


@pytest.mark.parametrize(
    "command",
    [
        "echo /dev/null",
        "echo '2>/dev/null'",
        'echo "log > /dev/null here"',
        'npm test > "/dev/null"',
        r"echo \>/dev/null",
        "npm test > /dev/null.log",
        "npm test > /dev/null/file",
        "npm test 2>$null",
        "npm test # >/dev/null",
        "npm test &>/dev/null",
    ],
)
def test_leaves_alone(command):
    assert suggestions("dev-null", command) == []
