#!/usr/bin/env python3
"""Build the entry from ordered steps, check it, and publish it atomically."""

import os
import sys
import tempfile
from pathlib import Path

# Each tuple item is one stage of the build, in serving order. Keeping the
# stages separate makes a wording tweak a one-item edit instead of surgery
# on a single long literal, and lets the checks below guard every stage.
STAGES = (
    "Toast a soft plain bun",
    "griddle 45g thin beef patty 60s/side, salt & pepper, melt on "
    "American cheese, add 2 pickles, diced onion, ketchup, mustard",
    "wrap 1 min.",
)

LIMIT = 160
FALLBACK_PATH = Path("/output/entry.txt")


def assemble(stages):
    """Join the stages and reject anything that is not one clean line."""
    for stage in stages:
        if not stage or stage != stage.strip():
            raise ValueError("each stage must be non-empty and unpadded")
        if "  " in stage or "\n" in stage or "\r" in stage:
            raise ValueError("stages must not contain breaks or double spaces")
    line = "; ".join(stages)
    if len(line) > LIMIT:
        raise ValueError(f"assembled line is {len(line)} chars, limit is {LIMIT}")
    return line


def publish(destination, line):
    """Write via a sibling temp file so readers never see a partial entry."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    handle = tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        newline="\n",
        dir=destination.parent,
        prefix=".entry-",
        suffix=".tmp",
        delete=False,
    )
    staging = Path(handle.name)
    try:
        with handle:
            handle.write(line + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        try:
            staging.chmod(0o644)
        except OSError:
            pass
        os.replace(staging, destination)
    except BaseException:
        staging.unlink(missing_ok=True)
        raise


def run(arguments):
    chosen = Path(arguments[1]) if len(arguments) > 1 else FALLBACK_PATH
    line = assemble(STAGES)
    publish(chosen, line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv))
