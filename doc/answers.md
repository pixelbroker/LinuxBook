# The author's answers

The author's answers to `doc/questionnaire.md`, kept as he gave them,
in chat or in writing, with the date. Workbench boxes and the
chapters' personal material come from here and nowhere else. Quote or
lightly tidy; do not add facts.

## Ch8.1 Your rules for a technical talk (2026-12-16)

0) Compose your slides the week before your presentation and run them
by your team. Send out your final slides to the people you are
presenting to at least one day before you are presenting.

1) Use the notes feature so you know what to say on each slide,
instead of reading the slides to the audience.

2) Pictures, charts, and diagrams are better than words, which are
better than code or math.

3) Tell them what you are going to tell them, then tell them, then
tell them what you told them. The "tell them what you're going to
tell them" slide should be a brief agenda, which includes time for
questions at the end and setting the agenda for the next meeting.

4) The presentation should be about communicating specific ideas or
messages. Put details on backup slides.

5) When presenting, it's okay to answer questions as they occur if
(a) the questions are brief and (b) the answers are brief. Don't
derail your meeting by answering long questions, questions answered
by subsequent slides, or questions with long answers or which require
backup slides. Those should be deferred to the appropriate slide, the
question section at the end, or a follow-up meeting, so that your
presentation stays on message.

## Ch20 Notes: what the chapter should say (2026-12-17)

In the author's words: the notes chapter should talk about using
cross-platform notes to stay on top of the multitude of different
streams of information; the practical value of keeping a lightweight
diary so you know when you did what; notes as the place where you set
your priorities and track completed tasks; the utility of budgeting
time to read from streams, put to-dos in notes, and spend the bulk of
your day doing planned work rather than reacting to streams as they
come in; and capturing important takeaways from meetings in notes even
if AI transcription captures things verbatim. "Notes are the place
where we wrest control of our own executive function."

Added the same day: keep tabs for specific meetings, especially
recurring one-on-ones and specific team meetings.

## Ch24 IDEs: what the chapter should say (2026-12-17)

In the author's words: "the importance of supporting and regressing
command-line (and other IDE, if required) builds", and customization
("emacs or vi key bindings for those that require them").

Ch24.1, a time an IDE build and the real build disagreed (2026-12-17),
in the author's words: at one company, in its early years, the company
relied on a specific version of Visual C++ from the 1990s, which had
imprinted into the directed tests assumptions about floating-point
settings. When the company got bigger it migrated to builds on UNIX and
Linux machines, and the tests started failing. They could not replicate
the esoteric settings from Visual Studio in GCC, so they moved to a
flow where they generated traces in Windows. "It's not super exciting
or helpful but it's what comes to mind." (Use in Chapter 24, with a
pointer from the floating-point chapter.)

## scrimshell (Part A), 2026-12-15

Recorded in `doc/scrimshell.md`. In the author's words: "The amount of
time spent composing and communicating status over the decades of my
career motivated this idea. Keeping track of what happened when is just
good practice. Making it effortless is worthwhile. The story about
where the logs came in handy isn't a happy one. It just made it clear
which data had been corrupted by an incorrect assumption/configuration."

The originals were left behind at NVIDIA; the book's versions are
reconstructions.

Aliases, in his words: ftog was find piped to grep, printing the
matching lines, ignoring case; ffwg (find files with grep) listed just
the files that matched (`grep -sli`). shazam and shazamf "worked with
regular expressions which (if you know what you're doing) can be plain
text, too. In practice it was 90% plain text." He used a package that
replaces a fatal `rm` with a trash-can `rm`, and an alias `blam` for
`/bin/rm -r <path>`.
