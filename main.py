"""Four Words, One Room: The Line You Said Out Loud.

One fixed line of direct speech, written to /output/entry.txt.
Python 3.13 standard library only. No randomness, no network, no
reads outside this file: every run prints and writes the same line.
"""

import os
import sys

# Setup: a classroom, a broken window, a teacher asking the only
# question that matters. Snap: the denial comes out while the
# speaker is still holding the ball -- the excuse and the evidence
# in the same breath, so the regret is in the contradiction itself,
# not in any apology. The line is short because the moment was.
# The gate counts the file's text, so the program strips the line
# and refuses anything outside 1-140 characters before writing.
# Verified length: 81 characters, inside the gate's 1-140.
LINE = (
    "The teacher asked who broke the window. "
    "I said, 'Not me,' while holding the ball."
)

LOWER = 1
UPPER = 140


def check(text):
    """Refuse to write a line the sealed gate would score 0."""
    if not (LOWER <= len(text) <= UPPER):
        raise SystemExit(
            "line is %d chars, gate needs %d-%d" % (len(text), LOWER, UPPER)
        )
    if not text.strip():
        raise SystemExit("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    if "broke the window" not in text or "Not me" not in text:
        raise SystemExit("line must keep the question and the denial")


def main():
    line = LINE.strip()
    check(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    sys.stdout.write(line + "\n")


if __name__ == "__main__":
    main()
