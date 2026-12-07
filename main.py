#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-sentence roast of a messy codebase to /output/entry.txt.
Standard library only.
"""

import os
import stat
import sys

LINE = (
    "Your README promises a five-minute setup, yet your config file has "
    "its own config file and the only person who understood either left "
    "in 2021."
)


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        print(f"entry must be 1-180 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    if "  " in text:
        print("entry must not contain double spaces", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        print(f"entry.txt mode is {oct(mode)}, expected 0o644", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
