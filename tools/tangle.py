#!/usr/bin/env python3
"""Tangle project files out of noweb sources.

A chunk named project:<relative path> is written to that path.
Chunk bodies may reference other chunks with <<name>>. A literal
<< is written @<< in the noweb source, as in classic noweb.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOWEB = ROOT / "noweb"

CHUNK_START = re.compile(r"^<<(.+?)>>=\s*$")
CHUNK_END = re.compile(r"^@\s*$")
REF = re.compile(r"@<<|<<([^<>\n]+)>>")


def load_chunks() -> dict[str, str]:
    chunks: dict[str, str] = {}
    # Every chapter shares one set of chunk names. A name defined in two
    # files would silently take the later file's body, so refuse it.
    owner: dict[str, str] = {}
    for path in sorted(NOWEB.glob("*.nw")):
        lines = path.read_text().splitlines(keepends=True)
        i = 0
        while i < len(lines):
            m = CHUNK_START.match(lines[i])
            if not m:
                i += 1
                continue
            name = m.group(1)
            if owner.setdefault(name, path.name) != path.name:
                raise SystemExit(
                    f"chunk <<{name}>> is defined in both "
                    f"{owner[name]} and {path.name}; rename one"
                )
            i += 1
            body: list[str] = []
            while i < len(lines) and not CHUNK_END.match(lines[i]):
                body.append(lines[i])
                i += 1
            chunks[name] = "".join(body)
            if i < len(lines):
                i += 1
    return chunks


def expand(name: str, chunks: dict[str, str], stack: tuple[str, ...] = ()) -> str:
    if name in stack:
        cycle = " -> ".join((*stack, name))
        raise SystemExit(f"chunk cycle: {cycle}")
    if name not in chunks:
        raise SystemExit(f"missing chunk <<{name}>>")
    body = chunks[name]

    def repl(match: re.Match) -> str:
        if match.group(0) == "@<<":
            return "<<"
        return expand(match.group(1).strip(), chunks, stack + (name,))

    return REF.sub(repl, body)


def safe_path(rel: str) -> Path:
    if rel.startswith("/") or ".." in Path(rel).parts:
        raise SystemExit(f"refusing to write outside the repo: {rel}")
    dest = (ROOT / rel).resolve()
    if ROOT not in dest.parents and dest != ROOT:
        raise SystemExit(f"refusing to write outside the repo: {rel}")
    return dest


def main() -> None:
    chunks = load_chunks()
    written = 0
    for name, _body in sorted(chunks.items()):
        if not name.startswith("project:"):
            continue
        rel = name[len("project:") :]
        dest = safe_path(rel)
        dest.parent.mkdir(parents=True, exist_ok=True)
        text = expand(name, chunks)
        if text and not text.endswith("\n"):
            text += "\n"
        dest.write_text(text)
        written += 1
        print(f"  {rel}")
    print(f"tangled {written} files")
    if written == 0:
        sys.exit("no project chunks found")


if __name__ == "__main__":
    main()
