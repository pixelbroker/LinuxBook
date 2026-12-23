#!/usr/bin/env python3
"""Convert a noweb chapter into a Jupyter notebook.

Usage:
    python nw2nb.py input.nw output.ipynb
"""

from __future__ import annotations

import json
import re
import sys
import textwrap
from pathlib import Path

from glossary import get_all_match_patterns

CHUNK_START = re.compile(r"^<<(.+?)>>=\s*$")
CHUNK_END = re.compile(r"^@\s*$")
CHUNK_REF = re.compile(r"^<<(.+?)>>\s*$")

SKIP_ENVS = {
    "tikzpicture",
    "figure",
    "marginfigure",
    "axis",
    "quizsidebar",
    "cookbookbox",
    "kaobox",
}

RUNNABLE = {"py", "bash", "zsh", "tcsh", "c", "cpp", "sql", "js"}
DISPLAY = {
    "cfrag": "c",
    "cppfrag": "cpp",
    "pyfrag": "python",
    "bashfrag": "bash",
    "make": "makefile",
    "html": "html",
    "text": "text",
    "tex": "latex",
    "diff": "diff",
    "gdb": "text",
    "json": "json",
    "css": "css",
    "jsfrag": "javascript",
    "sqlfrag": "sql",
    "vfrag": "verilog",
}

_BRACE = r"(?:[^{}]|\{[^{}]*\})*"



def unescape(body):
    """Undo noweb's code escapes: @<< is <<, and @@ at the start of a line is @."""
    return re.sub(r"(?m)^@@", "@", body.replace("@<<", "<<"))

def _lang_of(name: str) -> str:
    return name.split(":", 1)[0]


def latex_to_markdown(text: str) -> str:
    text = re.sub(r"\\sidenote\{" + _BRACE + r"\}", "", text, flags=re.DOTALL)
    text = re.sub(r"\\marginpar\{" + _BRACE + r"\}", "", text, flags=re.DOTALL)
    def _photo(match: re.Match) -> str:
        name, cap, credit = match.group(1), match.group(2), match.group(3)
        photo = Path(__file__).resolve().parents[1] / "images" / "photos" / name
        if not photo.exists():
            return ""
        return (
            f"\n\n![{cap}](../images/photos/{name})\n\n"
            f"*{cap}* — {credit}\n\n"
        )

    text = re.sub(
        r"\\marginphoto\{([^{}]+)\}\{([^{}]*)\}\{([^{}]*)\}",
        _photo,
        text,
    )
    text = re.sub(
        r"\\emph\{(" + _BRACE + r")\}", r"*\1*", text, flags=re.DOTALL
    )

    lines = text.split("\n")
    out: list[str] = []
    skip_depth = 0
    skip_stack: list[str] = []
    in_quote = False

    for line in lines:
        line = re.sub(r"^@\s+", "", line)
        if line.strip() == "@":
            continue
        line = re.sub(r"(?<!\\)%\s*$", "", line)
        line = line.replace("``", "\u201c").replace("''", "\u201d")

        begin = re.match(r"\\begin\{(\w+)\}", line.strip())
        if begin:
            env = begin.group(1)
            if env in SKIP_ENVS or skip_depth > 0:
                skip_stack.append(env)
                skip_depth += 1
                continue
        if skip_depth > 0:
            end = re.match(r"\\end\{(\w+)\}", line.strip())
            if end and skip_stack and end.group(1) == skip_stack[-1]:
                skip_stack.pop()
                skip_depth -= 1
            continue

        if line.lstrip().startswith("%"):
            continue

        m = re.match(r"\\chapter\*?\{(.+?)\}", line)
        if m:
            out.append(f"# {m.group(1)}")
            continue
        m = re.match(r"\\section\*?\{(.+?)\}", line)
        if m:
            out.append(f"## {m.group(1)}")
            continue
        m = re.match(r"\\subsection\*?\{(.+?)\}", line)
        if m:
            out.append(f"### {m.group(1)}")
            continue
        m = re.match(r"\\subsubsection\*?\{(.+?)\}", line)
        if m:
            out.append(f"#### {m.group(1)}")
            continue

        line = re.sub(r"\\notebooklink\{.*?\}\{.*?\}", "", line)
        line = re.sub(r"\\notebooklink\{.*?\}", "", line)
        line = re.sub(r"\\addcontentsline\{[^{}]*\}\{[^{}]*\}\{[^{}]*\}", "", line)
        line = re.sub(r"\\markboth\{[^{}]*\}\{[^{}]*\}", "", line)
        line = re.sub(
            r"\\presentationlink\{(\d+[a-z]?)\}",
            r"*Slides for this chapter:* `presentations/chapter_\1.pdf`",
            line,
        )
        line = re.sub(r"\\label\{[^}]+\}", "", line)
        line = re.sub(
            r"\\maxim\{(.+)\}", r'<p align="center"><em>\1</em></p>', line
        )
        line = re.sub(r"\\\[", "$$", line)
        line = re.sub(r"\\\]", "$$", line)
        line = re.sub(r"\\emph\{(.+?)\}", r"*\1*", line)
        line = re.sub(r"\\textbf\{(.+?)\}", r"**\1**", line)
        # \textbackslash is a backslash; TeX drops the spaces after a
        # command word, so they go too.
        line = re.sub(r"\\textbackslash(?:\{\})?[ \t]*", r"\\", line)
        line = line.replace("\\{", "{").replace("\\}", "}")
        line = re.sub(r"\\texttt\{(.+?)\}", r"`\1`", line)
        line = re.sub(r"\\textsf\{(.+?)\}", r"\1", line)
        line = re.sub(r"\\url\{(.+?)\}", r"\1", line)
        line = re.sub(r"\\href\{(.+?)\}\{(.+?)\}", r"[\2](\1)", line)
        line = line.replace("~", " ")
        line = re.sub(r"\\(smallskip|medskip|bigskip|noindent|par)\b", "", line)
        line = line.replace("\\quad", " ")
        line = line.replace("\\&", "&")
        line = line.replace("\\%", "%")
        line = line.replace("\\_", "_")
        line = line.replace("\\#", "#")

        if re.match(r"^\s*\\begin\{quote\}\s*$", line):
            in_quote = True
            continue
        if re.match(r"^\s*\\end\{quote\}\s*$", line):
            in_quote = False
            continue
        if in_quote:
            line = "> " + line

        line = re.sub(r"^\\begin\{(itemize|enumerate)\}\s*$", "", line)
        line = re.sub(r"^\\end\{(itemize|enumerate)\}\s*$", "", line)
        line = re.sub(r"^\\item\s*", "- ", line)

        if re.match(
            r"\\(newcommand|marginpar|newpage|marginphoto)\b", line.lstrip()
        ):
            continue
        line = re.sub(
            r"\\(vspace|hspace|vfill|hfill|clearpage|newline)\{[^}]*\}", "", line
        )

        mref = re.match(r"<<(.+?)>>\s*$", line.strip())
        if mref:
            line = f"*See `{mref.group(1)}`.*"
        out.append(line)

    md = "\n".join(out)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip()


def autolink_glossary(md: str) -> str:
    patterns = get_all_match_patterns()
    protected = re.compile(r"`[^`]+`" r"|\[[^\]]*\]\([^)]*\)" r"|\$[^$]+\$")
    lines = []
    in_math = False
    for line in md.split("\n"):
        if line.strip() == "$$":
            in_math = not in_math
            lines.append(line)
            continue
        if in_math or line.startswith("#") or not line.strip():
            lines.append(line)
            continue
        holders: list[str] = []

        def protect(match: re.Match) -> str:
            holders.append(match.group(0))
            return f"\x00{len(holders) - 1}\x00"

        working = protected.sub(protect, line)
        for term, entry in patterns:
            anchor = entry["anchor"]
            regex = re.compile(r"\b(" + re.escape(term) + r")\b", re.IGNORECASE)

            def repl(match: re.Match, _anchor=anchor) -> str:
                return f"[{match.group(1)}](#{_anchor})"

            updated = regex.sub(repl, working)
            if updated != working:
                working = protected.sub(protect, updated)
        for i, original in enumerate(holders):
            working = working.replace(f"\x00{i}\x00", original)
        lines.append(working)
    return "\n".join(lines)


def parse_nw(path: str) -> list[dict]:
    lines = Path(path).read_text().splitlines(keepends=True)
    defs: dict[str, str] = {}
    i = 0
    while i < len(lines):
        m = CHUNK_START.match(lines[i])
        if not m:
            i += 1
            continue
        name = m.group(1)
        i += 1
        body: list[str] = []
        while i < len(lines) and not CHUNK_END.match(lines[i]):
            body.append(lines[i])
            i += 1
        defs[name] = "".join(body)
        i += 1

    segments: list[dict] = []
    prose: list[str] = []

    def flush() -> None:
        text = "".join(prose).strip()
        if text:
            segments.append({"kind": "prose", "name": "", "body": text})
        prose.clear()

    i = 0
    while i < len(lines):
        m = CHUNK_START.match(lines[i])
        if m:
            flush()
            name = m.group(1)
            i += 1
            body_lines: list[str] = []
            while i < len(lines) and not CHUNK_END.match(lines[i]):
                body_lines.append(lines[i])
                i += 1
            i += 1
            body = "".join(body_lines).strip("\n")
            if name.startswith("beamer:") or name.startswith("project:"):
                continue
            if name.startswith("quiz:"):
                kind = "quiz"
            elif name.startswith("cookbook:"):
                kind = "cookbook"
            elif name.startswith("package:"):
                kind = "package"
            elif name.startswith("shell:"):
                kind = "shell"
            elif name.startswith("workbench:"):
                kind = "workbench"
            else:
                kind = "code"
            body = unescape(body)
            segments.append({"kind": kind, "name": name, "body": body})
            continue
        ref = CHUNK_REF.match(lines[i])
        if ref and ref.group(1) in defs:
            flush()
            name = ref.group(1)
            segments.append(
                {
                    "kind": "ref",
                    "name": name,
                    "body": unescape(defs[name].strip("\n")),
                }
            )
        else:
            prose.append(lines[i])
        i += 1
    flush()
    return segments


def md_cell(source: str) -> dict:
    parts = source.split("\n")
    src = [line + "\n" for line in parts[:-1]] + ([parts[-1]] if parts else [])
    return {"cell_type": "markdown", "metadata": {}, "source": src}


def code_cell(source: str) -> dict:
    if not source.endswith("\n"):
        source += "\n"
    parts = source.split("\n")
    # split leaves a trailing empty element when source ends with newline
    src = [line + "\n" for line in parts[:-1]]
    return {
        "cell_type": "code",
        "metadata": {},
        "execution_count": None,
        "outputs": [],
        "source": src,
    }


def _sentinel_wrap(body: str, sentinel: str) -> str:
    if sentinel in body:
        sentinel = sentinel + "_END"
    return body, sentinel


def runnable_source(name: str, body: str) -> str:
    lang = _lang_of(name)
    slug = re.sub(r"[^A-Za-z0-9]+", "_", name)[:40]
    if lang == "py":
        return body
    if lang == "bash":
        return "%%bash\n" + body
    if lang in {"zsh", "tcsh"}:
        shell = lang
        return (
            "%%bash\n"
            f"if command -v {shell} >/dev/null; then\n"
            f"  {shell} << 'LINUXBOOK_{slug}'\n"
            f"{body}\n"
            f"LINUXBOOK_{slug}\n"
            "else\n"
            f"  echo '{shell} is not installed on this machine'\n"
            "fi\n"
        )
    if lang in {"c", "cpp"}:
        compiler = "gcc -std=c11" if lang == "c" else "g++ -std=c++20"
        ext = "c" if lang == "c" else "cpp"
        return (
            "%%bash\n"
            "set -euo pipefail\n"
            f"tmp=$(mktemp -d)\n"
            f"cat > \"$tmp/prog.{ext}\" << 'LINUXBOOK_{slug}'\n"
            f"{body}\n"
            f"LINUXBOOK_{slug}\n"
            f"{compiler} -Wall -Wextra -o \"$tmp/prog\" \"$tmp/prog.{ext}\"\n"
            "\"$tmp/prog\"\n"
        )
    if lang == "sql":
        return (
            "%%bash\n"
            "sqlite3 :memory: << 'LINUXBOOK_SQL'\n"
            ".headers on\n"
            ".mode column\n"
            f"{body}\n"
            "LINUXBOOK_SQL\n"
        )
    if lang == "js":
        return (
            "%%bash\n"
            "if command -v node >/dev/null; then\n"
            f"  node << 'LINUXBOOK_{slug}'\n"
            f"{body}\n"
            f"LINUXBOOK_{slug}\n"
            "else\n"
            "  echo 'node is not installed; the script is in the chapter text'\n"
            "fi\n"
        )
    return body


def display_markdown(name: str, body: str) -> str:
    lang = DISPLAY.get(_lang_of(name), "text")
    return f"```{lang}\n{body}\n```"


# Dedent before the quiz goes in: its JSON starts at column 0, so a
# dedent afterwards finds no common indent and leaves every line
# indented.
_QUIZ_CELL = textwrap.dedent(
    """\
    import sys, os
    for _d in [os.path.join(os.getcwd(), "tools"),
               os.path.join(os.path.dirname(os.getcwd()), "tools"),
               os.path.join(os.path.dirname(os.getcwd()), "..", "tools")]:
        if os.path.isdir(_d) and _d not in sys.path:
            sys.path.insert(0, _d)
            break
    from quiz_widget import render_quiz
    render_quiz(QUIZ)
    """
)


def quiz_source(body: str) -> str:
    return _QUIZ_CELL.replace("QUIZ", body)


def package_markdown(body: str) -> str:
    pkg = json.loads(body)
    name = pkg.get("name", "Package")
    install = pkg.get("install", "")
    home = pkg.get("home", "")
    docs = pkg.get("docs", "")
    tour = pkg.get("tour", "")
    note = pkg.get("note", "")
    links = []
    if home:
        links.append(f"[Home]({home})")
    if docs:
        links.append(f"[Documentation]({docs})")
    if tour:
        links.append(f"[Getting started]({tour})")
    return (
        f"> **Debian — {name}**\n>\n"
        f"> `{install}`\n>\n"
        f"> {' · '.join(links)}\n>\n"
        f"> {note}"
    )


def cookbook_markdown(body: str) -> str:
    recipe = json.loads(body)
    title = recipe.get("title", "Recipe")
    steps = "\n".join(f"    {step}" for step in recipe.get("steps", []))
    note = recipe.get("note", "")
    return f"> **Cookbook — {title}**\n>\n{steps}\n>\n> {note}"


_CHAPTER_TITLES: dict[str, str] | None = None


def chapter_titles() -> dict[str, str]:
    """Map each chapter's \\label to the title on its \\chapter line."""
    global _CHAPTER_TITLES
    if _CHAPTER_TITLES is None:
        _CHAPTER_TITLES = {}
        noweb = Path(__file__).resolve().parents[1] / "noweb"
        for nw in sorted(noweb.glob("*.nw")):
            title = None
            for line in nw.read_text().splitlines():
                m = re.search(r"\\chapter\*?\{(.+)\}", line)
                if m:
                    title = m.group(1)
                m = re.search(r"\\label\{(ch:[^}]+)\}", line)
                if m and title is not None:
                    _CHAPTER_TITLES.setdefault(m.group(1), title)
                    title = None
    return _CHAPTER_TITLES


def workbench_markdown(body: str) -> str:
    """The author's first-person note, as a quote signed with initials."""
    item = json.loads(body)
    title = "From the workbench"
    if item.get("title"):
        title += ": " + item["title"]
    lines = [f"> **{title}**", ">"]
    for par in str(item.get("body", "")).split("\n\n"):
        if par.strip():
            lines += [f"> *{par.strip()}*", ">"]
    lines.append("> — WPN")
    return "\n".join(lines)


def shell_markdown(body: str) -> str:
    item = json.loads(body)
    title = item.get("title", "Shell")
    text = item.get("body", "")
    example = item.get("example", "")
    see = item.get("see", [])
    if isinstance(see, str):
        see = [see]
    titles = chapter_titles()
    names = [f"*{titles.get(label, label)}*" for label in see]
    lines = [f"> **Shell — {title}**", ">", f"> {text}"]
    if example:
        tick = "``" if "`" in example else "`"
        pad = " " if tick == "``" else ""
        lines += [">", f"> {tick}{pad}{example}{pad}{tick}"]
    if names:
        if len(names) == 1:
            more = f"More in the chapter {names[0]}."
        else:
            more = (
                "More in the chapters "
                + ", ".join(names[:-1])
                + " and "
                + names[-1]
                + "."
            )
        lines += [">", f"> {more}"]
    return "\n".join(lines)


def glossary_cells(markdown: str) -> list[dict]:
    patterns = get_all_match_patterns()
    low = markdown.lower()
    used = []
    seen = set()
    for _term, entry in patterns:
        if entry["anchor"] in seen:
            continue
        names = [entry["term"], *entry.get("aliases", [])]
        if any(name.lower() in low for name in names):
            used.append(entry)
            seen.add(entry["anchor"])
    if not used:
        return []
    used.sort(key=lambda e: e["term"].lower())
    cells = [md_cell("---\n## Glossary")]
    for entry in used:
        cells.append(
            md_cell(
                f'<a id="{entry["anchor"]}"></a>\n\n'
                f'**{entry["term"]}** — {entry["definition"]}'
            )
        )
    return cells


def convert(input_path: str, output_path: str) -> None:
    segments = parse_nw(input_path)
    cells: list[dict] = []
    if any(seg["kind"] == "quiz" for seg in segments):
        cells.append(
            md_cell(
                "> **Lab notebook.** Run the cells from the top. "
                "Quizzes score themselves. Shell, C, and SQL cells "
                "use your machine's tools and will fail cleanly when "
                "a tool is not installed."
            )
        )
    seen: set[str] = set()
    all_md: list[str] = []
    for seg in segments:
        if seg["kind"] == "prose":
            md = autolink_glossary(latex_to_markdown(seg["body"]))
            if md.strip():
                all_md.append(md)
                cells.append(md_cell(md))
        elif seg["kind"] == "quiz":
            cells.append(code_cell(quiz_source(seg["body"])))
        elif seg["kind"] == "cookbook":
            cells.append(md_cell(cookbook_markdown(seg["body"])))
        elif seg["kind"] == "package":
            cells.append(md_cell(package_markdown(seg["body"])))
        elif seg["kind"] == "shell":
            cells.append(md_cell(shell_markdown(seg["body"])))
        elif seg["kind"] == "workbench":
            cells.append(md_cell(workbench_markdown(seg["body"])))
        elif seg["kind"] in {"code", "ref"}:
            if seg["name"] in seen:
                continue
            seen.add(seg["name"])
            lang = _lang_of(seg["name"])
            if lang in RUNNABLE:
                cells.append(md_cell(f"**`{seg['name']}`**"))
                cells.append(code_cell(runnable_source(seg["name"], seg["body"])))
            elif lang in DISPLAY or True:
                cells.append(md_cell(display_markdown(seg["name"], seg["body"])))
    cells.extend(glossary_cells("\n".join(all_md)))
    notebook = {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "pygments_lexer": "ipython3"},
        },
        "cells": cells,
    }
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(json.dumps(notebook, indent=1) + "\n")
    print(f"  {input_path} -> {output_path} ({len(cells)} cells)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} input.nw output.ipynb", file=sys.stderr)
        sys.exit(1)
    convert(sys.argv[1], sys.argv[2])
