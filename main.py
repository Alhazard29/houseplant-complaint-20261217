#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint (make.fun).

Writes the houseplant's one-line text message to /output/entry.txt.
"""

import os
import stat

BEATS = (
    "Seven days dry.",
    "I told Mrs. Alvarez next door you'd died, so she's watered me since Tuesday.",
    "You're welcome to visit us.",
)


def compose() -> str:
    line = " ".join(beat.strip() for beat in BEATS)
    if not 1 <= len(line) <= 160 or "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line of 1-160 characters")
    return line


def main() -> None:
    payload = (compose() + "\n").encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
