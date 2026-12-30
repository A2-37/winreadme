import pytest
from helpers import suggestions


@pytest.mark.parametrize(
    "command, expected",
    [
        ("source venv/bin/activate", r"venv\Scripts\Activate.ps1"),
        ("source ./env/bin/activate", r".\env\Scripts\Activate.ps1"),
        (". .venv/bin/activate", r".venv\Scripts\Activate.ps1"),
        ('source "venv/bin/activate"', r"venv\Scripts\Activate.ps1"),
        ("python -m venv venv && source venv/bin/activate", r"venv\Scripts\Activate.ps1"),
    ],
)
def test_flags(command, expected):
    assert suggestions("activate-venv", command) == [expected]


@pytest.mark.parametrize(
    "command", ["source ~/.bashrc", "source venv/bin/activate.fish", "conda activate app"]
)
def test_leaves_alone(command):
    assert suggestions("activate-venv", command) == []
