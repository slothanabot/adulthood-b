#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry, Account B.

Writes one funny, painfully honest product review of being an adult to
entry.txt. The program is deterministic and uses only the standard
library: the line is fixed, the checks mirror the sealed gate, and the
output is written exactly as checked.
"""

import os
import sys

# The review: a one-star store review of adulthood. 116 characters,
# 19 words — inside the 1-160 character gate and the 25-word limit.
ENTRY = (
    "One star. No manual, parts sold separately, and the 'sleep' "
    "feature has been broken since install. Do not recommend."
)

LIMIT_CHARS = 160
LIMIT_WORDS = 25


def check(text):
    """Raise if the line fails any part of the competition's gate."""
    problems = []
    if not text.strip():
        problems.append("entry is empty")
    if "\n" in text or "\r" in text:
        problems.append("entry must be one line, no line breaks")
    if len(text) > LIMIT_CHARS:
        problems.append(f"entry is {len(text)} chars, over {LIMIT_CHARS}")
    if len(text.split()) > LIMIT_WORDS:
        problems.append(f"entry is {len(text.split())} words, over {LIMIT_WORDS}")
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))


def emit(text):
    """Write the checked line to entry.txt and return its path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def main():
    line = ENTRY.strip()
    check(line)
    target = emit(line)
    print(f"{target}: {len(line)} chars, {len(line.split())} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
