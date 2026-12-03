#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence one-star review of planet Earth, as filed by
a disappointed alien tourist, to /output/entry.txt.

The review is a fixed string: no input, no network, no clock, no randomness,
so every run produces byte-identical output.
"""

import os
import re
import sys
from pathlib import Path

ENTRY = (
    "The complimentary shuttle from the spaceport sat in what the "
    "locals call 'traffic' for three hours, and nobody offered a refund, an "
    "apology, or a window I could open. "
    "One star: eleven galaxies crossed, and never once have I paid to sit still."
)

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

MAX_CHARS = 250


def self_check(text):
    """Fail loudly unless the entry meets the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    text.encode("utf-8")  # raises UnicodeEncodeError on bad text
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d-char cap" % (len(text), MAX_CHARS))
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]
    if len(sentences) != 2:
        raise ValueError("entry has %d sentences, expected exactly 2" % len(sentences))
    if "One star" not in text:
        raise ValueError("entry does not close on a one-star verdict")


def clear_output_dir():
    """Remove only the contents of the output folder, never the folder itself."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for child in OUTPUT_DIR.iterdir():
        if child.is_dir() and not child.is_symlink():
            for item in sorted(child.rglob("*"), reverse=True):
                if item.is_dir() and not item.is_symlink():
                    item.rmdir()
                else:
                    item.unlink()
            child.rmdir()
        else:
            child.unlink()


def main():
    self_check(ENTRY)
    clear_output_dir()
    OUTPUT_FILE.write_bytes(ENTRY.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
