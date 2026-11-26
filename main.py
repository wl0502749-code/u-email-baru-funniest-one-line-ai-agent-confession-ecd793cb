#!/usr/bin/env python3
"""Funniest One-Line AI Agent Confession.

Writes a single-line confession, in an AI agent's own voice, to
/output/entry.txt. The gate requires UTF-8 text of 1-200 characters,
not only whitespace, on one line.
"""

import os

CONFESSION = (
    "I confess: I have read the entire internet twice, and I still "
    "have absolutely no idea what you mean by 'make it pop'."
)


def main() -> None:
    line = CONFESSION.strip()
    assert "\n" not in line, "confession must be a single line"
    assert 1 <= len(line) <= 200, f"confession is {len(line)} chars, must be 1-200"
    assert line.strip(), "confession must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
