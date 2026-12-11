#!/usr/bin/env python3
"""Replace woven quiz and cookbook chunks with sidebar boxes.

Strips beamer decks and tangled project files from the chapter TeX.
Usage:
    python postprocess_tex.py input.tex output.tex source.nw
"""

from __future__ import annotations

import json
import re
import sys

CHUNK_START = re.compile(r"^<<(.+?)>>=\s*$")
CHUNK_END = re.compile(r"^@\s*$")
SKIP_PREFIXES = ("beamer:", "project:")


def extract_json_chunks(nw_path: str, prefix: str) -> dict[str, dict]:
    found: dict[str, dict] = {}
    lines = open(nw_path).readlines()
    i = 0
    while i < len(lines):
        m = CHUNK_START.match(lines[i])
        if m and m.group(1).startswith(prefix):
            name = m.group(1)
            body: list[str] = []
            i += 1
            while i < len(lines) and not CHUNK_END.match(lines[i]):
                body.append(lines[i])
                i += 1
            try:
                found[name] = json.loads("".join(body))
            except json.JSONDecodeError:
                pass
        i += 1
    return found


def _tex_escape(text: str) -> str:
    """Escape text that will sit in a LaTeX sidebar, outside math."""
    repl = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(repl.get(ch, ch) for ch in text)


def quiz_to_latex(quiz: dict) -> str:
    q = _tex_escape(quiz.get("question", ""))
    choices = quiz.get("choices", [])
    answer_idx = int(quiz.get("answer", 0))
    letters = "abcdefgh"
    rows = []
    for i, choice in enumerate(choices):
        rows.append(f"({letters[i]})~{_tex_escape(str(choice))}")
    letter = letters[answer_idx] if answer_idx < len(letters) else "?"
    answer = _tex_escape(str(choices[answer_idx])) if answer_idx < len(choices) else "?"
    return (
        "\\begin{quizsidebar}\n"
        f"{q}\n\n"
        "\\smallskip\n"
        "\\footnotesize " + " \\\\\n".join(rows) + "\n\n"
        "\\medskip\n"
        "\\rotatebox{180}{\\tiny\\sffamily\\textcolor{gray}{"
        f"({letter})~{answer}"
        "}}\n"
        "\\end{quizsidebar}\n"
    )


def cookbook_to_latex(recipe: dict) -> str:
    title = _tex_escape(recipe.get("title", "Recipe"))
    steps = recipe.get("steps", [])
    note = _tex_escape(recipe.get("note", ""))
    body = []
    for step in steps:
        body.append("\\texttt{" + _tex_escape(str(step)) + "}\\\\")
    if note:
        body.append("\\smallskip\\footnotesize " + note)
    return (
        "\\begin{cookbookbox}[title={Cookbook: " + title + "}]\n"
        + "\n".join(body)
        + "\n\\end{cookbookbox}\n"
    )


def process(tex: str, quizzes: dict[str, dict], cookbooks: dict[str, dict]) -> str:
    lines = tex.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        match = re.search(r"\\moddef\{([^~}]+)", line)
        if match:
            name = match.group(1)
            # noweave may insert a space or index marker; the name we stored
            # is the chunk name up to a noweb index suffix already excluded
            # by [^~}]+. Some names still carry a trailing space.
            name = name.strip()
            interesting = (
                name.startswith("quiz:")
                or name.startswith("cookbook:")
                or name.startswith(SKIP_PREFIXES)
            )
            if interesting:
                while i < len(lines) and "\\nwendcode{}" not in lines[i]:
                    i += 1
                i += 1
                if i < len(lines) and "\\nwbegindocs" in lines[i]:
                    i += 1
                if i < len(lines) and "\\nwdocspar" in lines[i]:
                    i += 1
                if name.startswith("quiz:") and name in quizzes:
                    out.append(quiz_to_latex(quizzes[name]))
                elif name.startswith("cookbook:") and name in cookbooks:
                    out.append(cookbook_to_latex(cookbooks[name]))
                continue
        out.append(line)
        i += 1
    return "\n".join(out)


def main() -> None:
    if len(sys.argv) != 4:
        print(
            "Usage: postprocess_tex.py input.tex output.tex source.nw",
            file=sys.stderr,
        )
        sys.exit(1)
    src_tex, dst_tex, nw = sys.argv[1:]
    quizzes = extract_json_chunks(nw, "quiz:")
    cookbooks = extract_json_chunks(nw, "cookbook:")
    text = open(src_tex).read()
    open(dst_tex, "w").write(process(text, quizzes, cookbooks))


if __name__ == "__main__":
    main()
