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

## Decisions made while building (Chapter 13)

Where the spec was silent, the first implementation chose the
following, and the author approved them. Change any of them here
first.

- A level can only be set when the level above it is set
  ("set a project first").
- Names are letters, digits, `.`, `_`, and `-`, with no leading dot,
  so they are safe as directory names and in the state file.
- The state file is `~/Status/.state`, plain `NAME=value` lines; each
  shell reads it with `eval "$(scrim.sh load sh)"` (or `csh`).
- At startup each shell prints where you are and today's last log line.
- The title bar is written by `scrim.sh title`, a child process: a
  script can write to the terminal, even though it cannot change the
  shell's variables.
- `scribeonf NAME` writes `<date>_HHMMSS_<NAME>.log` (no colons).
- `snapshot` saves to `<level>/snapshot_<date>_<time>_<dir>/`, the
  whole repository when run inside one, and logs a `MUTTER` line.
- `newscript NAME` puts the script at the project level, or at the
  deepest level with `newscript NAME here`.
- `plan N` is N days; `plan Nw` is N weeks.
- The report pairs each `BEGINTASK` with the next `ENDTASK` at the
  same level, across days; a chain runs from `OBSERVATION` to the next
  `CONCLUSION`.
- Not yet built: the pull/build/regression scripts, the agent
  commands, `.redact`/`.nolog`, and the aliases (`ftog`, `ffwg`,
  `shazam`, `shazamf`, `blam`), which belong in Chapters 2 and 4.
- Known sharp edge: `cat`-ing the day's log while the scribe records
  copies its lines into the log again. On a machine with TeX, the
  `context` function hides ConTeXt's `context` command in that shell.

## Working with agents

AI agents read and write the same record, and their entries are
always marked as theirs.

### Who wrote a line

Every line already names its author. `$SCRIM_AUTHOR` sets the author
field and defaults to `$USER`. An agent's commands run with
`SCRIM_AUTHOR=agent:NAME`, so a human line and an agent line can
never be confused:

    2026-12-16 10:11:40 -0800 wnewhall THEORY: "-O2 reorders the stores"
    2026-12-16 10:12:03 -0800 agent:claude OBSERVATION: "fails only with -O2"
    2026-12-16 10:12:30 -0800 agent:qwen RESULT: "volatile on flag fixes it"

Agents append and never edit past lines. Reports can show human lines,
agent lines, or both (`report --human`, `report --agent`).

### Saving and restoring an agent's context

Context is saved at the current scope, in an `agent/` folder at the
deepest level that is set, in whatever form the agent allows:

    .../$PURPOSE/$TASK/agent/
        NAME.transcript.md    the conversation as text, for any agent
        NAME.meta.json        which agent, which model, when, and sizes
        NAME.session          hosted agents: tool and session ID
        NAME.kv               llama.cpp: the saved KV cache

| Command | Does |
|---|---|
| `agentsave NAME` | Save the current agent's context here. |
| `agentload NAME` | Restore it. |
| `agentlist` | List saved contexts at this scope and above. |
| `agentshare NAME` | Bundle one for someone else, after redaction. |

`$SCRIM_AGENT` says which agent you are working with, and the commands
dispatch on it:

- **A hosted agent, such as Claude Code.** The model's state lives on
  the provider's servers and cannot be exported, so the saved context
  is the conversation: the session ID (reopened with `claude --resume
  ID`) and a copy of the transcript.
- **A local model on llama.cpp, such as Qwen.** The real KV cache,
  through `llama-server`'s slot save and restore: `kvsave NAME`,
  `kvload NAME`, `kvlist`, and `kvshare NAME`. A saved cache works
  only with the same model file, quantization, and llama.cpp version,
  so `NAME.meta.json` records them, `kvload` refuses a mismatch, and
  the transcript is always saved too, so the context can be rebuilt
  from text. Caches are large (hundreds of megabytes and up) and hold
  everything the model read; `kvshare` leaves the cache out unless
  asked.

Saves and loads are logged (`AGENTSAVE`, `AGENTLOAD`, `KVSAVE`,
`KVLOAD`), so the record shows when an agent's context was frozen and
thawed.

### Choices made in the agents chapter's lab

- `scrim.sh` takes the author from `$SCRIM_AUTHOR`, then `$USER`, then
  `id -un`.
- The lab's Python helper `scrimlog.py` follows the same logging rule
  (deepest level, line format, `SCRIM_AUTHOR`) and applies `.redact`.
- `.redact` files hold Python regular expressions, one per line; a
  match is replaced with `[REDACTED]`. The book ships a
  `default.redact`.
- The llama.cpp layer is `kv.py` (save, load, list, share) with shell
  functions `kvsave`, `kvload`, `kvlist`, and `kvshare`; `kvload`
  refuses when the saved metadata (model file and SHA-256,
  quantization, llama.cpp build) does not match the running server;
  `kvshare` leaves the cache out unless asked, and refuses the cache
  when the transcript needed redacting.

## What may be logged

What goes into a log is controlled by settings, not by trusting
whoever is typing, human or agent.

- `~/Status/.redact`: regular expressions for secrets. A match is
  replaced with `[REDACTED]` in every line written, so the record
  shows that something was removed. The book ships defaults for
  passwords on a command line, bearer tokens, API keys, GitHub and
  cloud-provider token shapes, and private-key blocks.
- `~/Status/.nolog`: commands whose sessions are not recorded at all,
  such as `ssh`, `sudo`, `passwd`, and `gpg`. The scribe pauses for
  them.
- A project, context, purpose, or task folder can hold its own
  `.redact` and `.nolog`, which add to the ones above it.
- The scribe captures raw terminal output, which cannot be filtered
  as it is written, so `scribeoff` runs the redaction over the
  session's file before it is closed.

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
