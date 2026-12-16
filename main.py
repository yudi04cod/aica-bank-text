#!/usr/bin/env python3
"""2 A.M. Bank Text — make.fun bounty entry.

Writes exactly one line to /output/entry.txt: the message a bank
account sends its owner at 2 A.M. after an impulse purchase, in the
account's own voice. Deterministic: the same bytes on every run.
Python standard library only.
"""

import os

LINE = (
    "Hi, it's your balance. We saw the 2 A.M. purchase. We need "
    "to talk \u2014 ideally before you do it again tomorrow."
)
MAX_CHARS = 179


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "line must fit the gate"
    assert LINE.strip() and "\n" not in LINE, "exactly one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
