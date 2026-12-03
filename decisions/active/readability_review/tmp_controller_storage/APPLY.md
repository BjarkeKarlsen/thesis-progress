# Applying the controller and storage change (draft, not applied)

Nothing here has touched `thesis/`. The patch was checked with `patch -p1 --dry-run` from `thesis/` and applies cleanly to the files as they stood on 2026-12-02.

## Steps, after the author approves the review PDF

1. In `thesis/`: `patch -p1 < ../thesis-progress/decisions/active/readability_review/tmp_controller_storage/controller_storage.patch`
2. Copy the new figure: `thesis-progress/scripts/Images/zones_split.png` to `thesis/Images/zones_split.png` (script `thesis-progress/scripts/images/zones_split.py`, run with matplotlib).
3. `python3 tools/sync_xrefs.py --build` in `thesis/`, then commit `styles/xref/`.
4. Append the entry below to `thesis-progress/decisions/GAPS.md`.
5. Build `./build.sh all` and check for undefined references (only the font warning is normal).

The patch carries the tags `% [A176]` at the start of each changed block.

## Draft GAPS entry

### [A176] Controller as routing only, notation, and what the Problem Formulation holds (author approved <date>, review_controller_storage_notation.pdf)

**Where.** `3.ProblemFormulation.tex`, `4.Implementation.tex`, `5.Experiments.tex`, Appendix A (notation), Appendix I (three references), the Terminology page. New figure `zones_split.png`. Tagged `% [A176]`.

**Changed.** The Problem Formulation holds definitions only. A controller is its routing rule, so assignment is a fixed part of the warehouse step, and `\Pi`, `\mathcal{F}` and the pair `(\pi^{assign}, \pi^{route})` are gone. The storage rule is `F = (F_place, F_rank)`, and the three rules are named in words (no `F_fix`, `F_dem`, `F_cng`). The joint action and its example are defined in Agents and collisions. "Product" is the units of all order lines of one order, collected, and a shipment carries it. The three views of the controllers are said in words, with no `s^{(q)}` or `o_i` in the Problem Formulation.

**Moved (wording unchanged except cuts).** To the Method: the three policy equations and the priority order (new section Choosing the joint action), the field of view, current target, crowding feature and messages (new section What an agent reads), the learning problem with `\Omega_i` and `O_i` as two rows, and How the two layers close the loop. To the Experiments setup: the keep-up definition and the extra measures (where the time goes, orders finished, crowding, put-away time, `\kappa_T`, the table of measures). What a run costs keeps the measured window, the order service time and the decision problem, which ranges over the three rules and the three controllers. `\kappa(t)` is the time the decision of the step takes, tasks and moves together.

**Trimmed.** Repeats in the Method between the moved text and the existing text, listed in the review PDF part D.

**Not done.** The labels `sec:pf:game` and `sec:pf:coupling` keep their `pf` names on sections that now sit in the Method. The observation figure caption mentions the target, which is defined later in the same section. "How an agent chooses its move" stays in the Method, the author thinks it is Implementation.

**Model change.** None, text and notation only. No new run.
