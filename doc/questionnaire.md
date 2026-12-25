# Questionnaire

Answers here become "From the workbench" boxes: first-person notes,
set apart from the main text, in the author's words. Rough notes are
enough. One line is enough. Skip anything that does not spark a
memory. Answer in any order, here or in chat, by number (for
example, "A3: ..." or "Ch3.2: ...").

Part A collects design decisions still open. Part B is per chapter.

---

## Part A. Open decisions

### scrimshell (see `doc/scrimshell.md`)

- **A1.** Root directory: `~/Status`, or something else?
- **A2.** The scribe writes to `$PROJECT/$CONTEXT/<date>.log`, one level
  above the comment logs in `$PROJECT/$CONTEXT/$PURPOSE/`. Intended?
- **A3.** When `scribeon` writes to `<date>.log` and `mutter` also writes
  a `<date>.log` one level down, is the scribe file the same kind of
  log or a separate transcript? Should it have a different suffix
  (for example `<date>.scribe.log`) so the two never get confused?
- **A4.** Date and time format in file names and lines: `2026-12-15`
  and `14:03:22` (local time), or something else? Time zone in the
  line?
- **A5.** Does `project` clear `$CONTEXT` and `$PURPOSE`, and does
  `context` clear `$PURPOSE`?
- **A6.** Should a new terminal start in the last project, context, and
  purpose you set, or start empty?
- **A7.** What happens when you `mutter` before setting a project:
  refuse with a message, or log to a default such as `misc`?
- **A8.** Did the originals record every command you typed, even with
  the scribe off (a hook that runs before each command)? Do you want
  that now?
- **A9.** What questions must the roll-up scripts answer? For example:
  hours per project per week; time from a `THEORY` to its
  `CONCLUSION`; the commands run between `BEGINTASK` and `ENDTASK`;
  "what was I doing the hour before this bug was fixed."
- **A10.** Were there other commands in the family besides `project`,
  `context`, `purpose`, `begintask`, `endtask`, `mutter`, `theory`,
  `observation`, `conclusion`, `scribeon`, `scribeonf`, `scribeoff`?
- **A11.** Any `purpose` words besides `repro` and `fastfail` that you
  used often? A list in the book would help a student start.
- **A12.** A story: a time the logs answered a question nothing else
  could.

### The aliases

- **A13.** Did `ftog` ignore case (`-i`), like `ffwg`?
- **A14.** `shazam A B` and `shazamf A B FILE`: were A and B regular
  expressions or plain text? Did `shazamf` keep a backup?
- **A15.** Any other aliases or functions you would want a student to
  have on day one?

### The book

- **A16.** Maxims (the short, memorable lines): set in the outer margin
  as an italic pull quote with a thin rule above, or as a centered
  italic line inside the text column?
- **A17.** The noweb style starts a new page rather than split a code
  chunk, which leaves blank space. Allow chunks to split across
  pages? (About 15 to 20 percent fewer pages, nothing cut.)
- **A18.** Should the workbench boxes carry your name, initials, or no
  signature?

---

## Part B. Per chapter

### Ch0. Overview
- **Ch0.1** When did you first sit at a Unix or Linux prompt, on what
  machine, and why?
- **Ch0.2** What do you wish someone had told you in your first week?

### Ch1. Installing Linux and getting started
- **Ch1.1** Your own first install: what, on what, and what went wrong.
- **Ch1.2** Have you ever wiped something you meant to keep? What
  habit came out of it?
- **Ch1.3** Your current setup: distribution, desktop, and why.

### Ch2. Files, directories, shells, processes, and daemons
- **Ch2.1** Which shell do you use day to day, and what made you pick it?
- **Ch2.2** A time a full disk, a runaway process, or a stuck daemon
  bit you.
- **Ch2.3** Your dotfiles: do you keep them in Git, and how did that
  start?

### Ch3. Version control with Git
- **Ch3.1** A time version control saved you, or a time its absence
  hurt.
- **Ch3.2** Your branching habit, and your commit-message habit.
- **Ch3.3** A Git command you use that the chapter does not teach.
- **Ch3.4** Version control before Git that you used (CVS, Subversion,
  Perforce, ...), and what it taught you.

### Ch4. Text
- **Ch4.1** vi or Emacs, and how you landed there.
- **Ch4.2** The `grep`, `sed`, or `awk` one-liner you are proudest of.
- **Ch4.3** A time a regular expression did something you did not
  expect.

### Ch5–Ch9. Spreadsheets, databases, word processing, TeX, presentations
- **Ch5.1** A spreadsheet you built that people relied on, or one that
  went wrong.
- **Ch6.1** A database you designed, and the mistake you would not make
  again.
- **Ch8.1** Why you write in LaTeX and noweb; what got you started.
- **Ch9.1** Your rules for a technical talk: slides, length, demos.

### Ch10–Ch11. Graphics applications, network applications
- **Ch10.1** A diagram or plot that changed someone's mind.
- **Ch11.1** Your first time logging in to another machine over a
  network; and an `ssh` or `rsync` habit you rely on.

### Ch12. Shell scripting
- **Ch12.1** The first script you wrote that saved real time.
- **Ch12.2** A script that did damage, and what you changed after.

### Ch13. Project: scrimshell
- **Ch13.1** Where scrimshell came from: what problem made you write it.
  (Partly answered: decades of composing and communicating status.)
- **Ch13.2** What a typical day's log looked like, and which command you
  typed most.

### Ch14. ANSI C and C++20
- **Ch14.1** The first C program you remember writing, and on what.
- **Ch14.2** The worst memory bug you have chased.
- **Ch14.3** Which parts of modern C++ you actually use, and which you
  avoid.

### Ch15–Ch16. Python, Scripting with spreadsheets
- **Ch15.1** When Python became your go-to, and for what.
- **Ch16.1** A time a spreadsheet had to be generated or read by a
  program.

### Ch17–Ch18. HTML and JavaScript, other languages
- **Ch17.1** Your first web page.
- **Ch18.1** The most unusual language you have used for real work, and
  why it was the right one.

### Ch19–Ch22. Data science, notes, web apps, mathematics
- **Ch19.1** A number in a report that turned out to be wrong, and how
  you caught it.
- **Ch20.1** How you keep notes, and what you have stopped doing.
- **Ch21.1** A web application you built or ran.
- **Ch22.1** A time the mathematics made the program simple.

### Ch23–Ch28. Build tools, IDEs, debugging, testing, literate programming, algorithms
- **Ch23.1** A build that took too long, and what fixed it.
- **Ch24.1** Your editor setup today.
- **Ch25.1** The hardest bug you have found; how long; what found it.
- **Ch25.2** How `theory`, `observation`, and `conclusion` fit into
  your debugging.
- **Ch26.1** A test that caught something important, or a missing test
  that cost you.
- **Ch27.1** How you came to literate programming, and what it has done
  for your work.
- **Ch28.1** A time choosing the right data structure was the whole
  answer.

### Ch29–Ch30. GUI toolkits, desktops
- **Ch29.1** A GUI you built, and in what toolkit.
- **Ch30.1** GNOME, KDE, or something else, and why.

### Ch31–Ch40. Projects, graphics, agents
- **Ch34.1** The first time you put a pixel on a screen from your own
  code.
- **Ch35.1** A game you wrote, or one you wish you had.
- **Ch37.1** Ray tracing, rasterizing, and the GPU work you did: what a
  student should understand early.
- **Ch39.1** How you use AI assistants in your own work now, and where
  you do not trust them.
- **Ch39.2** A time an assistant was confidently wrong.

### Ch41–Ch44. Inside the machine
- **Ch41.1** What working on processors and GPUs taught you that
  programmers usually do not know.
- **Ch43.1** A floating-point bug you have seen in real code.
- **Ch44.1** Your experience with hardware description languages or
  hardware teams.

### Ch45–Ch49. Careers
- **Ch45.1** A code review that changed how you work.
- **Ch46.1** What you studied, and what you would study now at 15.
- **Ch47.1** Individual contributor, lead, manager: which you have been,
  and what surprised you about each.
- **Ch48.1** Large company or startup: what you learned from each.
- **Ch49.1** The best advice you got early, and the advice you would
  give.
- **Ch49.2** A first job or internship story.

### Appendices
- **App.1** Your backup routine, and a restore that worked or did not.
- **App.2** A package or dependency problem that cost you a day.
