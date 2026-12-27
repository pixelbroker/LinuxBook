# LinuxBook — notes for Claude

"A Young Person's Guide To Development In Linux": a literate-programming
book (noweb → kaobook PDF, lab files, Jupyter notebooks) for a
high-school sophomore who has just installed Linux. The author is
William P. Newhall, Jr. (initials WPN), Digital Antiquities, LLC.

## Where things are

- Working copy: `~/playpen/LinuxBook`. GitHub: `pixelbroker/LinuxBook`
  (public), pushed over HTTPS.
- `/Volumes/MicroSD/ThingADay/LinuxBook` is a backup on a card that
  sometimes unmounts. Never edit it; after pushing, bring it up to date
  with `git pull --ff-only` if `/Volumes/MicroSD` is mounted.
- Sibling repos: `~/playpen/nnw` (public, `pixelbroker/nnw`) and
  `~/playpen/GameTheoryBook` (private, "Hidden State", same tooling).

## Build and test

- `make` builds the PDF, labs, and notebooks; `make slides` the decks;
  `make check-weave` compares `noweave` with `tools/nnw.py`.
- `tools/nnw.py` is a copy of `~/playpen/nnw/nnw.py`. Change nnw in its
  own repo, run its tests, then copy the file here. Never edit the copy.
- Shared tools (`tools/postprocess_tex.py`, `tools/nw2nb.py`, `main.tex`
  macros) are improved here first, then copied to GameTheoryBook.
- Linux tests: `tools/linux-test/run.sh CMD` runs CMD in a Debian
  container (bash 5, zsh, tcsh, util-linux `script`, GNU coreutils) with
  the repo at `/book` and a home that exists only in the container.
  Linux is the target; the Mac's bash, `date`, `sed`, and `script` differ.
- Never put the author's email address, name, or any personal detail in
  a network request (User-Agent headers, API keys, query strings) or in
  code that does. Identify programs as the book does, e.g.
  `LinuxBook-shelf/1.0 (+https://github.com/pixelbroker/LinuxBook)`.
- Never touch the real home directory in tests: no `~/Status`,
  `~/.plan`, or dotfiles. On the Mac use `HOME=/private/tmp/fakehome`.

## Conventions

Read `CHAPTER-STRUCTURE.md`. In short:

- `noweb/chNN-slug.nw`, where NN is the printed chapter number. When
  chapters move, rename the files, replace the stems everywhere
  (`labs/`, `notebooks/` paths), update `\presentationlink{N}` and the
  `beamer:chNN` chunk in each moved file, and rewrite the `\input` list
  in `main.tex`. Use `\ref{ch:...}`, never a hard-coded chapter number.
- Sidebars are JSON chunks: `quiz:`, `cookbook:`, `package:`, `shell:`,
  `workbench:`. A Python library or a tool gets one install sidebar, at
  its first use.
- Every `py:`/`bash:` chunk must run as printed, and the prose must
  match its output.
- Third-party datasets are never committed, not even small extracts.
  A lab downloads them with a script that checks SHA-256 sums, writes
  into the (git-ignored) lab folder, and the book tells the reader to
  run it; code that needs the data stops with a clear message if it is
  missing. Example: `fetch_lahman.py` in the data-science chapter.
  Checksums are for fixed releases. Answers from a live API (such as
  Open Library's records, which volunteers edit) cannot be pinned by a
  checksum; the fetch script checks what the answer says instead, and
  tests use made-up records passed in place of the network call.

## Licensing

Code is MIT (`LICENSES/MIT.txt`); the text is all rights reserved,
because the author may sell his edition and license later editions to
a publisher. Never add an open license to the text without asking.
Third-party files keep their own terms (`LICENSE`, `NOTICE`,
`images/photos/CREDITS.md`).

## Writing

Read `WRITING.md`, the book's writing guide, before writing or
revising any chapter. In short:

- Second person to the reader. Define a term before using it, show what
  each command prints, and say what success looks like.
- A maxim is set apart with `\maxim{...}` (centered italic, one source
  line). It must make sense on its own, it follows the explanation it
  sums up, and a section has at most about one. A clever line never
  stands in for an explanation.
- `workbench:` boxes are the author in the first person, signed WPN.
  They contain only the author's own words and facts, recorded in
  `doc/answers.md` (add each new answer there, dated, as he gives it);
  never invent them.

## scrimshell

The author's work-logging toolkit, reconstructed (the originals stayed
with a previous employer). `doc/scrimshell.md` is the authoritative
spec, including the author's approved decisions; read it before
changing scrimshell code. Chapter 12 teaches shell scripting; Chapter 13,
"Project: scrimshell", builds all of it: the levels, logging, scribe,
snapshot, newscript, report, and plan; `.redact`/`.nolog` (shared
`redact.py`, which Chapter 39's `scrimlog.py` imports); the tree steps
`pulltree`/`buildtree`/`testtree`; the agent commands
(`agentsave`, `agentload`, `agentlist`, `agentshare`, in `agent.py`:
Claude Code sessions, or llama.cpp through Chapter 39's `kv.py`); and
an optional aliases block (`SCRIM_ALIASES=1`) that includes Chapter 2's
`ftog`/`ffwg` and Chapter 4's `shazam`/`shazamf` chunks, with `rm` to
the trash and `blam`. The author approved the choices made for these on
2026-12-26 ("Choices made while building the agent commands and
redaction" in the spec). Tests use made-up Claude Code transcripts in
a fake home, never the real `~/.claude` or the `claude` CLI.

## Open work

- Questionnaire Part B (`doc/questionnaire.md`): go through it in
  chapter order, a few chapters at a time, when the author asks.
- The writing pass is done for every chapter and appendix (finished
  2026-12-21). Chapters hold `% WORKBENCH:` comments where an author
  story would fit; fill them from new answers as he gives them.
  Ch49's opinions are all confirmed by the author (2026-12-21/22).
- The agents chapter: LLM basics, prompt injection, academic integrity,
  age limits on hosted tools, a tutor that calls a local model, and the
  saved-context lab with llama.cpp.
