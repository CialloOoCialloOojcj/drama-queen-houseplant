#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun one-liner entry.

Reads the plant's one-line complaint from one-liner.txt (kept next to
this script) and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt, the file
the house judge reads. Deterministic: same input, same output, every run.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINE_FILE = HERE / "one-liner.txt"

HELP = """Drama Queen Houseplant — a neglected houseplant speaks.

Usage:
  python3 main.py            Write the one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
  python3 main.py --help     Show this help

The plant's line lives in one-liner.txt, next to this script.
"""


def load_line() -> str:
    text = LINE_FILE.read_text(encoding="utf-8").strip()
    if not text:
        raise SystemExit("one-liner.txt is empty — the plant has gone silent.")
    if len(text) > 140:
        raise SystemExit(
            f"one-liner is {len(text)} characters; the gate allows at most 140."
        )
    return text


def main(argv: list[str]) -> int:
    if "--help" in argv or "-h" in argv:
        print(HELP, end="")
        return 0
    line = load_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"(The plant has spoken: {len(line)} characters written to {out_path})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
