#!/usr/bin/env python3
"""One line that gets you out of a late reply with a laugh.

Prints a single excuse of at most 160 characters (no links, no handles,
no personal details) and writes it to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output). Deterministic, standard library only.
"""

import os
from pathlib import Path

LINE = (
    "Sorry for the late reply — I typed it in my head on Tuesday, felt "
    "very proud, and only today realized my thumbs never got the memo."
)
MAX_CHARS = 160


def emit(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, limit is {MAX_CHARS}")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    emit(LINE)
