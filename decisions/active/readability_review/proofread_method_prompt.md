# Prompt: proofread the Method as a first-time reader

Proofread `thesis/Chapters/4.Method.tex` one section at a time. Read it the way a reader
who starts at the first page and knows nothing about this thesis would. Do not change the
thesis. Report what you find, with the proposed text, and wait for the author's answer.
The thesis style rules in `CLAUDE.md` apply to every proposed sentence.

## How the reader reads

- The reader reads from the start, in order. Anything they have not met yet does not exist
  for them. A word, a symbol, a figure or a rule must be explained before it is used.
- The reader does not know our shorthand. Words such as "index", "episode", "window" or a
  letter like $\Delta$ mean nothing until the text says what they are.
- The Problem Formulation points back only. It never says "see the Method". The Method may
  point back to the Problem Formulation, in words, not by section number.

## What to check, in every paragraph

1. **First use.** For every term, symbol, table and figure, find where the reader first meets
   it. Is it explained there, in plain words, before the symbol? If it is explained later,
   or only in another chapter, report it. A term that is defined in the Implementation
   chapter does not count.
2. **The question comes before the answer.** A rule or a name should appear at the moment
   the reader needs it, with the case that needs it first (for example, two agents ask for
   the same vertex, so one must wait, so the agents are ranked). A definition dropped into
   the middle of an unrelated example is a problem.
3. **One name for one idea.** The same thing has the same name everywhere. Examples:
   shelf cost, congestion-aware shelf cost, run (not episode), priority order, FIFO queue.
   A bare "cost" next to two kinds of cost is a problem. Check the notation table too.
4. **Say it once.** If two sentences, two paragraphs or a sentence and a table or figure say
   the same thing, keep one and say which. Keep the sentence that gives the reason. Do not
   restate what a figure or a table already shows.
5. **Is each sentence true for every case?** Test a statement on all the kinds of task, all
   three storage rules and all three controllers. A sentence that is true for picks but is
   written for all tasks is wrong (the assignment rule once left out shipments, and "their
   order came in" does not hold for a put-away).
6. **Does the text match the code?** Check each claim, each example and each number against
   `slap-mapd-coupling` and against the figure source. Report a difference, do not smooth it
   over. Where the text and the code differ, the code decides from the results phase on.
7. **Does the example help?** A small worked example should use numbers the reader already
   has, and every number in it must be explained (a pallet of Q = 10 units before "6 pallets").
8. **Is the reason for a choice given?** A rule that has no reason, or whose reason was cut,
   should be reported. Give the rejected alternative in one clause at most.
9. **Words a reader can misread.** "Asked for 60 units" can mean 60 per line or 60 in all.
   "First come" can mean first created or first released. Rewrite any phrase with two readings.
10. **Sentences and paragraphs.** Short sentences, one step each. Short paragraphs, one idea
    each, the point first. No dashes, no colons or semicolons joining clauses. UK spelling.
    Plain words. If a sentence has to be read twice, say so.

## How to report

For each finding give: the section, the quoted sentence, which check it fails, and the
proposed replacement. Group the findings by section. Mark each as *must fix* (the reader
cannot follow, or the text is false), *should fix* (repeated or unclear) or *taste*.
Put changes of more than a sentence or two in a review PDF in
`thesis-progress/decisions/active/readability_review/` (new text in green, removed text
struck), and wait for approval before touching the chapter. When something is applied, add
a tag `% [Axx]` in the chapter and an entry in `thesis-progress/decisions/GAPS.md`.

## Known open items to look for

- Bare "cost" where the shelf cost or the congestion-aware shelf cost is meant.
- Symbols used before they are defined, in any equation.
- A sentence that points forward inside the chapter without saying why.
- Wording that treats "task" as only a pick.
- Any place where the Method gives a result of a run. It gives design reasons only.
