#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt, validates it against
the bounty gate (UTF-8 text, 1 to 200 characters, not only whitespace,
exactly one line), then reads the file back to verify what landed.
"""

import os
import sys

LINE = "I hired a life coach; he quit after one session and hired me as his cautionary tale."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> int:
    # Gate checks on the line before writing anything.
    if not LINE.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if len(LINE) != len(LINE.strip()):
        print("error: line has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(LINE) < 1 or len(LINE) > MAX_CHARS:
        print(
            f"error: line is {len(LINE)} characters, gate requires 1 to "
            f"{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Verify by reading the file back, exactly as the grader will see it.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()

    text = written.rstrip("\n")
    if text != LINE:
        print("error: verification failed, file content differs", file=sys.stderr)
        return 1
    if len(text) < 1 or len(text) > MAX_CHARS or not text.strip():
        print("error: verification failed, gate check on file", file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: verification failed, file is not a single line", file=sys.stderr)
        return 1

    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
