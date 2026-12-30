import pytest
from helpers import suggestions


@pytest.mark.parametrize(
    "command, expected",
    [
        ("mkdir -p logs data", "mkdir logs, data"),
        ("mkdir logs data/raw tmp", "mkdir logs, data/raw, tmp"),
    ],
)
def test_flags(command, expected):
    assert suggestions("mkdir-several", command) == [expected]


@pytest.mark.parametrize("command", ["mkdir logs", "mkdir -p data/raw", "mkdir -m 700 keys"])
def test_leaves_alone(command):
    assert suggestions("mkdir-several", command) == []
