#!/usr/bin/env python3
"""Replace woven quiz, cookbook, package, and shell chunks with sidebar boxes.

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
SIDEBAR_PREFIXES = ("quiz:", "cookbook:", "package:", "shell:", "workbench:")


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
    out = "".join(repl.get(ch, ch) for ch in text)
    # Sidebar text is commands as often as prose. Keep -- and << >>
    # from becoming an en dash and guillemets in the serif and sans fonts.
    return out.replace("--", "-{}-").replace("<<", "<{}<").replace(">>", ">{}>")


def _quiz_parts(quiz: dict) -> tuple[str, str, str, str]:
    q = _tex_escape(quiz.get("question", ""))
    choices = quiz.get("choices", [])
    answer_idx = int(quiz.get("answer", 0))
    letters = "abcdefgh"
    rows = [
        f"({letters[i]})~{_tex_escape(str(choice))}"
        for i, choice in enumerate(choices)
    ]
    letter = letters[answer_idx] if answer_idx < len(letters) else "?"
    answer = (
        _tex_escape(str(choices[answer_idx]))
        if answer_idx < len(choices)
        else "?"
    )
    return q, "\n".join(rows), letter, answer


# A margin note cannot break across pages, so a quiz taller than this
# many estimated margin lines goes in the text column instead.
MARGIN_QUIZ_LINES = 16
MARGIN_CHARS_PER_LINE = 30


def _margin_lines(quiz: dict) -> int:
    """Roughly how many lines a quiz fills in the margin."""
    pieces = [str(quiz.get("question", ""))]
    pieces += [str(c) for c in quiz.get("choices", [])]
    lines = 2  # the title and the line pointing to the answer
    for piece in pieces:
        lines += max(1, -(-len(piece) // MARGIN_CHARS_PER_LINE))
    return lines


def quiz_label(name: str) -> str:
    """The LaTeX label of a quiz chunk; chunk names are unique book-wide."""
    return name.replace("_", "-")


def quiz_to_latex(quiz: dict, *, margin: bool, name: str = "") -> str:
    q, rows, letter, answer = _quiz_parts(quiz)
    label = quiz_label(name) if name else ""
    if margin and _margin_lines(quiz) > MARGIN_QUIZ_LINES:
        margin = False
    if margin:
        choices = rows.replace("\n", "\\par\n")
        return (
            "\\marginquiz{" + label + "}{%\n"
            f"{q}\\par\\smallskip\n"
            f"{choices}%\n"
            "}\n"
        )
    return (
        "\\quizstep{" + label + "}%\n"
        "\\begin{quizsidebar}[title={\\quiztitle{" + label + "}}]\n"
        f"{q}\n\n"
        "\\smallskip\n"
        "\\footnotesize " + rows.replace("\n", " \\\\\n") + "\n"
        "\\end{quizsidebar}\n"
    )


def quiz_answer_key(answers: list[tuple[str, dict]]) -> str:
    """The chapter's quiz answers, collected at its end."""
    if not answers:
        return ""
    items = []
    for name, quiz in answers:
        _, _, letter, answer = _quiz_parts(quiz)
        context = _tex_escape(str(quiz.get("context", "")))
        label = quiz_label(name)
        item = (
            "\\quizanswer{" + label + "}{(" + letter + ")~" + answer + "}"
            "{" + context + "}"
        )
        items.append(item)
    return (
        "\n\\begin{quizanswers}\n" + "\n".join(items) + "\n\\end{quizanswers}\n"
    )


def _breakable_tt(text: str) -> str:
    """Typewriter text that may break at spaces and slashes."""
    escaped = (
        _tex_escape(text)
        .replace("/", "/\\allowbreak{}")
        .replace("'", "\\textquotesingle{}")
        .replace("`", "\\textasciigrave{}")
    )
    return "{\\ttfamily\\small " + escaped + "}"


def cookbook_to_latex(recipe: dict) -> str:
    title = _tex_escape(recipe.get("title", "Recipe"))
    steps = recipe.get("steps", [])
    note = _tex_escape(recipe.get("note", ""))
    body = []
    for step in steps:
        # A hanging indent marks a command's wrapped part as a continuation.
        body.append(
            "{\\hangindent=1.5em\\hangafter=1 "
            + _breakable_tt(str(step))
            + "\\par}"
        )
    if note:
        body.append("\\smallskip\\footnotesize " + note)
    return (
        "\\begin{cookbookbox}[title={Cookbook: " + title + "}]\n"
        + "\n".join(body)
        + "\n\\end{cookbookbox}\n"
    )


def _href(url: str, label: str) -> str:
    safe = (
        url.replace("\\", "")
        .replace("%", "\\%")
        .replace("#", "\\#")
        .replace("&", "\\&")
    )
    return "\\href{" + safe + "}{" + _tex_escape(label) + "}"


def package_to_latex(pkg: dict) -> str:
    name = _tex_escape(pkg.get("name", "Package"))
    debian = pkg.get("install", "")
    fedora = pkg.get("fedora", "")
    home = pkg.get("home", "")
    docs = pkg.get("docs", "")
    tour = pkg.get("tour", "")
    note = _tex_escape(pkg.get("note", ""))
    lines: list[str] = []
    if debian:
        if fedora or debian.startswith("sudo apt"):
            lines.append(
                "{\\sffamily\\footnotesize Debian}\\par "
                + _breakable_tt(debian)
                + "\\par"
            )
        else:
            lines.append(_breakable_tt(debian) + "\\par")
    if fedora:
        lines.append(
            "{\\sffamily\\footnotesize Fedora / RHEL}\\par "
            + _breakable_tt(fedora)
            + "\\par"
        )
    links = []
    if home:
        links.append(_href(home, "Home"))
    if docs:
        links.append(_href(docs, "Documentation"))
    if tour:
        links.append(_href(tour, "Getting started"))
    body = "\n".join(lines) + "\\smallskip\n" + " \\textbar\\ ".join(links)
    if note:
        body += "\\par\\smallskip\\footnotesize " + note
    return (
        "\\begin{packagebox}[title={" + name + "}]\n"
        + body
        + "\n\\end{packagebox}\n"
    )


def _see_also(labels: list[str]) -> str:
    """'More in Chapter~\\ref{a}.' for the chapter labels a sidebar names."""
    refs = [
        "\\ref{" + re.sub(r"[^A-Za-z0-9:_-]", "", str(label)) + "}"
        for label in labels
        if str(label).strip()
    ]
    if not refs:
        return ""
    if len(refs) == 1:
        return "More in Chapter~" + refs[0] + "."
    if len(refs) == 2:
        return "More in Chapters~" + refs[0] + " and~" + refs[1] + "."
    return (
        "More in Chapters~" + ", ".join(refs[:-1]) + ", and~" + refs[-1] + "."
    )


def _with_code(text: str) -> str:
    """Escape prose, and set each `backquoted` span in typewriter."""
    pieces = text.split("`")
    if len(pieces) % 2 == 0:
        return _tex_escape(text)
    return "".join(
        _breakable_tt(piece) if i % 2 else _tex_escape(piece)
        for i, piece in enumerate(pieces)
    )


def shell_to_latex(item: dict) -> str:
    title = _tex_escape(item.get("title", "Shell"))
    body = _with_code(item.get("body", ""))
    example = item.get("example", "")
    see = item.get("see", [])
    if isinstance(see, str):
        see = [see]
    parts = [body]
    if example:
        parts.append("\\smallskip\\par " + _breakable_tt(str(example)))
    more = _see_also(see)
    if more:
        parts.append("\\smallskip\\par{\\footnotesize\\itshape " + more + "}")
    return (
        "\\begin{shellbox}[title={Shell: " + title + "}]\n"
        + "\n".join(parts)
        + "\n\\end{shellbox}\n"
    )


def workbench_to_latex(item: dict) -> str:
    """The author's first-person note. Blank lines in body start new
    paragraphs. main.tex sets the signature, the author's initials."""
    title = "From the workbench"
    if item.get("title"):
        title += ": " + _tex_escape(item["title"])
    paragraphs = [
        _with_code(par.strip())
        for par in str(item.get("body", "")).split("\n\n")
        if par.strip()
    ]
    return (
        "\\begin{workbenchbox}[title={" + title + "}]\n"
        + "\\par\\smallskip\n".join(paragraphs)
        + "\\par\\hfill\\textup{--- \\workbenchsignature}"
        + "\n\\end{workbenchbox}\n"
    )


_REGION = re.compile(
    r"\\(chapter|section|subsection)\*?\{([^{}]*)\}"
)


def _end_quiz_region(line: str) -> bool | None:
    """True inside a chapter quiz, False when a new section starts."""
    match = _REGION.search(line)
    if not match:
        return None
    title = match.group(2).strip().casefold()
    return title in {"chapter quiz", "questions"}


# A code line wider than the text column runs off the page. The PDF
# wraps it and marks the continuation. The tangled file keeps the
# line whole.
CODE_COLUMNS = 55
_CODE_UNIT = re.compile(r"\\[\\{}]|\\[A-Za-z]+(?:\{\})?|.")


def wrap_code_line(line: str, width: int = CODE_COLUMNS) -> list[str]:
    units = _CODE_UNIT.findall(line)
    if len(units) <= width:
        return [line]
    if any(u.startswith("\\") and u not in ("\\\\", "\\{", "\\}") for u in units):
        return [line]
    indent = len(line) - len(line.lstrip(" "))
    lead = " " * (indent + 4)
    rows: list[str] = []
    first = True
    while True:
        room = width if first else width - len(lead) - 3
        if len(units) <= room:
            rows.append(("" if first else lead + "\\nwcontinue{}") + "".join(units))
            return rows
        cut = max(
            (k for k in range(room, indent if first else 0, -1) if units[k - 1] == " "),
            default=room,
        )
        head = "".join(units[:cut]).rstrip(" ")
        rows.append(head if first else lead + "\\nwcontinue{}" + head)
        units = units[cut:]
        while units and units[0] == " ":
            units.pop(0)
        first = False


def process(
    tex: str,
    quizzes: dict[str, dict],
    cookbooks: dict[str, dict],
    packages: dict[str, dict],
    shells: dict[str, dict] | None = None,
    workbenches: dict[str, dict] | None = None,
) -> str:
    shells = shells or {}
    workbenches = workbenches or {}
    lines = tex.split("\n")
    out: list[str] = []
    i = 0
    in_code = False
    in_end_quiz = False
    answers: list[tuple[str, dict]] = []
    while i < len(lines):
        line = lines[i]
        if r"\nwbegincode" in line:
            in_code = True
        if not in_code:
            region = _end_quiz_region(line)
            if region is not None:
                in_end_quiz = region
        if r"\nwendcode" in line:
            in_code = False
        match = re.search(r"\\moddef\{([^~}]+)", line)
        if match:
            name = match.group(1)
            # noweave may insert a space or index marker; the name we stored
            # is the chunk name up to a noweb index suffix already excluded
            # by [^~}]+. Some names still carry a trailing space.
            name = name.strip()
            interesting = name.startswith(SIDEBAR_PREFIXES) or name.startswith(
                SKIP_PREFIXES
            )
            if interesting:
                while i < len(lines) and "\\nwendcode{}" not in lines[i]:
                    i += 1
                if i < len(lines) and r"\nwendcode" in lines[i]:
                    in_code = False
                i += 1
                if i < len(lines) and "\\nwbegindocs" in lines[i]:
                    i += 1
                if i < len(lines) and "\\nwdocspar" in lines[i]:
                    i += 1
                if name.startswith("quiz:") and name in quizzes:
                    out.append(
                        quiz_to_latex(
                            quizzes[name], margin=not in_end_quiz, name=name
                        )
                    )
                    answers.append((name, quizzes[name]))
                elif name.startswith("cookbook:") and name in cookbooks:
                    out.append(cookbook_to_latex(cookbooks[name]))
                elif name.startswith("package:") and name in packages:
                    out.append(package_to_latex(packages[name]))
                elif name.startswith("shell:") and name in shells:
                    out.append(shell_to_latex(shells[name]))
                elif name.startswith("workbench:") and name in workbenches:
                    out.append(workbench_to_latex(workbenches[name]))
                continue
        if in_code and "\\nw" not in line and "\\LA{}" not in line:
            out.extend(wrap_code_line(line))
        else:
            out.append(line)
        i += 1
    out.append(quiz_answer_key(answers))
    return "\n".join(out)


# Repeated in every chapter. They are navigation, not terms.
_INDEX_SKIP = {
    "for more information",
    "references",
    "glossary",
    "lab",
    "chapter quiz",
    "questions",
    "the entries",
}
_HEADING = re.compile(
    r"\\(chapter|section|subsection|subsubsection|paragraph)(\*)?\{([^{}]*)\}"
)
_MAKEINDEX_SPECIAL = set('!"@|')


def _index_entry(raw: str) -> str | None:
    """A makeindex entry for a heading or glossary term, or None to skip."""
    plain = raw.strip().rstrip(".").strip()
    if not plain or plain.casefold() in _INDEX_SKIP:
        return None
    sort = plain.replace(r"\LaTeX", "LaTeX").replace(r"\TeX", "TeX")
    sort = sort.replace(r"\_", "_")
    sort = re.sub(r"\\[a-zA-Z]+", "", sort)
    sort = sort.replace("{", "").replace("}", "").strip()
    if not sort:
        return None

    def quote(text: str) -> str:
        return "".join(
            f'"{ch}' if ch in _MAKEINDEX_SPECIAL else ch for ch in text
        )

    display: list[str] = []
    i = 0
    while i < len(plain):
        if plain[i] == "\\":
            j = i + 1
            while j < len(plain) and plain[j].isalpha():
                j += 1
            display.append(plain[i:j])
            i = j
            continue
        if plain[i] in _MAKEINDEX_SPECIAL:
            display.append('"')
        display.append(plain[i])
        i += 1
    shown = "".join(display)
    if shown == quote(sort) and "\\" not in shown:
        body = quote(sort)
    else:
        body = quote(sort) + "@" + shown
    return "\\index{" + body + "}"


def add_index_marks(text: str) -> str:
    """Index chapter and section titles, and glossary paragraphs.

    The comprehensive glossary is a later copy of those paragraphs, so
    it is left alone: the page that matters is the chapter that
    defined the word. Code listings are left alone too.
    """
    lines = text.splitlines()
    in_code = False
    out: list[str] = []
    for line in lines:
        if r"\nwbegincode" in line:
            in_code = True
        if not in_code:
            match = _HEADING.search(line)
            if match and not line.lstrip().startswith("%"):
                entry = _index_entry(match.group(3))
                end = match.end()
                if entry and not line[end:].startswith("\\index"):
                    line = line[:end] + entry + line[end:]
        if r"\nwendcode" in line:
            in_code = False
        out.append(line)
    joined = "\n".join(out)
    if text.endswith("\n"):
        joined += "\n"
    return joined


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
    packages = extract_json_chunks(nw, "package:")
    shells = extract_json_chunks(nw, "shell:")
    workbenches = extract_json_chunks(nw, "workbench:")
    text = open(src_tex).read()
    text = process(text, quizzes, cookbooks, packages, shells, workbenches=workbenches)
    open(dst_tex, "w").write(add_index_marks(text))


if __name__ == "__main__":
    main()
