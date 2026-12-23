#!/usr/bin/env python3
"""Emit a one-line classic cheeseburger recipe (159 characters)."""

import os
import sys

RECIPE = (
    "Toast a soft plain bun; griddle 45g thin beef patty 60s/side, "
    "salt & pepper, melt on American cheese, add 2 pickles, diced "
    "onion, ketchup, mustard; wrap 1 min."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main(argv):
    target = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE + "\n")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    print(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
