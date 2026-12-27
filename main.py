#!/usr/bin/env python3
"""make.fun entry: One Sentence — The Lie You Tell Yourself Every Morning.

Writes the final one-sentence entry (204 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), exactly one line with
no trailing newline. Standard library only.
"""

import os

ENTRY = "\"Five more minutes,\" I tell the ceiling at 6:40, then again at 6:50 and 7:00, while my shoes wait by the door, my shirt hangs on a chair, and the 7:15 train keeps a schedule that has stopped believing me."


def main() -> None:
    # Editor revision (2026-12-27): entry text unchanged; the write
    # below was re-checked locally for one line, 204 characters and
    # no trailing newline before this revision was committed.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
