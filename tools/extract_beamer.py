#!/usr/bin/env python3
"""Extract a named chunk from a .nw file and write it to stdout.

Usage:
    python extract_beamer.py input.nw beamer:ch01
"""

import re
import sys

CHUNK_START = re.compile(r"^<<(.+?)>>=\s*$")
CHUNK_END = re.compile(r"^@\s*$")


def extract_chunk(path: str, name: str) -> str | None:
    with open(path) as f:
        lines = f.readlines()
    i = 0
    while i < len(lines):
        m = CHUNK_START.match(lines[i])
        if m and m.group(1) == name:
            body: list[str] = []
            i += 1
            while i < len(lines) and not CHUNK_END.match(lines[i]):
                body.append(lines[i])
                i += 1
            return "".join(body)
        i += 1
    return None


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} input.nw chunk-name", file=sys.stderr)
        sys.exit(1)
    content = extract_chunk(sys.argv[1], sys.argv[2])
    if content is None:
        print(f"Chunk '{sys.argv[2]}' not found in {sys.argv[1]}", file=sys.stderr)
        sys.exit(1)
    sys.stdout.write(content)
