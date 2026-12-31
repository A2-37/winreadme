"""Finding code blocks in Markdown."""

import pytest
from winreadme.markdown import parse_blocks


@pytest.mark.parametrize(
    "info, language",
    [
        ("bash", "bash"),
        ("Bash", "bash"),
        ('bash title="x"', "bash"),
        ("{.bash}", "bash"),
        ("shell-session", "shell-session"),
        ("", ""),
    ],
)
def test_reads_the_language(info, language):
    assert parse_blocks(f"```{info}\nls\n```")[0].language == language


def test_tilde_and_longer_fences():
    (block,) = parse_blocks("~~~~bash\n~~~\nls\n~~~~")
    assert block.lines == [(2, "~~~"), (3, "ls")]


def test_block_inside_a_list():
    (block,) = parse_blocks("1. Install:\n\n   ```bash\n   ls\n   ```\n")
    assert block.lines == [(4, "   ls")]
    assert block.lead_in == "1. Install:"


def test_one_line_code_is_not_a_block():
    assert parse_blocks("```ls```\ntext\n") == []


def test_headings_nest():
    (block,) = parse_blocks("# App\n## Install\n### Old\n### New\n```bash\nls\n```")
    assert [title for _, title in block.headings] == ["App", "Install", "New"]


def test_a_comment_in_a_block_is_not_a_heading():
    first, second = parse_blocks("```bash\n# Linux\n```\n```bash\nls\n```")
    assert second.headings == ()


def test_text_around_a_block():
    (block,) = parse_blocks("Run this:\n\n```bash\nls\n```\n\nThen that.\nMore.\n")
    assert (block.lead_in, block.follow_up) == ("Run this:", "Then that.")

def test_setext_headings_name_the_section():
    (block,) = parse_blocks("Install\n=======\n\n```bash\nls\n```\n")
    assert [title for _, title in block.headings] == ["Install"]
    (block,) = parse_blocks("Usage\n-----\n\n```bash\nls\n```\n")
    assert [title for _, title in block.headings] == ["Usage"]


def test_yaml_frontmatter_is_skipped():
    (block,) = parse_blocks("---\ntitle: Example\n---\n\n```bash\nls\n```\n")
    assert block.headings == ()


def test_thematic_break_is_not_a_heading():
    (block,) = parse_blocks("Some prose.\n\n---\n\n```bash\nls\n```\n")
    assert block.headings == ()

def test_block_inside_a_quote():
    (block,) = parse_blocks("> **Note**\n> ```bash\n> touch a.txt\n> ```\n")
    assert block.language == "bash"
    assert block.lines == [(3, "touch a.txt")]
    assert block.lead_in == "**Note**"


def test_quoted_block_ends_when_the_quote_ends():
    (block,) = parse_blocks("> ```bash\n> touch a.txt\n\necho after\n")
    assert block.lines == [(2, "touch a.txt")]


def test_redirection_inside_an_ordinary_block_is_kept():
    (block,) = parse_blocks("```bash\necho hi > a.txt\n> not a quote\n```\n")
    assert block.lines == [(2, "echo hi > a.txt"), (3, "> not a quote")]
