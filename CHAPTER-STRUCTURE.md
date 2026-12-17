# Chapter structure

Noweb files in `noweb/` are the source. Each chapter is `chNN-slug.nw`
or `appendix-slug.nw`. `NN` is the chapter's number in the book. Each
file opens with one `\chapter`, and a chapter is one file.

A chapter opens with a task, then the mechanism, then a worked example.
Cookbook recipes are JSON chunks named `cookbook:...`. Quizzes are JSON
chunks named `quiz:...`. Both become sidebars in the PDF and widgets or
callouts in the notebook. Margin photographs use

```latex
\marginphoto{file.jpg}{Caption.}{Credit.}
```

The file lives in `images/photos/`. If it is missing, the PDF omits it.

Shell sidebars are JSON chunks named `shell:...`. One explains a shell
feature (`set -eu`, `$(...)`, `2>&1`, `sudo`, how to run a script)
right after the first chunk the reader runs that uses it, before the
chapter that teaches it properly. Explain each feature once; later
chapters say "as in Chapter 1" instead of repeating the box.

```
<<shell:set-eu>>=
{
  "title": "set -eu",
  "body": "Two to five plain sentences. Put `code` in backquotes.",
  "example": "an optional one-line command to try",
  "see": ["ch:shell"]
}
@
```

The PDF box is titled "Shell: <title>". Backquoted spans in `body` and
the whole `example` are set in typewriter. `see` lists chapter labels;
the PDF prints "More in Chapter~\ref{ch:shell}." and the notebook
prints the chapter's title, so do not write `\ref` in the JSON. Use
`ch:files` for pipes, redirection, globs, processes, and permissions,
and `ch:shell` for scripting.

Code chunks are named by what should happen to them:

| Prefix | Notebook |
|---|---|
| `py:`, `bash:`, `zsh:`, `tcsh:`, `c:`, `cpp:`, `sql:`, `js:` | run |
| `cfrag:`, `pyfrag:`, `html:`, `make:`, `text:`, and the other `*frag:` names | show |
| `project:labs/.../file` | tangle to that path; omit from the PDF |
| `beamer:chNN` | slides only |

A project file may include another chunk. In code, `@<<` is a literal
`<<`. A line that is only `@` ends a chunk.

Every chapter's lab has `projects/complete/` and `projects/started/`.
The started copy builds, and leaves a `TODO` where the chapter's point is.

`make` weaves the PDF, tangles the labs, and writes `notebooks/*.ipynb`.

## Maxims and the workbench

A maxim is a short line worth remembering: `\maxim{...}`, on one line
of the source, set as a centered italic line. It must make sense on
its own, it follows the explanation it sums up and never replaces it,
and a section has at most about one.

`workbench:` chunks are the author in the first person, set apart
from the main text, which speaks to the reader as "you". They become
"From the workbench" boxes signed with the author's initials:

```
<<workbench:status-logs>>=
{
  "title": "why I log",
  "body": "First paragraph.\n\nSecond paragraph, with `code`."
}
@
```

Workbench notes come from the author's answers, recorded in
`doc/answers.md` (questions in `doc/questionnaire.md`); do not invent
them.
