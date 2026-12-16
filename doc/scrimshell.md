# scrimshell

A small set of shell commands that keep time spent at the command line
from vanishing. You say what you are working on, the commands stamp
what you think and do into dated logs, and scripts roll those logs up
afterwards: where the time went, and what led to what.

This is a reconstruction. The author used the originals for years and
had to leave them behind with a previous employer, so the book
rewrites them from scratch. Items marked **(open)** are still to be
decided; see `doc/questionnaire.md`.

## Where you are

Three levels, each a directory, made if it is not there.

| Command | Sets | Makes | Meaning |
|---|---|---|---|
| `project NAME` | `$PROJECT` | `$ROOT/$PROJECT` | The project. |
| `context NAME` | `$CONTEXT` | `$ROOT/$PROJECT/$CONTEXT` | A feature, a bug, or a specific task. |
| `purpose WORD` | `$PURPOSE` | `$ROOT/$PROJECT/$CONTEXT/$PURPOSE` | A one-word subcontext: `repro` (reproduce a bug), `fastfail` (narrow the scope until the bug appears quickly), and so on. |

`$ROOT` is `~/Status` **(open)**.

These must change the current shell's variables, so in bash and zsh
they are shell functions and in tcsh they are aliases. A script cannot
do it: it runs in a child process.

## Saying what happened

Each command appends one line to the day's log in the current
directory level, `$ROOT/$PROJECT/$CONTEXT/$PURPOSE/<date>.log`. A new
file is started by the first event of each day.

A line is the date and time, the user name, the tag, and the comment:

    2026-12-15 14:03:22 wnewhall MUTTER: "rebuilt the PDF, 541 pages"

| Command | Tag |
|---|---|
| `begintask COMMENT` | `BEGINTASK` |
| `endtask COMMENT` | `ENDTASK` |
| `mutter COMMENT` | `MUTTER` |
| `theory COMMENT` | `THEORY` |
| `observation COMMENT` | `OBSERVATION` |
| `conclusion COMMENT` | `CONCLUSION` |

## Recording a session

| Command | Writes to |
|---|---|
| `scribeon` | `$ROOT/$PROJECT/$CONTEXT/<date>.log` |
| `scribeonf NAME` | `$ROOT/$PROJECT/$CONTEXT/<date>_<time>_<NAME>.log` |
| `scribeoff` | stops recording |

The scribe records each shell command and its output. Note that the
scribe's files sit at the `$CONTEXT` level while the comment logs sit
at the `$PURPOSE` level **(open: confirm)**.

## Rolling up

Scripts that read the logs and answer: how much time went to each
project, context, and purpose, over a day or a week; and a merged
timeline, so a `THEORY` can be followed to its `OBSERVATION` and
`CONCLUSION`. **(open: which questions the reports must answer)**

## Shells

bash, zsh, and tcsh. The logging itself is one shared script; each
shell gets a thin layer for what a script cannot do: setting the
current shell's variables, and any hook that runs before each command.
