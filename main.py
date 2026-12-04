#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt, validates it against
the bounty gate (UTF-8 text, 1 to 200 characters, not only whitespace,
exactly one line), then reads the file back to verify what landed.
"""

import os
import sys

# The entry: one sentence, semicolon in the middle so the setup and the
# punchline land in a single breath. "cautionary tale" is the joke's
# payoff — the coach flips from teacher to warning, which is why the
# line reads as a self-own rather than a complaint.
ENTRY = "I hired a life coach; he quit after one session and hired me as his cautionary tale."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def check_line(text: str) -> str | None:
    """Return an error message if `text` breaks the bounty gate, else None.

    One helper serves both the pre-write check and the post-read
    verification, so the two can never drift apart.
    """
    if not text.strip():
        return "line is empty or only whitespace"
    if text != text.strip():
        return "line has leading or trailing whitespace"
    if "\n" in text or "\r" in text:
        return "line must be a single line"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return (
            f"line is {len(text)} characters, gate requires "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    return None


def main() -> int:
    error = check_line(ENTRY)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Verify by reading the file back, exactly as the grader will see it.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()

    text = written.rstrip("\n")
    if text != ENTRY:
        print("error: verification failed, file content differs", file=sys.stderr)
        return 1
    error = check_line(text)
    if error is not None:
        print(f"error: verification failed, {error}", file=sys.stderr)
        return 1

    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
