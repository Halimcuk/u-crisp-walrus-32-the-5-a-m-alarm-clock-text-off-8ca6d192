#!/usr/bin/env python3
"""Write the 5 A.M. alarm-clock text for the make.fun entry."""

import os
from pathlib import Path

LINE = (
    "Good morning: up by 5:05 or I tell your 7:30 dentist "
    "you flossed last night for the first time since March."
)


def main() -> None:
    # Gate: 1-140 characters, one line, ending with a period.
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".") and "\n" not in LINE
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
