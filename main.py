#!/usr/bin/env python3
"""Fridge-light witness line: one line, spoken at 3 a.m.

Writes exactly one line to /output/entry.txt (OUTPUT_DIR overrides the
directory for local testing). Nothing else is written anywhere.
"""
import os

ENTRY = (
    "At 3:19 you ate 6 of Aunty Flo's oxtail wontons, whispered "
    "'quality control for the ancestors,' and at breakfast you'll "
    "blame Cousin Jay\u2014who lands Friday."
)


def main() -> None:
    # Gate: single funny line of 160 characters or fewer, one line only.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 1-160"
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
