from helpers import suggestions


def test_flags():
    assert suggestions("line-continuation", "docker run \\\n  -p 80:80 \\\n  app") == [
        "docker run -p 80:80 app"
    ]


def test_leaves_alone():
    assert suggestions("line-continuation", "docker run -p 80:80 app") == []
    assert suggestions("line-continuation", "dir C:\\\\") == []
