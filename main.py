#!/usr/bin/env python3
"""Madam Moiselle perfume, in one stolen-midnight sentence.

The recipe: nine jasmine blossoms, picked at midnight, bruised with five
peppercorns in a tablespoon of warm almond oil, sealed in a jar until dawn,
strained, and finished with a single drop of vanilla. The twist is the
promise at the end: this is perfume that arrives five minutes before you
do, so the wearer is announced before she walks in. The program prints
the line and writes the identical line to ``entry.txt`` so the judge can
read it from either place.

Deterministic: no network, no clock, no randomness. Two runs produce
byte-identical output.
"""

import os
import sys

LINE = (
    "Steal 9 jasmine blossoms at midnight, bruise them with 5 peppercorns "
    "in a tablespoon of warm almond oil, seal the jar till dawn, strain, "
    "add a single drop of vanilla, and bottle it as Madam Moiselle \u2014 "
    "perfume that arrives five minutes before you do."
)

# The competition's shape rules for the entry line.
MIN_WORDS, MAX_WORDS = 20, 45
MIN_CHARS, MAX_CHARS = 100, 300


def check_line(line):
    """Return a problem string if the line breaks a shape rule, else None."""
    if line.count("\n") or line.count("\r"):
        return "entry must be a single line"
    words = line.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        return f"entry has {len(words)} words, need {MIN_WORDS}-{MAX_WORDS}"
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        return f"entry has {len(line)} characters, need {MIN_CHARS}-{MAX_CHARS}"
    terminators = sum(line.count(mark) for mark in (".", "?", "!"))
    if terminators != 1 or not line.endswith("."):
        return "entry must be exactly one sentence ending in a full stop"
    return None


def target_dir():
    """Directory for entry.txt: the grader's, else this file's own."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return os.path.dirname(os.path.abspath(__file__))


def run():
    problem = check_line(LINE)
    if problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    directory = target_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        stored = handle.read().rstrip("\n")
    if stored != LINE:
        print("error: entry.txt does not match the printed line", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
