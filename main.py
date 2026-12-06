#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse for dropping the prod DB.

Writes the entry text to ``entry.txt`` inside the output directory
(``--output``, else ``$MAKEFUN_OUTPUT_DIR``, else ``/output``).
The file holds exactly the entry line, with no trailing newline.
"""

import argparse
import os
import sys
from pathlib import Path

PARTS = [
    "I didn't drop the prod DB \u2014 I gave it a fresh start.",
    "It had 4.2 million rows of unresolved trauma and zero backups.",
    "Technically the schema is still there.",
    "Emotionally, we're all in the void now.",
]

LINE = " ".join(PARTS)


def resolve_target(output_arg):
    """Return the entry.txt path for the requested output location."""
    raw = output_arg or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(raw)
    if target.suffix == ".txt":
        return target
    return target / "entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the Drop It Like It's Prod entry line."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (or entry.txt path); "
        "defaults to $MAKEFUN_OUTPUT_DIR, else /output.",
    )
    args = parser.parse_args(argv)

    target = resolve_target(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8", newline="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
