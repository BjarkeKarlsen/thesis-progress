# Validation after the PF / Method restructure (2026-12-02)

Nothing in `thesis/` was changed. Every point below waits for the author (discuss before fixing).
Scripts of `validating-latex-theses` ran into a work folder outside the repo. I did the five checks myself
from their output and from reading the lines named. No specialist subagents were used.

## Build

Clean. `latexmk` exit 0, 88 pages, no errors, no undefined references or citations, no missing files or graphics.
The 78 "undefined references" the script lists are all appendix labels that come in through `styles/xref/`
(checked one by one, none missing).
Over the build: one overfull box of 9.9 pt at `3.ProblemFormulation.tex:161-168`. A few underfull boxes
(`main.tex`, `03terms.tex`, `2.Introduction.tex:58-63`, `3.ProblemFormulation.tex:824-828`), none new.
ChkTeX: mostly "delete this space" and `~` hints. Two to look at in `4.Implementation.tex`:
line 1075 (`]` expected, found `)`) and line 1491 (unbalanced brackets). Probably intervals, not checked.

## Must look at

**V1. A comment swallows part of a sentence.** `4.Implementation.tex:244`. The line reads
`Tasks released % [A138] put-away priority is in the Discussion only in the same timestep go in order of task`
and the next line starts `index.` The PDF therefore says "Tasks released index." (Section "Who takes which task").
Git blame says the line is from 2026-11-12, so it is older than the restructure.
Proposed text: "Tasks released in the same timestep go in order of task index." with the `[A138]` note kept after it.

**V2. The Method uses a quantity that is only defined in the Experiments.** `4.Implementation.tex:183` and `:1003`
use the blocked indicator `omega_j(t)` through `\eqref{eq:split}`, which is in `5.Experiments.tex:416`
("Where the time goes"). The first use defines `hat omega_t`, an input of the storage rule, and the second the
idle penalty of the reward. So this is a definition the Method needs, not only a pointer.
Options: (a) define the blocked indicator once in the PF, in the task's life, and keep the split in the Experiments.
(b) keep it where it is and say in one clause in the Method what the indicator is. I would take (a).
This is issue 3 of the handoff, with the cause found. The other pointers to the Experiments are in the
Implementation chapter, not the Method (`4.Implementation.tex:1192` onward), which is fine.

## Should fix

**V3. Appendix sentences that cite `sec:pf:measures` for things that moved.**
`sec:pf:measures` now holds the measured window, the order service time and the decision problem only.
- `C.ModelDetails.tex:126`, subsection "From Section pf:measures". It holds `W_T` (`eq:waiting`) and `kappa_T`
  (`eq:runtime`), now in "What else is measured". Retitle to the Experiments setup.
- `D.Warehouses.tex:127`, "measured separately in Section pf:measures". The keep-up check is now in
  "The load and the keep-up check".
- `H.Horizon.tex:53`, a stall "(Section pf:measures)". Stalls are now the "Stalls" paragraph of the Experiments setup.
  `H.Horizon.tex:44` (warm-up leaves out) is still true of the PF.
- `4.Implementation.tex:904`, "system-level measures of Section pf:measures". The PF now has one measure, so
  say "the order service time", or point to the Experiments for the others.
- `5.Experiments.tex:133, 135, 521` carry a comment "moved from sec:pf:measures". Comments only, fine.
- `I.Reward.tex:18, 37, 63` point to `sec:method:reads` and fit.
Appendix C, D, H and K were not read beyond the lines above. K not checked.

**V4. "Not scored" in the PF.** `3.ProblemFormulation.tex:729`, "They are not scored." The terms rule keeps
"scored" for the shelf score and the move scores. Proposed: "They are not measured."

**V5. The Experiments setup is long and its opening is out of date.** `5.Experiments.tex:14` to `554`, about 540 lines,
half of the chapter, 17 paragraphs. The opening (lines 17-23) says the section states the factors, the instances,
the training and the order a condition is measured. It does not mention the load and keep-up check, the gain test,
the question mapping, the hypotheses, the extra measures, stalls or the run plan. Either the opening lists them, or
the section is split (for example "Design" and "Measures"). Handoff issue 5, for the author.

**V6. "learned" before it is defined.** The Method opening (`4.Implementation.tex:12`) says "the learned controllers".
The PF never says the controllers are learned, and the sentence that all three route with a learned policy is in
the Experiments (`5.Experiments.tex:31`). Medium confidence, the Background may say it. One clause in the Method
opening would settle it.

## Checked and fine

- **References.** All 239 references resolve. No duplicate labels. Hard-coded numbers: "Table 1" twice in a table of
  `4.Implementation.tex:935-936` (it is vanKnippenberg's table, correct) and "Table B" in `Appendices/overview.tex:13`
  (a sentence about numbering, correct).
- **Forward references from the PF.** One across chapters, as expected: `3.ProblemFormulation.tex:134` to
  `sec:method:resolution`. Two more point to appendices (`:45` `app:instances`, `:751` `app:repro:ma`). The rest are
  inside the PF (figures and tables a few lines down), normal.
- **Old labels.** `sec:pf:game`, `sec:pf:coupling`, `sec:pf:observations`, `sec:pf:storage` appear only in
  `% moved from` comments, never in live text.
- **PF against Method symbols.** The PF has no `o_i`, `s^(q)`, `Omega`, `d_obs`, `delta_i`, "claim mask",
  "field of view", "priority order" or "observation". Clean.
- **Reading order inside the Method.** "priority order" is used at `:239` and `:245` and defined in
  `sec:method:controllers` (`:568` onward), with "below" and a reference. Acceptable. "field of view" (`:259`),
  "claim mask" (`:608`) and "decentralised observation" (`:336`) come after their definition.
- **Removed symbols.** No `\Pi`, `\mathcal{F}`, `F_fix`, `F_dem`, `F_cng` or `(pi_assign, pi_route)` in the three chapters
  or the table.
- **Notation table.** Rows exist for `F_place, F_rank`, `pi`, `u_t`, `o_i`, `O_i`, `Omega_i`, `s^(q)`, `d_obs`,
  `delta_i`, `omega_j`, `kappa`, `bar zeta_T`, with equation names that resolve. Two rows have no equation link:
  `s^(q)_t` (zone-local state) and `Omega_i`. Fine if they are defined in the learning-problem table (they are).
  `Chapters/2.Notation.tex` was not compared.
- **Method opening and Implementation opening** match the section lists they describe.
- **Style on changed lines** (diff against HEAD): no dashes, no banned words, no US spelling, no mid-sentence colons
  or semicolons found by a line scan. Tables and equations were skipped, so this is a heuristic.

## For the author

- **Handoff issue 1** (How an agent chooses its move, Method or Implementation). Not touched.
- **Handoff issue 2** (repeats in the Method). Not assessed here, left to the author's reread.
- **Captions over 25 words** (all under 45): `3.ProblemFormulation.tex:60` (26), `4.Implementation.tex:56` (26),
  `:457` (26), `:544` (30), `:1332` (28), `5.Experiments.tex:824` (26), `:880` (28), `:725` (39).
  Only the ones changed by the restructure matter. The two new figures (`fig:zones`, `fig:controllers-example`) are within 25.
- **Not run:** the rubric audit (no demands supplied), the citation audit (the move did not touch citations,
  0 undefined keys, 25 unused bib entries as before) and a paragraph-level style read.

## Status after the fixes (same day)

V1, V2, V3, V4 and V6 are applied and logged as [A177]. V5 is left as a suggestion.

**V5, suggestion only.** The Experiments setup (`5.Experiments.tex`, from `\section{Motivation and Setup}`) holds about half of the chapter.
Two ways to ease it, for the author to choose or reject.
(a) Keep one section and rewrite its opening so it lists every part: factors, the load and keep-up check, the gain test,
the question mapping and hypotheses, the warehouses, the orders, the starting stock, training, the extra measures,
stalls, warm-up and pairs, and the run plan.
(b) Split it in two sections, for example "Design" (factors, load and keep-up check, gain test, questions and hypotheses,
run plan) and "Instances and measures" (warehouses, orders, starting stock, training, extra measures, stalls, warm-up).
(b) needs the labels `sec:exp:setup` and `sec:impl:instances` checked, since the Implementation chapter and Appendices C, D and H point to them.
Nothing was changed for V5.
