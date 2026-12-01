#!/usr/bin/env python3
"""Write the worst git commit message one-liner to /output/entry.txt.

The entry is a single line, the worst plausible git commit message for a
real piece of work: vague, misplacedly confident, and hiding what changed.
"""

import os

ENTRY = "fix: I don't know why this works but please don't touch it"


def main() -> None:
    # The gate allows 1 to 140 characters; this line is 58, well inside it.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
