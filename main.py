#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt:
a character, a turn, and an ending that lands, inside the 1-240
character gate. No network, no dependencies, no input files.
"""

import os

STORY = (
    "She kept her father's last voicemail for six years, then deleted it "
    "the morning she finally remembered his laugh without pressing play."
)

MAX_CHARS = 240


def main() -> None:
    line = STORY.strip()
    if not line:
        raise SystemExit("story is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"story is {len(line)} chars, over the {MAX_CHARS} gate")
    if "\n" in line or "\r" in line:
        raise SystemExit("story must be a single line")
    if line != line.strip():
        raise SystemExit("story has leading or trailing whitespace")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
