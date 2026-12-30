import pytest
from helpers import notes, suggestions


def test_flags():
    command = "sudo npm install -g app"
    assert suggestions("sudo", command) == ["npm install -g app"]
    assert notes("sudo", command) == ['Open PowerShell with "Run as administrator" first']


def test_flags_with_options():
    assert suggestions("sudo", "sudo -u web npm start") == [""]


@pytest.mark.parametrize("command", ["npm install", "echo sudo", "sudo apt install git"])
def test_leaves_alone(command):
    assert suggestions("sudo", command) == []
