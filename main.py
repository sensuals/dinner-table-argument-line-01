#!/usr/bin/env python3
"""Write the Dinner Table Argument Line entry sentence to entry.txt.

The entry is one plain-text sentence: an unpopular food opinion that
could start an argument at a dinner table. Standard library only, no
network, deterministic: the sentence is a literal and every run writes
the same bytes.
"""

import os

LINE = "Breakfast for dinner is just dinner admitting it lost the day."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
