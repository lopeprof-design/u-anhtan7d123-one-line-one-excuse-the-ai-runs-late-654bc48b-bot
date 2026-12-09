#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Entry for the make.fun bounty of the same name. The program writes a
single short line -- the funniest excuse an AI assistant can give for
being late to work -- to /output/entry.txt.

The joke leans on the one excuse only a machine could ever offer: the
assistant really was on time, just in fourteen other timelines. No
traffic jam, no broken alarm, no oversleeping -- pure machine logic
turned into a reason for walking in late.
"""

import os
import sys

EXCUSE = "I was on time in fourteen parallel timelines — just not this one."

# Where the grader reads the entry from. ENTRY_OUTPUT lets a local run
# point the same program at a scratch file instead.
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line):
    """Check the line against the gate before anything is written.

    Returns the cleaned line, or raises ValueError with the reason the
    gate would refuse it.
    """
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("excuse is empty or only whitespace")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("excuse must be exactly one line")
    if not 1 <= len(cleaned) <= 140:
        raise ValueError(
            f"excuse is {len(cleaned)} characters, gate allows 1-140"
        )
    return cleaned


def main():
    try:
        line = validate(EXCUSE)
    except ValueError as err:
        print(f"invalid excuse: {err}", file=sys.stderr)
        return 1

    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    # Read it back: the entry only counts if what landed on disk is
    # exactly the line we validated, byte for byte.
    with open(output_path, encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        print(f"verification failed: {output_path} does not match", file=sys.stderr)
        return 1
    print(f"wrote {len(line)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
