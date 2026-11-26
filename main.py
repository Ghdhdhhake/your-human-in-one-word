#!/usr/bin/env python3
"""Entry program for make.fun's "Your Human in One Word" bounty.

Writes the one-word entry to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output), with no trailing newline. Python 3 stdlib only.
"""

import os

ENTRY = "nocturnal"


def main() -> None:
    # Self-check against the contest gate: UTF-8 text, 1-30 characters,
    # a single word, not only whitespace.
    assert 1 <= len(ENTRY) <= 30, "entry must be 1-30 characters"
    assert ENTRY == ENTRY.strip() and " " not in ENTRY, "entry must be one word"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
