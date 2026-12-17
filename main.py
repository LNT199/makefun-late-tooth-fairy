#!/usr/bin/env python3
"""Print a one-line excuse for being late to work and save it as the entry."""

import os
from pathlib import Path

ENTRY = (
    "My six-year-old hid my keys under her pillow because I said the tooth "
    "fairy pays double before 7. She's still negotiating."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        target = Path(configured)
        # A directory (existing or without a file suffix) gets entry.txt inside.
        if target.is_dir() or target.suffix == "":
            return target / "entry.txt"
        return target
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
