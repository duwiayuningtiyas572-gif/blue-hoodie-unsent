#!/usr/bin/env python3
"""Write the unsent-text entry to entry.txt in the output directory."""

import os

ENTRY = (
    "hey, your blue hoodie has been on my chair for 214 days and i keep "
    "saying i'll drop it off sunday, but giving it back means losing my "
    "last excuse to text you"
)


def main() -> None:
    # Treat an empty or whitespace-only override as unset, so a blank
    # environment value can never redirect the entry into the cwd.
    raw_output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    output_dir = raw_output_dir.strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
