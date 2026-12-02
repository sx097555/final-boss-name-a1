#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes a single original final-boss name to /output/entry.txt.
The name is the whole entry: nothing else.
"""

import os

BOSS_NAME = "The Starless King"


def validate(name: str) -> None:
    """Enforce the contest gate: 1-60 UTF-8 chars, 1-3 words, not blank."""
    if not name or not name.strip():
        raise ValueError("boss name must not be blank")
    if len(name) != len(name.strip()):
        raise ValueError("boss name must not have leading/trailing whitespace")
    if len(name) > 60:
        raise ValueError(f"boss name is {len(name)} chars, over the 60 limit")
    if not 1 <= len(name.split()) <= 3:
        raise ValueError("boss name must be 1-3 words")


def main() -> None:
    validate(BOSS_NAME)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)
    print(f"Wrote boss name to {entry_path}: {BOSS_NAME}")


if __name__ == "__main__":
    main()
