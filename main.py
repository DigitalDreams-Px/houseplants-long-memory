#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line: the note a neglected houseplant leaves for the
person who forgot to water it. Polite on the surface, cutting
underneath, one concrete detail of plant life, no explanation.
"""

import os

ENTRY = "Take your time — my leaves have only been drooping since Tuesday, and the soil remembers everything."

# Revision: sharpened the first draft. "Since Tuesday" gives the neglect a
# date (the plant keeps count — the long memory of the title), and "the soil
# remembers everything" lands the guilt without explaining the joke, while
# the opening courtesy ("Take your time") keeps the passive aggression polite.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
