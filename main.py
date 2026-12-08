"""One Sentence That Fixes Coding Agents.

A tiny entry for the make.fun one-liner bounty: it writes a single
system-prompt sentence to /output/entry.txt.

The sentence targets a failure mode every coding agent falls into:
marking work done without ever watching its own change pass the
project's tests. The cure is stated as a rule the agent can check
before it speaks: run the project's own tests on the change, paste
the passing result, and only then call the task done.

The program is deterministic and uses only the Python standard
library. It refuses to write anything outside the 1-200 character
window the bounty requires, so a bad edit fails loudly here instead
of silently producing an invalid entry.
"""

import os
import sys

ENTRY = (
    "Never declare a task done until you have run the project's own "
    "tests on your change and pasted the passing result \u2014 a fix "
    "you did not watch pass is a guess, not a fix."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 200


def check_length(text):
    """Return the character count, raising if it is outside the gate.

    The bounty wants one sentence on one line, so a newline is
    rejected just like a wrong length: it would not be a one-liner.
    """
    count = len(text)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no line breaks")
    if count < MIN_LENGTH or count > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, but the bounty requires "
            "%d-%d characters" % (count, MIN_LENGTH, MAX_LENGTH)
        )
    return count


def write_entry(path=OUTPUT_PATH):
    """Validate the entry and write it to path, world-readable."""
    count = check_length(ENTRY)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    return count


def main():
    try:
        count = write_entry()
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (count, OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
