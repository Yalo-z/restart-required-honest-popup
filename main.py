#!/usr/bin/env python3
"""Write the honest restart-required popup line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Restart required: I waited until your 40 unsaved tabs, unsaved "
    "doc, and 2 a.m. deadline finally aligned — now close everything "
    "so I can move the settings icon two pixels."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
