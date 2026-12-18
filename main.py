#!/usr/bin/env python3
"""Write the missed-meeting excuse one-liner to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I rehearsed my apology for being late so well "
    "that I skipped the part where I actually showed up."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 150 and "\n" not in ENTRY
    assert len(ENTRY.split()) <= 20
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
