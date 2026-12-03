# Repetition in the thesis, and how to fix it (2026-12-02)

Nothing in `thesis/` was changed. Every fix below waits for the author.

## How it was measured

- Word-for-word: 379 paragraphs of 25 words or more in the chapters and appendices, compared by shared four-word runs.
  Only 9 pairs share a quarter or more of their runs, so copied text is rare. The earlier trimming worked.
- Idea by idea: a similarity score on content words found 7 more pairs, and I read the opening sentences of all of
  Results, Discussion, Conclusion and the Method, and the passages named below.
- Not read in full: the Background, the Introduction, the appendices and the second half of the Discussion.
  The counts in the last section are only a hint there.

The repetition left is mostly the same idea said again in a new place, not copied text. It sits in five places.

## 1. The results are told three or four times (largest)

The headline gain and the four research question answers appear in the Results, the Discussion and the Conclusion.

| Idea | Where it is said |
|---|---|
| Gain of demand storage under Token Passing, 18 % at 8 agents and 20 % at 16 | `5.Experiments.tex:558`, `:705`, `:886`, `6.Conclusion.tex:12`, `:19` |
| RQ3 list 18, 20, 18 and 14 % | `5.Experiments.tex:782` and `6.Conclusion.tex:39` |
| RQ2 difference of $-0.1$ % | `5.Experiments.tex:759` and `6.Conclusion.tex:30` |
| Congestion-aware storage lets the learned controllers serve 0.06 to 0.27 more | `5.Experiments.tex:772`, `:1010`, and again in the Conclusion |
| Locks do not explain why the learned controllers fall behind | `5.Experiments.tex:682` and `:946` |
| What the congestion-aware rule is for | `5.Experiments.tex:996`, `:1050`, and the RQ2 paragraph |

Fix, in order of effort:
1. **Conclusion.** Each RQ paragraph keeps the answer in one sentence and at most one number, and points to the
   Results paragraph for the rest. This removes about half of the Conclusion's numbers.
2. **Discussion.** Paragraphs that explain, such as "Why adaptation helps", keep the reason and drop the numbers
   they repeat from the Results ("the numbers are in the Results" with a reference).
3. **Results opening (`:558`).** Keep it as the single summary of the gain, and cut the same figures from
   `:886`.

## 2. Things that are explained once for the design and again where they are used

- **The warm-up** is explained in the Problem Formulation (`3.ProblemFormulation.tex:727`), `5.Experiments.tex:338`,
  `:533`, `4.Implementation.tex:1445` and Appendix H. Keep the reason once, in the Problem Formulation. The Experiments
  keep only the numbers (5000 of 10000 steps) and the others point back.
- **The seed split** (training, validation, test, same for every run) is told in `5.Experiments.tex:344` and again almost
  word for word in `4.Implementation.tex:1445`. Keep it in the Experiments and make the Implementation one sentence
  that points to it.
- **The stock reservation.** `3.ProblemFormulation.tex:371` says a unit is reserved until the pick, and the stock condition
  at `:411` ends with "the reservation then keeps the units there until the agent arrives". Cut the last two sentences of `:411`.

## 3. Method: one idea in several places

- **What each controller sees.** It is said in the Problem Formulation (Who decides), at the opening of Choosing the
  joint action (`4.Implementation.tex:573`) and in the learning problem (`:876` to `:901`, with the table of `Omega_i` and `O_i`).
  Suggested split: the Problem Formulation says it in words, the Method controllers section says how it is used, and the
  learning problem keeps only the table and drops the prose that retells it. Probable, since I read only the first
  sentence of each paragraph there.
- **Messages.** "A message is part of the policy and not of the observation" is at `:364` and `:893`. "The centralised and
  section-based controllers do not use messages" is at `:369` and again around the learning problem. The network
  paragraph `:500` repeats that the decentralised execution stays local. Keep the claims in the Messages subsection and
  let the network paragraph give only the mechanism.
- **Crowding.** The feature is defined at `:316`, used as a network input at `:412` and charged in the reward at `:1053`.
  These do three different jobs, so they stay. Trim the last two sentences of `:412` (which controllers could work out
  more, the appendix pointer), since the feature subsection already says every controller gets it.
- **Section-based.** The Problem Formulation (`:700`) and the Method (`:653`) both say the floor is cut into zones. That
  fits the split, a definition and then how it works. Only the opening sentence at `:653` needs to stop retelling it.
- **Standing still** is the blocked indicator in the Problem Formulation, the shelf reading, the crowding feature, the
  reward and the lock test. The meaning is the same each time and each use has its own job, so nothing to cut.
  A reader could be helped by one sentence in the Method opening that names the indicator once.

## 4. Smaller repeats

- `5.Experiments.tex:1058` and the paragraphs near it, "Relation to earlier work", partly repeat the Background.
  Not compared line by line.
- `5.Experiments.tex:344` to `:360`, and `4.Implementation.tex:1445`, use "scored" for "measured" ("scored on the
  same warehouses"). Not repetition, but a term clash to fix at the same time as the seed split.
- `2.Introduction.tex:98` and `3.ProblemFormulation.tex:790` (scope and limits) share 14 runs of four words. Not read,
  so the limits may be said twice.

## Suggested order, if the author agrees

1. The Conclusion (item 1). Biggest cut, no model change, one file.
2. The warm-up and seed split pointers (item 2). Small and mechanical.
3. The Method items (item 3). Needs the author, since it touches the learning problem and the controller sections
   (handoff issues 1 and 2).
4. The unread parts, with a paragraph-level pass.

Rules to keep: a moved or shortened paragraph keeps its reasons (feedback move-text-unchanged), no results in the Method,
and each cut gets a `% [A178]` tag and an entry in `GAPS.md`. A review PDF first if the author wants the Method changes.

## Addendum: the Introduction, and the same meaning in many places

After the author's note, I read the whole Introduction (`2.Introduction.tex`) and mapped where each idea is said, by
meaning and not by wording. Word matching finds almost nothing here, but the same idea is told again and again.

### Inside the Introduction

| Idea | Said at |
|---|---|
| The two layers depend on each other, so neither can be planned alone | `:19` "they depend on each other", `:28` "affect each other", `:33` "neither layer", `:46-48` "closes the loop", contribution 1 `:84-86`, RQ2 `:70` |
| The thesis question | `:41-42` "This thesis asks how much it helps...", then `:59-61` the same question as RQ, then `6.Conclusion.tex:12` |
| The storage rules are compared | `:43-46` (the rules), `:64-66` ("compared one step at a time", RQ1 and RQ2 again) |
| The most ordered SKUs crowd a few aisles | `:30-33`, `3.ProblemFormulation.tex:557`, `5.Experiments.tex:996-998`, the Method coupling section `4.Implementation.tex:49-60` |

Fixes, each a cut and not a rewrite:
1. Say the dependence once, in the paragraph at `:28-33` with its example. Cut "and they depend on each other" at `:19`.
   Let `:46-48` only say what the third rule does. Shorten contribution 1 to the shared graph and stock.
2. The paragraph at `:41-48` and the section Research questions both ask the question. Keep the question in the section and let
   the paragraph only introduce the three rules, or move the rules into the section as the lead-in. Cut `:64-66`.
3. Tell the crowding story in full once, in the Introduction. The Problem Formulation (`:557`) and the Experiments (`:998`)
   keep one clause and a reference back.

### Across the thesis

- **The order service time is defined twice in a row inside the Problem Formulation.** `3.ProblemFormulation.tex:748`
  ("the result here is the mean time an order takes, from its release until it leaves at a dock") and `:751`
  ("the result is the mean order service time, how long an order takes from its release until it leaves at a dock") are four
  lines apart. Cut the first. The Introduction (`:53`) says it a third time, which is fine as the first mention.
- **"Closes the loop"** is explained in the Introduction, the Method opening (`4.Implementation.tex:26`), the Method coupling
  section (`:42-60`), the Experiments factors (`5.Experiments.tex:372`) and the Discussion (`:1050`). Keep the Introduction and
  the Method coupling section. The other three can say "the rule that closes the loop" with a reference.
- **Storage rules and controllers** are described in the Introduction, the Problem Formulation (`:525, :549-555, :697`), the Method
  and the Experiments factors. That is the intended ladder, one line, then the definition, then how it works. The Introduction and
  the Experiments factors can be shortened to one line each.
- **"The thesis's own"** appears about seven times in the Method (for example `:125, :500, :1053`). This is a question for the author. Memory
  holds the rule "no 'the thesis's own' label in the Method", while the workspace style rule says to say plainly when
  a part is the thesis's own. One of them should win, then the Method should be made to follow it.

### A way to keep it fixed

Give each idea one home, and let every other place carry at most one clause and a reference.

| Idea | Home | Elsewhere |
|---|---|---|
| Why the layers depend on each other, the crowding story | Introduction | one clause and a reference |
| What a storage rule or a controller is | Problem Formulation | Introduction and Experiments, one line |
| How a rule or controller works | Method | none |
| Order service time defined | Problem Formulation | Introduction, first mention only |
| Warm-up, seed split, keep-up | Problem Formulation (warm-up), Experiments (seed split, keep-up) | pointers |
| Each result | Results | Conclusion, one sentence and one number |
