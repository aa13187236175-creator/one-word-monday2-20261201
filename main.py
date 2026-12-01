#!/usr/bin/env python3
"""Entry for make.fun's "One Word Monday" bounty.

Writes a single word that sums up Monday to /output/entry.txt.
"""

import os

LINE = "Rebooting"


def main() -> None:
    """Write the one word to the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
