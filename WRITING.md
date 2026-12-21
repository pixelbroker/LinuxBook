# Writing guide

How this book sounds. Every chapter follows it. `CHAPTER-STRUCTURE.md`
says how a chapter is built; this file says how it is written.

## The reader

A strong fifteen-year-old who has just installed Linux. Curious,
capable, impatient with padding, and new to almost every term in the
book. They read the chapter at a desk with a terminal open, and they
type what the book shows.

## Voice

- **Second person, present tense.** "You type `ls`. The shell prints
  the names." The author speaks in the first person only inside
  workbench boxes.
- **Short, clear sentences,** varied in length so the page does not
  march. One idea per sentence when the idea is new.
- **Warm, not chummy.** Say what is hard, say that a mistake is normal,
  and say what success looks like. Never sarcastic, never condescending.
- **Plain words first.** Use the precise term, but only after saying
  what it means in plain words.

### Warmth, concretely

| Instead of | Write |
|---|---|
| (nothing; the reader is left to guess whether it worked) | "If you see `ok` three times, it worked." |
| "Obviously, the loop never ends." | "The loop never ends. This trips up most people the first time: the condition never becomes false." |
| "Simply rebuild the index." | "Rebuild the index. It takes a minute on a big folder." |

Avoid "simply", "just", "obviously", "of course", and "easy". What is
easy for the writer is the reader's whole afternoon.

## Define before you use

Every term is defined, in plain words, before or at its first use: in
the sentence, or in the next one. If a term needs a paragraph, it gets
a paragraph. The glossary collects the definitions; it does not replace
them.

> Before: "The shell forks and execs the program."
>
> After: "The shell makes a copy of itself, a new *process*, and that
> copy replaces itself with the program you named. The two steps are
> called *fork* and *exec*."

## Show, then explain

- Show what each command or program prints, from a real run. The prose
  and the output must agree exactly; seed anything random.
- Open each chapter with a task the reader can do before the
  explanation. The explanation then answers a question they already
  have.
- Prefer a worked number to a general statement, and a small program
  the reader can run to a description of one.

## Maxims

A maxim is a short line worth remembering.

1. **Concrete first, maxim second.** A maxim sums up something the
   reader has just seen happen. It is never the only statement of the
   idea.
2. **The deletion test.** Delete everything else in the paragraph. If a
   fifteen-year-old could not tell what is true and what to do from
   the maxim alone, rewrite it or cut it.
3. **Set it apart** with `\maxim{...}`, a centered italic line, on one
   line of the source.
4. **At most about one per section.** Density is what turns crisp into
   cold.
5. **Analogies come from the reader's world** (a backpack, homework, a
   game save) and are cashed out in the next sentence.

### Examples

Earned, and kept:

> A script runs before the page's body exists, so its search for the
> list finds nothing, and no error appears.
>
> *The page goes quiet, and the quiet is the bug.*

Unearned, and rewritten:

> Before: "This chapter is the shelf."
>
> After: "This chapter builds that table: you will add records, search
> them by kind, and save the file so the `sqlite3` command can open it."

> Before: "A page you do not revisit becomes a rumor with headings."
>
> After: "Say the team wiki says the game runs at 60 frames a second,
> and last month someone changed it to 30. The next person trusts the
> page and is wrong. A page is only worth keeping if someone updates it
> when the code changes; if nobody will, delete it."

## The author's voice: workbench boxes

- `workbench:` boxes are the author speaking in the first person,
  signed WPN.
- Their content comes only from `doc/answers.md`: the author's own
  words, lightly tidied (spelling, punctuation, grammar). Never invent
  an anecdote, a detail, a date, or a feeling.
- The main text can paraphrase and attribute the author's views ("the
  author's rule is…"), but never puts words in his mouth.
- Where his account and the conventional advice differ, say both
  plainly and let both be true.

## Honesty

- Every historical or factual claim can be checked, and the References
  say where. A claim that cannot be checked is left out, or said to be
  uncertain.
- Say what was not tested ("Krita's export comes from its manual").
- Mark US-specific law, tax, and terms as US-specific, and add a "not
  advice" note where money, law, or health is involved.
- When the book's own tool has a limit, say so in the chapter.

## Mechanics

- Refer to other chapters with `\ref{...}`, never a number typed by
  hand.
- Code lines fit in 55 columns where possible; longer lines wrap with
  an arrow.
- Chunk names are unique across the book and, outside `project:`
  chunks, contain no `_ ^ $ & # %`.
- Commands, paths, and keys are in `\texttt{...}`; a new term is in
  `\emph{...}` where it is defined.
- Never put the author's personal details in examples or network
  requests. Tests never touch the real home directory.
