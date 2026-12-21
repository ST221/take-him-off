"""Writes one text a grandpa would send to entry.txt.

A birthday message to his favorite grandson. He has sent it as a group
text, the brother is on it, and he has not worked out how to remove him.
The punchline sits in the last four words, so the line is cut into short
sentences that read like he types: one thought, then the next.
"""

import os
from pathlib import Path

MAX_CHARS = 200

LINE = (
    "Happy birthday to my favorite grandson. "
    "Your brother's on this one too. "
    "Can't work out how to take him off."
)


def problems(line: str) -> list[str]:
    """Lists what is wrong with the line; empty means it may be entered."""
    found = []
    if not line.strip():
        found.append("the line is empty")
    if len(line) > MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if len(line.splitlines()) != 1:
        found.append("the line must be one line")
    return found


def main() -> None:
    found = problems(LINE)
    if found:
        raise SystemExit("line refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
