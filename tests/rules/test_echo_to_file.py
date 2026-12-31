import pytest
from helpers import notes, suggestions


@pytest.mark.parametrize(
    "command, expected",
    [
        ('echo "PORT=3000" > .env', 'Set-Content .env "PORT=3000"'),
        ('echo "PORT=3000" >> .env', 'Add-Content .env "PORT=3000"'),
        ("echo 'PORT=3000'>.env", "Set-Content .env 'PORT=3000'"),
        ("echo hello world > notes.txt", 'Set-Content notes.txt "hello world"'),
    ],
)
def test_flags(command, expected):
    assert suggestions("echo-to-file", command) == [expected]


@pytest.mark.parametrize("command", [r'echo "a \"b\"" > a.txt', "echo -n hello > a.txt"])
def test_gives_advice_when_the_text_needs_care(command):
    assert suggestions("echo-to-file", command) == [""]
    assert notes("echo-to-file", command) == ["Write the file with Set-Content a.txt instead"]


@pytest.mark.parametrize(
    "command",
    [
        "echo hello",
        "echo hello > /dev/null",
        "echo hello 2>/dev/null",
        "echo hello >&2",
        'echo "a > b"',
        "echo 'export A=1' >> ~/.bashrc",
        "npm test > log.txt",
    ],
)
def test_leaves_alone(command):
    assert suggestions("echo-to-file", command) == []
