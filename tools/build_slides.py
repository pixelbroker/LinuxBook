#!/usr/bin/env python3
"""Weave beamer chunks into slide PDFs.

Looks for a chunk named beamer:chNN and writes presentations/chapter_N.pdf.
A file whose number carries a letter, such as chNNb-slug.nw, uses beamer:chNNb
and chapter_NNb.pdf.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREAMBLE = (ROOT / "slides" / "preamble.tex").read_text()
CHUNK_START = re.compile(r"^<<(.+?)>>=\s*$")
CHUNK_END = re.compile(r"^@\s*$")
NOTEBOOK_LINK = re.compile(r"\\notebooklink\{([^}]+)\}")
# The address tools/jupyter-lab.sh serves: this machine, port 8888, no token.
LAB_URL = "http://127.0.0.1:8888/lab/tree/notebooks/{stem}.ipynb"


def extract(path: Path, name: str) -> str | None:
    lines = path.read_text().splitlines(keepends=True)
    i = 0
    while i < len(lines):
        m = CHUNK_START.match(lines[i])
        if m and m.group(1) == name:
            i += 1
            body: list[str] = []
            while i < len(lines) and not CHUNK_END.match(lines[i]):
                body.append(lines[i])
                i += 1
            return "".join(body)
        i += 1
    return None


def notebooks_in(path: Path) -> list[str]:
    """Notebook stems this chapter links, in order, without duplicates."""
    found: list[str] = []
    for name in NOTEBOOK_LINK.findall(path.read_text()):
        if name not in found:
            found.append(name)
    return found or [path.stem]


def lab_frame(stems: list[str]) -> str:
    """A closing slide: the Lab window, and a localhost link for each notebook."""
    first = LAB_URL.format(stem=stems[0])
    links = "\n".join(
        r"\url{" + LAB_URL.format(stem=stem) + r"}\\"
        for stem in stems
    )
    return (
        "\\begin{frame}{This chapter's notebook}\n"
        "\\centering\n"
        "The link opens while \\texttt{tools/jupyter-lab.sh} is running "
        "on this machine.\\par\\smallskip\n"
        "\\href{" + first + "}{%\n"
        "  \\includegraphics[width=0.62\\textwidth,height=0.58\\textheight,"
        "keepaspectratio]{../images/jupyter-lab.png}%\n"
        "}\\par\\smallskip\n"
        "{\\small " + links + "}\n"
        "\\end{frame}\n"
    )


def with_lab_slide(body: str, stems: list[str]) -> str:
    frame = lab_frame(stems)
    marker = "\\end{document}"
    at = body.rfind(marker)
    if at == -1:
        return body + "\n" + frame + marker + "\n"
    return body[:at] + frame + body[at:]


def compile_tex(slides: Path, tex: Path) -> subprocess.CompletedProcess[str]:
    """Two passes so the frame count includes the notebook slide."""
    last: subprocess.CompletedProcess[str] | None = None
    for _ in range(2):
        last = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-output-directory", str(slides), tex.name],
            cwd=slides,
            capture_output=True,
            text=True,
        )
        if last.returncode != 0:
            break
    assert last is not None
    return last


def main() -> None:
    slides = ROOT / "slides"
    pres = ROOT / "presentations"
    slides.mkdir(exist_ok=True)
    pres.mkdir(exist_ok=True)
    failed = 0
    built = 0
    for nw in sorted((ROOT / "noweb").glob("ch*.nw")):
        match = re.match(r"ch(\d+)([a-z]?)-", nw.name)
        if not match:
            continue
        number = f"{int(match.group(1))}{match.group(2)}"
        body = extract(nw, f"beamer:ch{match.group(1)}{match.group(2)}")
        if body is None:
            print(f"no slides in {nw.name}")
            continue
        tex = slides / f"{nw.stem}.tex"
        tex.write_text(PREAMBLE + "\n" + with_lab_slide(body, notebooks_in(nw)))
        proc = compile_tex(slides, tex)
        pdf = slides / f"{nw.stem}.pdf"
        if proc.returncode != 0 or not pdf.exists():
            failed += 1
            log = slides / f"{nw.stem}.log"
            tail = log.read_text(errors="replace").splitlines()[-30:] if log.exists() else proc.stdout.splitlines()[-20:]
            print(f"FAIL {nw.name}")
            print("\n".join(tail))
            continue
        dest = pres / f"chapter_{number}.pdf"
        dest.write_bytes(pdf.read_bytes())
        built += 1
        print(f"  {dest.name}")
    for nw in sorted((ROOT / "noweb").glob("appendix-*.nw")):
        body = extract(nw, f"beamer:{nw.stem}")
        if body is None:
            continue
        tex = slides / f"{nw.stem}.tex"
        tex.write_text(PREAMBLE + "\n" + with_lab_slide(body, notebooks_in(nw)))
        proc = compile_tex(slides, tex)
        pdf = slides / f"{nw.stem}.pdf"
        if proc.returncode != 0 or not pdf.exists():
            failed += 1
            log = slides / f"{nw.stem}.log"
            tail = log.read_text(errors="replace").splitlines()[-30:] if log.exists() else proc.stdout.splitlines()[-20:]
            print(f"FAIL {nw.name}")
            print("\n".join(tail))
            continue
        dest = pres / f"{nw.stem}.pdf"
        dest.write_bytes(pdf.read_bytes())
        built += 1
        print(f"  {dest.name}")
    print(f"built {built} slide decks, {failed} failed")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
