import pytest
from helpers import notes, suggestions


@pytest.mark.parametrize(
    "command", ["chmod +x run.sh", "chmod u+x run.sh", "chmod 755 run.sh", "chmod -R 0755 bin"]
)
def test_flags(command):
    assert notes("chmod-execute", command) == ["Skip this step: Windows files don't need it"]


@pytest.mark.parametrize("command", ["chmod 600 key.pem", "git update-index --chmod=+x run.sh"])
def test_leaves_alone(command):
    assert suggestions("chmod-execute", command) == []
