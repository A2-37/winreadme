import pytest
from helpers import notes, suggestions

INSTALL_NOTE = "Windows has no sh, so this installer command will not run"


@pytest.mark.parametrize(
    "command, expected",
    [
        ("curl -fsSL https://example.com/file", "curl.exe -fsSL https://example.com/file"),
        ("curl -o out.txt https://example.com/file", "curl.exe -o out.txt https://example.com/file"),
    ],
)
def test_flags(command, expected):
    assert suggestions("curl", command) == [expected]


@pytest.mark.parametrize(
    "command",
    [
        "curl -fsSL https://example.com/install.sh | sh",
        "curl https://example.com/install.sh | bash",
    ],
)
def test_installers_get_a_note(command):
    assert suggestions("curl", command) == [""]
    assert notes("curl", command) == [INSTALL_NOTE]


@pytest.mark.parametrize(
    "command",
    [
        "curl https://example.com",
        "curl.exe -fsSL https://example.com/file",
        "npm run curl",
    ],
)
def test_leaves_alone(command):
    assert suggestions("curl", command) == []
    assert notes("curl", command) == []
