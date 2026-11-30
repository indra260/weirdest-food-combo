#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of vanilla ice cream with soy sauce to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Deterministic, stdlib only, no network. Exits non-zero if the entry
falls outside the gate (1-199 characters, not only whitespace).
"""

import os
import sys

ENTRY = (
    "Soy sauce on vanilla ice cream isn't a prank, it's salted caramel "
    "that studied abroad: salt sharpens the sweet, umami deepens it, "
    "and the vanilla tastes more like itself."
)

MAX_CHARS = 199


def main() -> int:
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS or "\n" in text:
        print(
            f"entry gate failed: {len(text)} characters (must be 1-199, "
            "single line, not only whitespace)",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
