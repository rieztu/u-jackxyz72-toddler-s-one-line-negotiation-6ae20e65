#!/usr/bin/env python3
"""A toddler negotiates with the vegetables.

One pea has been eaten. In toddler law, that is a formal introduction,
and nobody said an introduction has to become a friendship.
"""

import os


LINE = (
    "Mama, I ate one pea — me and the vegetables have met, "
    "but we don't have to be friends."
)

MAX_LEN = 120


def check_line(line):
    """Keep the negotiation to one short spoken line."""
    if "\n" in line:
        raise ValueError("the entry must be a single line")
    if len(line) > MAX_LEN:
        raise ValueError("the entry must be at most 120 characters")


def main():
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
