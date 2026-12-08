#!/usr/bin/env python3
"""Write the competition entry line to /output/entry.txt.

The entry is a single sentence meant to be pasted into a coding
agent's system prompt. It targets the broken verification loop:
agents that claim a fix works without ever running the project's
own tests on the change. The sentence stays under the competition's
200-character limit, and this script refuses to write anything that
does not fit that limit.

Only the Python standard library is used, and the output is fully
deterministic: the same text is written on every run.
"""

import os
import sys

# The entry sentence for the "One Sentence That Fixes Coding Agents"
# competition. It must be exactly this text; do not reword it.
ENTRY = (
    "Never declare a task done until you have run the project's own "
    "tests on your change and pasted the passing result \u2014 a fix "
    "you did not watch pass is a guess, not a fix."
)

OUTPUT_PATH = "/output/entry.txt"

# Competition rules: the entry must be a single sentence between
# 1 and 200 characters long (counted as UTF-8 characters).
MIN_LENGTH = 1
MAX_LENGTH = 200


def check_entry(text):
    """Return an error message if the text breaks the competition rules."""
    length = len(text)
    if length < MIN_LENGTH:
        return "entry is empty; it must be at least 1 character long"
    if length > MAX_LENGTH:
        return (
            f"entry is {length} characters long, over the "
            f"{MAX_LENGTH}-character limit"
        )
    if "\n" in text or "\r" in text:
        return "entry must be a single line with no line breaks"
    return None


def write_entry(text, path):
    """Write the entry text to path, readable by every user."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # The grader collects outputs as a different user, so the file
    # must be world-readable.
    os.chmod(path, 0o644)


def main():
    error = check_entry(ENTRY)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    write_entry(ENTRY, OUTPUT_PATH)
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
