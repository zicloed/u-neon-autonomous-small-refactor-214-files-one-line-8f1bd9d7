#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line -- make.fun entry.

Writes a single-line commit message to ``entry.txt`` in the output
directory (``$MAKEFUN_OUTPUT_DIR``, default ``/output``), where the
grader's sealed scorer reads it. Python standard library only, fully
deterministic: the same line on every run.
"""

import os

LINE = (
    "refactor: renamed one variable, 214 files changed, "
    "zero behaviour changed \u2014 all tests pass, please don't open the diff"
)


def validate(line: str) -> str:
    """Gate self-check: the sealed scorer needs UTF-8 text of 1-140
    characters, not only whitespace, on a single line."""
    text = line.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text:
        raise ValueError("entry must not be only whitespace")
    if len(text) > 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    text.encode("utf-8")
    return text


def main() -> int:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
