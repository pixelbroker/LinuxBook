# The author's answers

The author's answers to `doc/questionnaire.md`, kept as he gave them,
in chat or in writing, with the date. Workbench boxes and the
chapters' personal material come from here and nowhere else. Quote or
lightly tidy; do not add facts.

## Ch0, Ch1, Ch2 (Part B), 2026-12-20

Ch0.1, first Unix-like prompt, in the author's words: "My first
encounter with anything UNIX-like was NeXTSTEP running on a single
solitary NeXTcube in a back room at the American University Computer
Center. This machine included an optical disk drive, DSP hardware, a
greyscale display, and software for computer music (Csound) and
computer graphics (Display PostScript and RenderMan). This machine also
was my first exposure to the internet (using FTP, Gopher, and WAIS).
The Math and Computer Science departments had a handful of Sun
SPARCstation 1 machines running X Windows on black and white monitors,
which were also in short supply. You usually needed to wait for an hour
to get an hour on these machines. The NeXTcube had cost the university
around $9000, and the SPARC 1 machines had probably set the university
back $10000 plus more for software licenses."

Ch1.1, first Linux install: "I will never forget the day I first saw
Linux. It was in the Computer Science and Information Systems PC and
Macintosh lab. One of the system administrators was installing
Slackware on a disused 80386 or 80486 machine from floppies. I was
watching the list of software components being installed (X Windows,
C compiler, Fortran compiler, Common Lisp interpreter...) and tallying
up the cost of this software in my head if it had come from Sun,
Digital, or Silicon Graphics. I went and bought a pack of 3.5"
floppies, downloaded and wrote the Slackware disk images, and ran home
to install Slackware on my 386. Having suffered through 64K memory
addressing limitations in DOS, and the slings and arrows of waiting in
long lines to write graphics code on black and white SPARC machines,
seeing X Windows come up in glorious 24-bit color on my Tseng Labs
graphics card and ViewSonic monitor was a dream come true."

Ch1.3, current setup: "Over the years I've run Slackware, Red Hat,
NeXTSTEP for Intel, SuSE, Debian, and Ubuntu distributions, and macOS.
Today I run a variety of different operating systems on a variety of
different machines. My daily driver is a MacBook Pro running Windows
and Linux via emulation, and a set of desktop machines with beefy
NVIDIA GPUs dual booting Ubuntu LTS and Windows."

Ch2.1, shells: "For many years I alternated between bash and tcsh, but
today I mostly use zsh, Oh My Zsh, and bash."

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

## Ch48 Companies, startups, and equity (2026-12-20)

In the author's words, by question number:

1. "I have worked for both startups and big companies. Startups
(especially early startups) often require employees to do things
outside of their comfort zone/experience/job description -- I had to
build PCs, learn how to configure a tunneling virtual private network
and manage the firewall as well as the more-expected writing of
simulator code and testbenches. While big companies tend to use
industry standard tools and methodologies, startups by their nature
try new unproven technologies or use unorthodox approaches to older
technologies in hopes of finding a competitive edge (see Paul Graham's
essay "Beating the Averages" about using Lisp in a startup setting).
Established companies will teach new college graduates best practices,
how their various tools and flows work, and the systems for reporting
status and fixing bugs. Startups will expect new college graduates to
help develop those tools, flows, and methodologies sometimes from
scratch."

3. "I think the very early stage is intimidating for new college
graduates because generally the work is too greenfield and there are
too many arguments about what is going to be done and how it's going to
be done which require more experience than most new college graduates
have. The growing stage is far better because what is being done and
how it's being done is much clearer, but there are still opportunities
to stake a claim to an important part of the company's early DNA. The
later stage is generally only a good idea when the startup has
demonstrated a clear path to a successful exit, but the kind of
opportunities afforded by such companies to new college graduates
isn't as substantive as early or growing phase."

4. "The conventional wisdom is to sell equity as soon as you can and
diversify. I didn't do that and it paid off handsomely. I held onto
stock until I had to buy a house."

5. "The way options were handled at the beginning of my career
predate RSUs. RSUs got rid of a lot of risks associated with
exercising-and-holding traditional stock options. Lots of people got
hurt by exercising and holding stock in the 1990s."

7. "I would tell them that they should figure out what their expenses
will be and negotiate for a salary and equity package which is
practical given the cost of living. The odds that the company will
fail are much greater than it will succeed, and if it succeeds the
value of the equity should be substantive. Salary is harder to
negotiate after you are hired, whereas it has been my experience that
you can get more equity after you get hired."

8. "Things to avoid: startups which don't have a clear customer or a
substantive product development plan, and avoid established companies
if they aren't leading or growing."

10. "Don't glamorize startups and don't make just any job in tech seem
like the right play. Go for the hard problems and lucrative markets.
When 3dfx folded at the end of the last century, a lot of my
colleagues were contemplating joining networking startups because at
this time Cisco was rapidly growing via acquisitions. Jensen Huang
recruited a bunch of us and made a pitch for joining NVIDIA by saying
(I'm paraphrasing from memory here) 'networks, by their nature, are
bound by the constraints of the interface. If you make a gigabit router
there's no points for making a one point two gigabit router. All you
can compete on is cost. Real time graphics is a performance intensive
problem, with plenty of runway for further improvements, and plenty of
opportunities to distinguish your architecture from others.'"

(Questions 2, 6, and 9 not answered.)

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

## Ch49 Choosing your path: a corollary to leaving (2026-12-21)

The author confirmed that you should leave a company when the work
leaves the leading edge, and added a corollary, in his words: "Many of
the most successful companies originally set out to do something very
different from what ended up making them enormously successful. Intel
originally started out making memory chips before making
microprocessors. Microsoft originally made BASIC interpreters.
NVIDIA's GPUs originally were graphics processors and not
general-purpose parallel processors or AI accelerators. If you are
lucky you will be at a company that is nimble enough to see when a new
leading edge is coming and make that jump, and sometimes you have to
be the one to make that jump."

Still unconfirmed in Ch49: the "real science" second subject, avoiding
an AI degree, and when to do a PhD.

## Ch49 Choosing your path: what to study (2026-12-22)

In the author's words (spelling tidied; "I decided" supplies a missing
word):

"When I went to college, I was particularly interested in music and
synthesizers. The American University Department of Physics offered
an interesting interdisciplinary program in Audio Technology which
combined Acoustics, Electronics, Analog and Digital Sound Synthesis,
Recording Studio Technology and Techniques, and TV Studio Technology
and Techniques. I had taken the program with a dream of getting a job
designing synthesizers for companies like New England Digital or
Fairlight who sold workstations for five or six figure price tags.
Halfway through the program the price of memory collapsed and by the
time I graduated companies like Roland and Korg had eaten the lunch of
companies like Fairlight and New England Digital with synthesizers
that cost three or four digit price tags. My roommate had shown me
that he could copy music off of compact discs with ease (not a good
sign of things to come for the music industry), and machines like the
NeXTstation were demonstrating the beginnings of what would come to be
called software synthesis. By the time I graduated I decided to focus
on computer graphics hardware, which was getting hot. Over time the
cost of recording and sound synthesis hardware continued to shrink and
the market for professional recording studios and engineers is
microscopic. While I feel that I got a lot out of my education, I
might have been better served studying physics or electrical
engineering. As it stands I still have a love of music, synthesizers,
and recording; it just isn't something I could make money from.
Universities are very good at reading the tea leaves of the current
market and designing programs to appeal to specific job tracks, but as
I discovered, what was a lucrative and interesting profession and
marketplace in the early 1980s became endangered by the middle of the
1990s. Technology moves very fast, which is why I feel like an
undergraduate degree in a core STEM major (physics, biology,
electrical engineering, mechanical engineering, computer science) is
better than a degree in something targeting a sexy-at-this-moment
career track (video games, data science, AI)."

This confirms Ch49's advice to avoid a degree named after a
fashionable field, and replaces the unconfirmed "real science" and
neuroscience wording with his list of core STEM majors. Still
unconfirmed in Ch49: when to do a PhD.

## Confirmations (2026-12-22)

The author confirmed Ch49's advice on when to do a PhD as written, and
that Chapters 4 (44 pages) and 6 (54 pages) are fine at their current
length.

## Ch44.1 Hardware description languages and testbenches (2026-12-26)

In the author's words (spelling tidied: Verilog, themselves): "In
startups and even in large companies one often has to do the work
which needs doing. While I wasn't a hardware engineer I often had to
create or adapt test generators, testbenches, and tests which would be
run either on C++ functional or performance models or Verilog or VHDL
simulators. At the start of my career we had a rule that generally the
person who designs or implements functionality should not be the same
person verifying that functionality. Human nature being what it is,
people have misunderstandings and blind spots, so you don't want the
person who designs the logic to bring the same misunderstandings and
blind spots to the testplan, test generator, or tests themselves. I
still think that is a good rule, however, modern computer hardware
companies employ additional layers of verification like unit random
tests and formal verification which provide an additional level of
security and sometimes the same person who designs and implements
logic writes directed tests for it, as wrong as that still feels to
me."

Note: he was not a hardware engineer; do not describe him as one.

## Ch1.2 Wiping something you meant to keep (2026-12-26)

In the author's words (light tidying of spelling and punctuation):
"I think everyone at some point makes a mistake with cp where they
transpose the source and destination file (especially if they are
working with other operating systems which have different conventions
for specifying the source and destination), and more than once I've
made mistakes with the dd tool where I got devices mixed up and
'backed up' the contents of a blank partition onto the partition I was
hoping to back up. Everyone makes one of these mistakes at least once
in your career. The trick is to make it early when the stakes are low
and in a manner that teaches you to zealously use revision control
systems and automatic online backups from then on."

## Ch2.2 A runaway process (2026-12-26)

In the author's words ("everyone who makes such jokes" supplies a
missing word): "At NVIDIA we used a system called LSF (Load Sharing
Facility) for launching large numbers of jobs on a managed array of
servers. We had lots of scripts for doing things like running
regressions in parallel or using a binary search through a set of
changelists, running a build and test to find the changelist which
broke a feature. One of my friends (who will remain nameless) wrote a
script which recursively launched versions of itself on the LSF array
but lacked the one thing all recursive functions should have:
termination criteria. Everyone makes mistakes like this as well, which
produce lots of funny memes and remarks, but everyone who makes such
jokes thinks the same thing: 'There, but for the grace of God, go I.'"

Ch2.3 (dotfiles) is still unanswered.

## Ch34 Graphics hardware: 3dfx, NVIDIA, and big bets (2026-12-26)

In the author's words (spelling tidied: 3dfx, Unreal, monolithic,
software-configurable, "the drivers were"; "SLI technology (SLI)"
shortened to "SLI technology"):

"At the beginning of my career there were roughly 50 companies making
graphics hardware. Many were UNIX CAD workstation companies trying to
differentiate their designs by the number of fixed-function lights or
clip planes they could support in a single rendering pass. 3dfx
developed a scalable architecture which supported multiple texture
chips per board and multiple boards per machine through their SLI
technology, which proved to be a kind of mass-extinction event for the
other graphics hardware companies when the Unreal engine showed up,
which required two texture passes per frame (one for diffuse albedo
and one for the lighting). Unreal players who had the 3dfx Voodoo2
could run those Unreal shaders at full speed while everyone else was
running at half speed. Unreal players who could afford to could put
two or four Voodoo2 cards in a single machine and have a ridiculous
frame rate. The things the Voodoo2 lacked were a Windows GUI
accelerator, twenty-four bit color, and hardware transform and
lighting, and those three features (in that order) were the three
things NVIDIA used to differentiate themselves from 3dfx, along with a
relentless design cycle which always shipped on time and never
slipped.

One of the things I learned the hard way at 3dfx was that the thing
which makes a company enormously successful (in the case of 3dfx this
was scalability) can create an enormous blind spot hiding an
Achilles' heel. When 3dfx designed a multi-chip architecture that
featured 1-4 geometry chips and 1-4 raster/shader/texture chips, the
large number of design permutations was difficult to verify and (it
turned out) was expensive and time consuming for our customers, who
could not ship a board until Windows Hardware Quality Labs certified
the drivers (about a month per SKU). When NVIDIA shipped a single-chip
GeForce, the geometry processor was a small fraction of the total die
area and there was only one SKU, and the drivers were backwards
compatible with the previous generation's drivers, so the customers
could start selling boards right away.

What set NVIDIA apart from the other companies I had worked for was a
willingness to replace an older design with one which improved
utilization, saved area, burned less power, or opened up a new market.
Decisions like replacing dedicated vertex and pixel processors with a
unified streaming processor, eliminating choke points like replacing a
monolithic triangle-setup and rasterization unit with parallel setup
and rasterization, replacing a texture cache with a much higher
throughput and lower latency general-purpose level one cache, and
(most of all) replacing the fixed-function graphics pipeline with a
software-configurable general-purpose compute scheduler were all
enormously expensive big bets that paid enormous dividends."

## Ch12 Shell scripting: script habits and the genroot (2026-12-26)

The author's rules, in his words (light tidying of spelling:
"structure", "individual", "specify"; names as he gave them):

"Some more things to add to the scripting chapter: 1) every script
should log the command line it was run with 2) every script should
have a --help option which describes how to use it 3) For scripts that
do large amounts of computation and analysis using multiple tools and
traces I prefer the pattern I learned from Mark Wood Patrick and John
Danskin at 3dfx and NVIDIA which breaks the task of generating,
running, analyzing, and reporting large amounts of work into phases
that write to an output directory called a "genroot". In large
projects with large numbers of tools and programs that are evolving it
is important (especially for studies that are consequential) for the
genroot to document the changelists of these versions and capture
within the genroot all of the tools and scripts used and all of the
generated traces as well as all of the logs and outputs of all the
runs so that studies can be trivially reproduced or debugged at a much
later date if necessary. Each of those phases should be able to be run
independently across all of the traces/tests in the trace/testlist or
across a subset with individual commands or one right after the other.
The pattern is to specify configurations to run, x tests to run, and
for the script to elaborate the cross-product of
configuration/feature/test/trace/run into the directory structure of
the genroot with each individual run command captured as a run.sh in
the run directory."

Note (2026-12-26): his point with "x tests" is that the cross-product
of tests TIMES configurations gets elaborated; he is happy for it to
be expressed however reads best, and Ch12's box says "every
configuration times every test". He also confirmed Ch12's length (46
pages) is good. Ask before naming Mark Wood Patrick or John Danskin
beyond this credit.
