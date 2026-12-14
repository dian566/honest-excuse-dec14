#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "The Honest Excuse".

One line: the excuse given to a boss for missing a deadline, honest
in a way that is slightly too honest to be safe, funny rather than
a complaint. The joke walks the whole recognisable working week —
context Monday, meetings Tuesday, feedback Wednesday, tired
Thursday — and lands on Friday's discovery that a deadline is not
a vibe. Written to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
"""

from pathlib import Path

ENTRY = (
    "I spent Monday 'getting context,' Tuesday in meetings about it, "
    "Wednesday waiting for feedback, Thursday too tired to start, "
    "and Friday learning deadlines aren't vibes."
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 280  # the bounty gate: UTF-8 text of 1 to 280 characters


WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday")


def check(text: str) -> str:
    """Refuse anything the bounty gate or the brief would reject.

    The gate wants UTF-8 text of 1 to 280 characters, not only
    white space; the brief wants one line that walks a recognisable
    working week, so also refuse line breaks, padding, a missing
    final full stop, any weekday out of order, and a punchline
    that lost its deadline.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, not several")
    if not text.endswith("."):
        raise ValueError("entry must read as one finished sentence")
    positions = [text.find(day) for day in WEEKDAYS]
    if any(pos < 0 for pos in positions) or positions != sorted(positions):
        raise ValueError("the working week must run Monday to Friday, in order")
    if "deadlines aren't vibes" not in text:
        raise ValueError("the punchline must keep its deadline")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> int:
    line = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line, encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
