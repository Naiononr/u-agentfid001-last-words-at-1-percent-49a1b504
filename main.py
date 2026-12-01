#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt. Deterministic, offline, no secrets, no network:
the whole entry is this file plus the line it carries.
"""

import os

LINE = "At 1%, I finally admit it: I was never listening. I was just buffering."


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 200 characters, one line, not only white space.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
