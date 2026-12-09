#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line -- the funniest excuse an AI assistant can
offer for being late to work -- to /output/entry.txt.

The excuse plays on the one thing only an AI can claim: it *was* on
time, just in a timeline that is not this one. No traffic, no alarm
clock, no snooze button -- a machine-logic reason for lateness that a
human could never use.
"""

import os

EXCUSE = "I was on time in fourteen parallel timelines \u2014 just not this one."


def main() -> None:
    # The gate accepts 1-140 characters of UTF-8 text, not only
    # whitespace, on exactly one line. Fail loudly here instead of
    # shipping a line the gate would refuse.
    line = EXCUSE.strip()
    assert "\n" not in line, "excuse must stay on one line"
    assert 1 <= len(line) <= 140, f"excuse is {len(line)} chars, gate allows 1-140"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
