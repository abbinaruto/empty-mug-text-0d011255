#!/usr/bin/env python3
"""An empty mug texts its owner at 3 PM.

The joke is office politics from the mug's side of the desk: it is
not just thirsty, it is watching a rival get promoted while the
kettle sits right there. Short enough to read at a glance, which
is exactly how a 3 PM text gets read.
"""
import os

LINE = (
    "3pm. I'm empty, the kettle is right there, and your other mug "
    "just got promoted. Refill me before I start networking."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
