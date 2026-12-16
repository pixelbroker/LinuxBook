# scrimshell

A small set of shell commands that keep time spent at the command line
from vanishing. You say what you are working on, the commands stamp
what you think and do into dated logs, and scripts roll those logs up
afterwards: where the time went, and what led to what.

The motive, in the author's words: decades of time spent composing
and communicating status. Keeping track of what happened when is just
good practice; making it effortless is worthwhile.

This is a reconstruction. The author used the originals for years and
had to leave them behind with a previous employer, so the book
rewrites them from scratch, from the decisions recorded here and in
`doc/questionnaire.md`.

## Where you are

Four levels, each a directory under `~/Status`, made if it is not
there.

| Command | Sets | Directory | Meaning |
|---|---|---|---|
| `project NAME` | `$PROJECT` | `~/Status/$PROJECT` | The project. |
| `context NAME` | `$CONTEXT` | `.../$PROJECT/$CONTEXT` | A feature, a bug, or a specific task. |
| `purpose WORD` | `$PURPOSE` | `.../$CONTEXT/$PURPOSE` | A one-word subcontext. |
| `task NAME` | `$TASK` | `.../$PURPOSE/$TASK` | One piece of work inside the purpose. |

Purpose words the author used: `repro` (reproduce a bug), `fastfail`
(narrow the scope until the bug appears quickly), `schedule`, `spec`,
`testplan`, `verif`, `code`, `debug`, `regression`.

Setting a level also updates the terminal's title bar to
`$PROJECT $CONTEXT $PURPOSE $TASK` (an xterm escape sequence), so every
window says what it is for.

Setting a level clears the levels below it, as the original aliases
did, so notes about one bug's `repro` never land under another.

These must change the current shell's variables, so in bash and zsh
they are shell functions and in tcsh they are aliases. A script cannot
do it: it runs in a child process.

`whereami` prints the four levels.

## Saying what happened

Each command appends one line to the day's log at the deepest level
that is set: `.../$TASK/<date>.log` if `$TASK` is set, otherwise
`.../$PURPOSE/<date>.log`, otherwise `.../$CONTEXT/<date>.log`,
otherwise `.../$PROJECT/<date>.log`. With no project set, the command
prints an error and writes nothing. A new file is started by the first
event of each day.

A line is the local date and time with its UTC offset, the user name,
the tag, and the comment:

    2026-12-15 14:03:22 -0800 wnewhall MUTTER: "rebuilt the PDF, 541 pages"

| Command | Tag |
|---|---|
| `begintask COMMENT` | `BEGINTASK` |
| `endtask COMMENT` | `ENDTASK` |
| `mutter COMMENT` | `MUTTER` |
| `observation COMMENT` | `OBSERVATION` |
| `theory COMMENT` | `THEORY` |
| `experiment COMMENT` | `EXPERIMENT` |
| `result COMMENT` | `RESULT` |
| `conclusion COMMENT` | `CONCLUSION` |

The last five follow the scientific method: observation, theory,
experiment, result, conclusion.

## Recording a session

| Command | Writes to |
|---|---|
| `scribeon` | `<level>/${LOGPREFIX}<date>.log` |
| `scribeonf NAME` | `<level>/${LOGPREFIX}<date>_<time>_<NAME>.log` |
| `scribeoff` | stops recording |

`<level>` is the deepest level set, as above. `$LOGPREFIX` is optional.
When it is unset, the scribe writes into `<date>.log`, the same file
the comments go to, on purpose: the day's log reads as one narrative,
each command followed by its output, with the comments between. That
is better than a file per `ls` or `cd`. `scribeonf` is for the session
worth its own file.

## A new terminal

Environment variables pass from a shell to the programs it starts,
but a new terminal window is not started by your shell: it starts a
fresh one. So the setters also write the current levels to a state
file, and the shell's startup file (`.bashrc`, `.zshrc`, `.cshrc`)
reads it and checks the day's log.

## Working in a context

- `snapshot`: save a copy of a directory tree, or, in a Git
  repository, its diff and untracked files, into the current level.
- Scripts that pull, build, or run regressions on a source tree for a
  stated reason, and leave symbolic links to the tree and its results
  in the current level.
- `newscript NAME`: create a script at the scope that makes sense, for
  example `~/Status/$PROJECT/scripts/NAME.sh`, making the `scripts`
  directory if needed.

## Rolling up

- Where the time went: by project, context, purpose, and task, over a
  day or a week.
- What led to what: observation, theory, experiment, result,
  conclusion, with the time between steps.
- `plan N`: write a summary of the last N days or weeks to `~/.plan`,
  the file `finger` shows to other users.

## Shells

bash, zsh, and tcsh. The logging itself is one shared script; each
shell gets a thin layer for what a script cannot do: setting the
current shell's variables, the title bar, and reading the state file
at startup.

## The related aliases

| Alias | Does |
|---|---|
| `ftog PATTERN` | Find files under `.` and print every matching line, ignoring case: `find . -type f -exec grep -sHni -- PATTERN {} +` |
| `ffwg PATTERN` | Find files with a match; print only their names, ignoring case: `find . -type f -exec grep -sli -- PATTERN {} +` |
| `shazam A B` | Filter: replace every match of the regular expression A with B (`sed "s|A|B|g"`). |
| `shazamf A B FILE` | The same, edited in place. |
| `rm` | Aliased to a trash command, so a deleted file can be restored. |
| `blam PATH...` | Really delete: `/bin/rm -r PATH...`. The full path skips the `rm` alias. |

In practice A was plain text nine times in ten, which a regular
expression also is, as long as it holds no special characters.

The book takes the middle path on `rm`. The author aliases it to the
trash, and says so in a workbench box; the book also warns that on any
machine without the alias, `rm` really deletes, so "rm is safe" is a
habit that only holds at home. `blam` is the deliberate delete. In the
book it is a function rather than an alias, so it can refuse an empty
argument list before it calls `/bin/rm`. That is its only guard; GNU
`rm` already refuses `/` by default (`--preserve-root`).

## A story for the book

The logs once made clear which data had been corrupted by an
incorrect assumption or configuration. Not a happy story, but the
point: the record showed exactly when the wrong setting went in, and
so which results to throw away.
