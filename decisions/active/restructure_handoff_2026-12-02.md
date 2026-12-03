# Handoff: the Problem Formulation / Method restructure (2026-12-02)

Read this first in the next session, then run the validation described at the end. Everything here is
**applied** to `thesis/` and **uncommitted** (the working tree also holds other uncommitted author changes).
Rationale is in `GAPS.md` entry **[A176]**. Next free tag is **A177**.

## Where we are

- The restructure approved in `active/readability_review/review_controller_storage_notation.pdf` (version 5) is applied,
  plus a second pass the same day (see "Second pass" below). Full build is clean: no undefined references, no `??`,
  `main.pdf` 88 pages, all appendices rebuilt with `python3 tools/sync_xrefs.py --build` (about 2.5 minutes).
- The author will reread the whole thing on 2026-12-03 and continue restructuring and rereading from there.
- The author wants a **validation run** of the thesis first (see the last section).

## The principle the author set

- **Problem Formulation (PF) holds definitions only.** What is decided, what may be seen, what may not be done and
  what is measured. The graph, agents and collisions, items and orders, stock, replenishment, tasks, a task's life,
  the storage rule, the controller (what it decides and what each of the three may see), the field of view limit in
  words, and the order service time with the decision problem.
- **Method holds how.** How the controllers choose the joint action, what an agent reads (field of view, target,
  crowding, messages), the network, the learning problem, the reward, training, Token Passing.
- **Experiments setup holds how it is measured.** Keep-up check, the extra measures, the gain test.
- **Implementation chapter** (same file as the Method, `4.Implementation.tex`, second `\chapter`) holds the simulator,
  logging, generator, training setup, evaluation.
- PF points back only. The one forward reference left is old: Agents and collisions to `sec:method:resolution`.

## What moved where (labels, all in `thesis/Chapters/`)

| Content | Now in | Label |
|---|---|---|
| Joint action `u_t` and its three-agent example | PF, Agents and collisions, after `eq:actions` | none |
| Three policy equations, priority order, zone partition | Method, Choosing the joint action (merged with the old Choosing together) | `sec:method:controllers` |
| Field of view, current target, crowding feature, messages, `o_i(t)` | Method, What an agent reads | `sec:method:reads` |
| Learning problem (game, `P`, observation function, shared `theta`, team reward), table with `Omega_i` and `O_i` as two rows | Method, The learning problem | `sec:method:game` |
| How the two layers close the loop | Method, first section | `sec:method:coupling` |
| Keep-up definition | Experiments setup, The load and the keep-up check | none |
| Where the time goes, orders finished, crowding, put-away time, `kappa_T`, table of measures | Experiments setup, What else is measured | `tab:measures` |
| Figure of the three views (`controllers_window.png`) | Method, The learning problem | `fig:controllers-example` |
| New zone figure (`zones_split.png`, script `thesis-progress/scripts/images/zones_split.py`) | PF, Who decides | `fig:zones` |

PF keeps: the controller subsection (three scopes in words, no `s^(q)` or `o_i`), a field of view only as "sees only
what is near it", and the section **How a run is measured** (label still `sec:pf:measures`: measured window, order
service time, its mean, the decision problem).

## Decisions and terms (do not undo)

- A controller is its routing rule only. Assignment is one fixed rule inside the warehouse step, the same for all
  controllers. No `\Pi`, no `\mathcal{F}`, no pair `(pi_assign, pi_route)`. Write `pi` for one controller.
- Storage rule `F = (F_place, F_rank)`. The three rules are named in words (fixed, demand, congestion-aware), no
  `F_fix`, `F_dem`, `F_cng`. Gain formulas use `zeta(fixed, pi)`.
- The decision problem ranges over the three compared rules and the three controllers (author accepted).
- `kappa(t)` is the time the decision of step `t` takes, tasks and moves together. No method named in PF.
- **Product** is the units of all order lines of one order, collected at its workstation. A shipment carries the
  product. A **SKU** is "one kind of item" (Terminology and Items and orders).
- The measured quantity is the **order service time** (`zeta-bar_T`). A run is "measured" and "judged". "Score" and
  "scored" are kept only for the shelf score and the move scores. "Objective" only for the training objective and the
  storage objective. "Cost" is the plain word. The reward is a training signal, not the result (sentence in the
  Method reward section).
- Moved text keeps its wording (author's rule), only listed cuts and joins differ. Cuts are in the review PDF part D.

## Second pass (same day)

- Merged Choosing the joint action and Choosing together into one section, `sec:method:controllers`.
- Fixed stale references in moved text (priority order reference, observation figure caption "defined below"),
  trimmed duplicates (keep-up paragraph), rewrote the Method opening for the new order, renamed the labels
  `sec:pf:game` to `sec:method:game` and `sec:pf:coupling` to `sec:method:coupling`.
- Fixed a clash: PF said "many kinds of product" for SKUs, now "kinds of item".

## Known issues, and how to treat them

These are open on purpose. Report them, do not silently fix them, and do not rewrite moved text without discussing.

1. **How an agent chooses its move** (Method section 5.5). The author thinks it is Implementation, not Method. It was
   kept in the Method "for now". Ask before moving it.
2. **Remaining Method repeats that carry an argument.** The Crowding paragraph of How an agent chooses its move and the
   moved crowding subsection. The halo paragraph of the section-based controller. The step loop of the Method opening
   and the transition rule `P` in the learning problem. Candidates for trimming, with the author.
3. **Method points forward to Experiments** for the moved measures: `eq:split` at lines 183 and 1003 of
   `4.Implementation.tex`, plus several `sec:exp:setup` references. Decide whether that is fine or whether a pointer
   needs rewording.
4. **Appendices that cite moved content.** Appendix C ("From Section pf:measures"), D, H and K cite
   `sec:pf:measures` for things that moved to the Experiments. Appendix I now points to `sec:method:reads`. Check
   that each sentence is still true of the section it names.
5. **Experiments setup is now long.** It holds the factors, load and keep-up, the extra measures, scoring and more.
   Check readability and the opening sentence of the setup.
6. **Token Passing in PF.** Only line 69 (the well-formed condition from Ma et al., a literature fact, kept) and a
   comment. The two that were reworded questions moved to the Method and Experiments.
7. **Notation table** (`Appendices/A.Notation.tex`) was edited by hand (rows for `F_place`, `F_rank`, `pi`). `Chapters/2.Notation.tex`
   is an old duplicate that is not in `main.tex`. Check the table against the text, and the "where defined" column
   for symbols that moved to the Method (`s^(q)`, `o_i`, `Omega_i`, `O_i`, `d_obs`, `delta_i`).
8. **`Chapters/tmp1.tex`** is an old scratch file of the author. Not included in the build. Leave it.

## Where things are

- Review PDF (versions 1 to 5, parts A to E): `active/readability_review/review_controller_storage_notation.pdf`
  and its `.tex`.
- The applied patch and the whole thesis as it read after the first pass:
  `active/readability_review/tmp_controller_storage/` (`controller_storage.patch`, `APPLY.md`, `main_tmp.pdf`).
  The second pass is **not** in the patch. It was made directly in `thesis/`.
- An outside tool reviewed the old PDF against `main_tmp.pdf`. Its useful points (merge the two joint action sections,
  tie the run result to the reward, one name for the measured quantity) are done. It wrongly said PF lost the
  controller and still promised the observation model. The controller subsection stays in PF.
- To draw figures: no matplotlib in the repo venv. Use
  `uv run --no-project --with matplotlib --with networkx --with numpy python thesis-progress/scripts/images/zones_split.py`
  from the workspace root, then copy the PNG into `thesis/Images/`.
- After any label change: `python3 tools/sync_xrefs.py --build` in `thesis/`, then commit `styles/xref/`.

## What the next session should do: a validation run

Use the skill `thesis-progress:validating-latex-theses` (it runs the deterministic scripts in its `scripts/` and
coordinates the citation, reference, definition, structure and style auditors). Do not apply fixes. Write findings
to a review file in `active/readability_review/` and discuss before rewriting (author's rule).

Ask the validator to check, in this order:

1. **References.** Labels and refs after the move, `\ref` into sections that changed meaning, hard-coded numbers,
   duplicate labels, refs to labels that exist only in the old structure. List every forward reference from PF
   (expected: one) and from Method to Experiments (issue 3).
2. **Definitions in reading order.** Terms and symbols used before they are defined, now that definitions moved:
   `joint action`, `priority order`, `policy`, `learned`, `zone`, `field of view`, `observation`, `claim mask`,
   `product`, `item`. Check PF against symbols that now live in the Method (`o_i`, `s^(q)`, `Omega_i`, `d_obs`).
3. **Notation table against the text** (issue 7), and the one-name-per-idea terms in "Decisions and terms".
4. **Structure.** Chapter openings and endings against their new contents (Method opening, Experiments setup
   opening, Implementation opening), repeated content between moved and existing text (issue 2), and the PF versus
   Method split by the principle at the top.
5. **Style** only on text that changed, using the rules in the workspace `CLAUDE.md` (no dashes, no colons or
   semicolons joining clauses, one idea per paragraph, UK spelling, figure captions at most 25 words). Do not sweep
   unrelated sections.

Then the author rereads and continues the restructuring. Items they raised that are still open: issue 1, and a
second look at the Experiments setup (issue 5).

## Update after the validation run (2026-12-02, later)

- Validation done, findings in `readability_review/validation_2026-12-02.md`. V1, V2, V3, V4 and V6 applied as **[A177]**, uncommitted. Next free tag is **A178**.
- Blocked indicator `omega_j(t)` now defined in the PF (`eq:blocked`), the Experiments split and the Method use it.
- Still open for the author: V5 (Experiments setup long, two options in the validation file), issue 1 (How an agent chooses its move), issue 2 (repeats in the Method, not yet measured).
- Not checked: Appendix K pointers, `Chapters/2.Notation.tex`, a paragraph-level style read, ChkTeX lines `4.Implementation.tex` 1075 and 1491.
- Build: `bash build.sh` (the file is not executable). Main 89 pages, appendices rebuilt.
