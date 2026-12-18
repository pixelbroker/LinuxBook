# The author's answers

The author's answers to `doc/questionnaire.md`, kept as he gave them,
in chat or in writing, with the date. Workbench boxes and the
chapters' personal material come from here and nowhere else. Quote or
lightly tidy; do not add facts.

## Ch9.1 Your rules for a technical talk (2026-12-16)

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

## Ch47 Roles (2026-12-17)

In the author's words: "I made it clear in my career that I didn't
want to be a manager. I stayed on the individual contributor who
graduated to a lead role. Individual contributor is appealing when the
work is interesting (which it was). I found transitioning to lead to be
difficult at first because I had spent so much time as an individual
contributor able to maintain a very narrow focus in the weeds. A lead
needs to be looking across the team and far ahead, more concerned about
heading off potential issues before they become problems and focus
more on tracking spreadsheets and schedules. The most rewarding role I
had as a lead was shepherding a project from research to production
because it was such a learning experience and so rewarding. When you
are a lead you have more responsibility than an individual contributor
and none of the power of a manager, but it's a practical necessity in
highly competitive organizations to grow along the tracks they provide
you. I particularly enjoyed the job of mentoring interns as an
individual contributor. If I was entering the workforce today I would
be more open to managing than I was at the outset of my career. The
rise of agentic AI has turned programmers into architects, leads into
managers, and managers into directors. You need to be more flexible in
such times."

Ch47.3, what a good one-on-one looks like (2026-12-17), in the
author's words: "A good one on one should try to minimize surprise and
astonishment on both sides of the table. The moment something seems
like it might not go according to plan that should be communicated
ahead of the meeting and put on the agenda. A good one on one should
address the measurable metrics (progress, quality of work), clear
communication of motivations and questions of concern, and concern for
health/well being/career development. Plenty of intellectual honesty
without emotional intensity, especially from the top down."

## AI chapter: what it should cover (2026-12-17)

In the author's words: the AI chapter "should cover plenty of history
including the dead ends. Cover the AI boom and bust and winter of the
1980s. The resurgence in the 2010s. Why did AI fail in the 1980s and
succeed in the 2010s? Explain what a neural net is, the architecture of
a transformer. Somewhere on GitHub there are examples where people
implement training and inference in simple C code without the giant
Python stack. Those would be good to incorporate into labs."

## Ch18 Other programming languages (2026-12-17)

The author wants funny quotes about the languages, for example "Java
has the conciseness of C++ and the speed of Lisp." (Verify each quote's
source and attribute it, or label it as folklore; the well-known form
of this one is "the elegant simplicity of C++ and the blazing speed of
Smalltalk", usually credited to Jan Steinman.)

A story, in the author's words: "In industry we noticed when the
wavefront of Java reached our shores. New college graduate applicants
didn't understand pointers and didn't understand how algorithms worked.
For all they knew, gnomes were working magic inside the CPU."

## Ch19 Data science (2026-12-17)

The author: the data science chapter "should probably cover pandas and
SciPy (at least in labs) and at least gesture at math and statistics
prerequisites."

Also: data science "might benefit from a real 'moneyball' analysis of
real data from the Oakland A's."

## Ch38 AI: why the 2010s took off, a GPU perspective (2026-12-18)

In the author's words: "For many decades microprocessors had delivered
steady, predictable gains in capability and performance due to Moore's
Law and Dennard Scaling, but by the end of the first decade of the
2000s the performance increases we had grown accustomed to seeing
every 12-18 months were coming fewer and far between. While many had
seen this coming (most notably, Ray Kurzweil in his 1999 book "The Age
of Spiritual Machines: When Computers Exceed Human Intelligence")
NVIDIA made very significant, costly, and disruptive investments in
adapting its application-specific graphics processors to
general-purpose parallel processors starting with the NV50 Tesla
architecture, the CUDA software layer, and engagement with the C++
standards committee which made GPUs the natural place for
performance-intensive programming to gravitate to. By 2008 NVIDIA chips
started showing up in the Top-100 supercomputer list and by 2020 NVIDIA
GPU designs powered 75%-80% of the world's fastest computers. I think
the most significant difference between GPUs and other parallel
processing architectures was that GPUs had a much lower barrier to
entry. A graduate student could research parallel algorithms on their
laptop and observe 100x speed-ups, and (very importantly) could iterate
faster at substantially lower cost than the traditional model of
paying for time on a large supercomputer. It was within this context
that it was possible for graduate students Alex Krizhevsky and Ilya
Sutskever and their Ph.D. advisor Geoffrey Hinton to build AlexNet and
deploy it onto two NVIDIA consumer graphics cards and completely
disrupt the 2012 ImageNet competition by cutting the error rate in half
as opposed to the +3% to 4% improvements seen in prior years."

(Adjusted in the book at the author's request, 2026-12-18: "cutting
the error rate nearly in half" — AlexNet's 15.3% top-5 error against
the runner-up's 26.2% — and "by 2020 NVIDIA GPU designs powered most of
the accelerated supercomputers on that list" instead of "75%-80% of the
world's fastest computers".)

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
