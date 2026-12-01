#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth.

Writes a single plain-text line -- the funniest one-star review of
Planet Earth this entry could manage -- to /output/entry.txt.

The review treats Earth like a hotel a disappointed guest is
reviewing: one specific amenity (room service, and the mosquito it
sent at 3 a.m.), one concrete resident-only detail (bitten twice),
and a turn at the end (the mosquito reviewed the guest back).

Standard library only. No input files, no network, no secrets.
"""

import os
import sys

# The review, built from its three beats so each one reads on its own:
# the complaint, the concrete detail, and the turn.
SETUP = "Room service sent a mosquito at 3 a.m."
DETAIL = "It bit me twice"
TURN = "and left a one-star review of me."
RATING = "One star."

MAX_CHARS = 159  # gate: entry.txt must hold 1 to 159 characters


def build_review() -> str:
    """Join the beats into the single review line."""
    return " ".join([SETUP, DETAIL, TURN, RATING])


def check_review(line: str) -> None:
    """Fail loudly if the line would not pass the gate."""
    if not line.strip():
        raise ValueError("review is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"review is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def verify_written(path: str, expected: str) -> None:
    """Re-read the file and confirm it holds exactly the review line."""
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != expected + "\n":
        raise ValueError(f"{path} does not hold the review line exactly")


def main() -> int:
    line = build_review()
    check_review(line)

    # The grader runs the entry with /output mounted; allow an override
    # for local runs so the same code can be tested without root.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    verify_written(path, line)

    print(f"wrote {len(line)} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
