"""Vibe Check resubmit: one specific line about a lived-in codebase."""

from pathlib import Path

# One image, held end to end: the repo as a group chat with one loud member.
# Sharpened after the first run: a concrete file size up front, and a
# punchline about hidden coupling instead of a plain "unrelated" tag.
OPENING = "My codebase is a group chat where one 2,000-line utils.py answers everything"
PUNCHLINE = "muting it breaks three features that never talked to it"


def build_line() -> str:
    return f"{OPENING}, and {PUNCHLINE}."


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= 199, len(line)
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(line, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
