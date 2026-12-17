#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os

LINE = "URGENT: undo won't un-send the 3 a.m. text I typed, proofread, and sent twice"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
