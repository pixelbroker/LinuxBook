# Chapter structure

Noweb files in `noweb/` are the source. Each chapter is `chNN-slug.nw`
or `appendix-slug.nw`. `NN` is the chapter's number in the book. A
chapter kept in several files uses a letter per section file, as
`ch42a-architecture.nw` through `ch42f-hardware.nw` do; only the first
of those opens with `\chapter`.

A chapter opens with a task, then the mechanism, then a worked example.
Cookbook recipes are JSON chunks named `cookbook:...`. Quizzes are JSON
chunks named `quiz:...`. Both become sidebars in the PDF and widgets or
callouts in the notebook. Margin photographs use

```latex
\marginphoto{file.jpg}{Caption.}{Credit.}
```

The file lives in `images/photos/`. If it is missing, the PDF omits it.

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
