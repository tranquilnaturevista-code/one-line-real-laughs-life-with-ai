#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants — entry program.

Writes exactly one hand-written line to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt`` when that variable is set, for local tests):
a funny line about daily life with an AI assistant. Before writing,
the line is checked against the competition gate — 1 to 140 UTF-8
characters, a single line, not blank — and the file is read back and
checked again. The text is fixed and identical on every run.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The entry, written by hand for this bounty. The setup is three
# things everyone actually hands an assistant — a coffee order, the
# deadlines, and the 3 a.m. ideas that felt like genius at the time —
# each one more incriminating than the last. Then the turn: an
# assistant that remembers all of that is no longer just a tool, it
# is evidence. "Witness for the prosecution" lands the joke in the
# final words and raises the stakes without explaining it. It avoids
# the crowded angles — no reminders-and-alarms pile-up, no robot
# uprising, no "As an AI...", no polite please-and-thank-you gag —
# in favour of one quiet, slightly guilty recognition: the assistant
# knows too much, and it remembers everything.
LINE = (
    "My AI assistant knows my coffee order, my deadlines, and every "
    "3 a.m. 'genius' idea — less a tool, more a witness for the "
    "prosecution."
)

MIN_CHARS = 1
MAX_CHARS = 140


def gate_problems(line: str) -> list[str]:
    """Return every gate violation in ``line``; empty means it passes."""
    problems: list[str] = []
    if not line.strip():
        problems.append("line is empty or only whitespace")
    if line != line.strip():
        problems.append("line must not start or end with whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        problems.append(
            "line is %d characters; the gate allows %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        problems.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        problems.append("line must not contain invisible format characters")
    if "assistant" not in line.lower():
        problems.append("line must be about an AI assistant")
    return problems


def main() -> int:
    problems = gate_problems(LINE)
    if problems:
        for problem in problems:
            print("gate: %s" % problem, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != LINE:
        print("gate: entry.txt on disk differs from the line", file=sys.stderr)
        return 1
    problems = gate_problems(saved)
    if problems:
        for problem in problems:
            print("gate on disk: %s" % problem, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
