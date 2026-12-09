#!/usr/bin/env python3
"""Solana lowest-price call for the next 24 hours.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a single predicted lowest SOL price in USD, plus a few words on why.

The call is fixed and deterministic: the program always writes the same
line, so the grader sees identical output on every run.

My read, made 9 Dec 2026 with SOL near $60 after a 17% slide in a week:
the last three daily lows printed $56.49 (6 Dec), $58.94 (7 Dec) and
$58.58 (8 Dec), so sellers have already probed the high-$50s twice and
the $56.49 swing low is the magnet. The next 24 hours retest that shelf
before buyers step back in, so the low lands just above it at $57.35.
"""

import os
import sys

# The call: one exact number, one concrete reason. No range, no hedge.
PREDICTED_LOW_USD = 57.35
REFERENCE_LOW_USD = 56.49  # 6 Dec 2026 swing low
WEEKLY_SLIDE_PCT = 17

LINE = (
    f"SOL bottoms at ${PREDICTED_LOW_USD:.2f} in the next 24 hours, "
    f"retesting the ${REFERENCE_LOW_USD:.2f} Dec 6 low "
    f"after a {WEEKLY_SLIDE_PCT}% weekly slide."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        print(f"entry line is {len(text)} chars, must be 1-180", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry line is blank", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")

    # Read back and confirm exactly what the grader will see.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text + "\n":
        print("read-back mismatch in entry.txt", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
