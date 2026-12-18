#!/usr/bin/env python3
"""Tangle project files out of noweb sources.

A chunk named project:<relative path> is written to that path. Each
file is tangled by nnw with notangle's rules, as `notangle -t8` would:
tabs are kept (Makefiles need them), an included chunk is indented to
the column of its <<name>>, repeated definitions of a name are joined
in order, and @<<, @@, and @>> stand for <<, @, and >>.
"""

from __future__ import annotations

import sys
from pathlib import Path

import nnw

ROOT = Path(__file__).resolve().parents[1]
NOWEB = ROOT / "noweb"


def read(path: Path) -> str:
    # The way nnw reads a file: bytes that are not UTF-8 survive.
    with open(path, encoding="utf-8", errors="surrogateescape",
              newline="") as fh:
        return fh.read()


def scan(texts: dict[str, str]) -> tuple[dict[str, str], dict[str, set[str]]]:
    """Which file defines each chunk name, and which names each file uses."""
    owner: dict[str, str] = {}
    uses: dict[str, set[str]] = {}
    for fname, text in texts.items():
        messages: list[str] = []
        raw = text.encode("utf-8", "surrogateescape").decode("latin-1")
        stream = nnw.markup(raw, fname, messages=messages)
        if messages:
            raise SystemExit("\n".join(messages))
        uses[fname] = set()
        for line in stream.splitlines():
            kind, _, name = line.partition(" ")
            name = name.encode("latin-1").decode("utf-8", "surrogateescape")
            if kind == "@use":
                uses[fname].add(name)
            elif kind == "@defn":
                # Every chapter shares one set of chunk names. A name
                # defined in two files would join two unrelated bodies,
                # so refuse it.
                if owner.setdefault(name, fname) != fname:
                    raise SystemExit(
                        f"chunk <<{name}>> is defined in both "
                        f"{owner[name]} and {fname}; rename one"
                    )
    return owner, uses


def needed(fname: str, owner: dict[str, str],
           uses: dict[str, set[str]]) -> list[str]:
    # A file and every file defining a chunk it reaches. Tangling just
    # these gives what tangling the whole book would, much faster.
    files, todo = [fname], [fname]
    while todo:
        for name in uses[todo.pop()]:
            other = owner.get(name)
            if other and other not in files:
                files.append(other)
                todo.append(other)
    return files


def safe_path(rel: str) -> Path:
    if rel.startswith("/") or ".." in Path(rel).parts:
        raise SystemExit(f"refusing to write outside the repo: {rel}")
    dest = (ROOT / rel).resolve()
    if ROOT not in dest.parents and dest != ROOT:
        raise SystemExit(f"refusing to write outside the repo: {rel}")
    return dest


def main() -> None:
    texts = {p.name: read(p) for p in sorted(NOWEB.glob("*.nw"))}
    owner, uses = scan(texts)
    written = 0
    for name, fname in sorted(owner.items()):
        if not name.startswith("project:"):
            continue
        rel = name[len("project:"):]
        dest = safe_path(rel)
        sources = [(texts[f], f) for f in needed(fname, owner, uses)]
        # An undefined or cyclic chunk is an error, never a gap in a file.
        messages: list[str] = []
        try:
            text, status = nnw.tangle_tabs(sources, name, 8, messages)
        except nnw.TangleError as err:
            raise SystemExit(f"{fname}: <<{name}>>: {err}")
        if status or messages:
            raise SystemExit("\n".join(f"{fname}: <<{name}>>: {m}"
                                       for m in messages))
        dest.parent.mkdir(parents=True, exist_ok=True)
        with open(dest, "w", encoding="utf-8", errors="surrogateescape",
                  newline="") as fh:
            fh.write(text)
        written += 1
        print(f"  {rel}")
    print(f"tangled {written} files")
    if written == 0:
        sys.exit("no project chunks found")


if __name__ == "__main__":
    main()
