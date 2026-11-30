#!/usr/bin/env python3
"""Entry for make.fun bounty u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.

Writes one original funny excuse for skipping a meeting to /output/entry.txt.

Gate (from the kit's RULES.txt): the file must be UTF-8 text of 1 to 140
characters, not only white space. This program validates the line against
that gate before writing, so a bad line fails loudly here instead of
silently at the scorer.

Write method: plain open/write/flush/fsync/close, then an explicit
os.chmod(..., 0o644). Never tempfile + os.replace: a temp file inherits
mode 0600, which the grader (a different user) cannot read.

Line selection: 6 candidates were generated and judged pairwise by a
Caffeine router tournament (5 judge calls, house criteria). This line
won the final 4-1 on margin: the squirrel standoff is the freshest,
most surprising image that still reads as a real excuse, and it lands
tightest in one line.
"""

import os
import sys

LINE = "I locked eyes with a squirrel on the fire escape and we're both too deep in it to stop now."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> None:
    """Check the line against the bounty gate; raise ValueError if invalid."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "line is %d characters, gate requires %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("line must not be only white space")
    line.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8


def main() -> int:
    validate(LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    # Direct write: no temp file, no rename, so the file is readable by
    # the grader from the moment it exists.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(OUTPUT_PATH, 0o644)

    # Read-back verification: what the grader will read must be the line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("read-back mismatch: output does not match the line")

    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
