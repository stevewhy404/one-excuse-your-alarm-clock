#!/usr/bin/env python3
"""One Excuse Your Alarm Clock Would Give.

Writes the alarm clock's official filed statement to /output/entry.txt:
one line, 1-160 characters, plain text.
"""

import os

ENTRY = "Snooze was pressed nine times. I sounded every alarm on schedule; the occupant declined to rise."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
