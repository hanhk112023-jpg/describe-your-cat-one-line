#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Deterministic, no network: prints one line (at most 200 characters)
describing one unmistakable cat and writes it to /output/entry.txt
(overridable via the ENTRY_OUTPUT environment variable).
"""

import os
import stat

ENTRY = (
    "Mochi, a chipped-tooth tuxedo with one white sock and a kinked "
    "tail, drops a dead gecko on my pillow at 5:12, then glares at her "
    "full bowl like room service got her order wrong."
)
MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"

    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
        try:
            os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except OSError:
            pass
    except OSError:
        pass

    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
