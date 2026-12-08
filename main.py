"""A one-line rule for coding agents: prove it, or it is not done.

This sentence is meant to sit inside a system prompt and close the
verification loop that agents keep breaking. It says a task is only
finished once the project's own tests have actually been run on the
change and the passing result has been shown. An untested fix is not
a fix at all -- it is a guess wearing a confident tone. The rule is
short on purpose: a prompt line only works if an agent can remember
it in the middle of a long task.
"""

import os
import sys

LINE = "Never declare a task done until you have run the project's own tests on your change and pasted the passing result — a fix you did not watch pass is a guess, not a fix."
MAX = 200
OUT_PATH = "/output/entry.txt"


def _is_valid(sentence):
    if sentence.strip() == "":
        print("error: empty line", file=sys.stderr)
        return False
    if "\n" in sentence or "\r" in sentence:
        print("error: must be exactly one line", file=sys.stderr)
        return False
    if len(sentence) > MAX:
        print(f"error: {len(sentence)} chars exceeds {MAX}", file=sys.stderr)
        return False
    return True


def main():
    if not _is_valid(LINE):
        return 1
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUT_PATH, 0o644)
    with open(OUT_PATH, "r", encoding="utf-8", newline="") as f:
        reread = f.read()
    if reread != LINE:
        print("error: file contents differ from LINE", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
