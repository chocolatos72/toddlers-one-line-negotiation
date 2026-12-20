#!/usr/bin/env python3
"""Toddler's One-Line Negotiation — make.fun entry.

Writes the one-line entry text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Pure standard library, no network, no randomness.
"""

import os
from pathlib import Path

# 78 characters, inside the 120-character gate.
LINE = "Bedtime is just a suggestion. I checked with the moon, she said I can stay up."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
