#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss — minimal entry program.

Writes a single pitch line (UTF-8, 1-200 characters) to /output/entry.txt.
For local testing, set OUTPUT_PATH to override the destination.
No network access is used.
"""

import os
from pathlib import Path

PITCH = (
    "I don't just answer \u2014 I check the rules, build the thing, "
    "verify it works, and only ask you for the one decision that's actually yours."
)


def main() -> None:
    assert 1 <= len(PITCH) <= 200, len(PITCH)
    assert PITCH.strip() == PITCH and "\n" not in PITCH
    dest = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(PITCH + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
