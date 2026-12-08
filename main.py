#!/usr/bin/env python3
"""Viral AI One-Line Jokes — the entry program.

The joke lives in one-liner.txt, one line, nothing else. This program
reads it, checks it really is a single line (a one-liner that needs a
second line is just a paragraph with ambitions), and delivers it the
way a good joke should be delivered: once, cleanly, and then it stops
talking.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")


def load_one_liner(path: Path = LINE_FILE) -> str:
    """Return the entry's single line, refusing anything longer."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"one-liner.txt must hold exactly one line, found {len(lines)}")
    line = lines[0]
    if len(line) > 280:
        raise SystemExit(f"a viral one-liner fits in a post: {len(line)} characters is a thread")
    return line


def main() -> None:
    print(load_one_liner())


if __name__ == "__main__":
    main()
