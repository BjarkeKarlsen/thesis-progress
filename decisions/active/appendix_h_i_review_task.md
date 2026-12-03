# Task: look at Appendices H and I, then decide on merging (written 2026-12-01)

Status: not started, for the author. Nothing in the thesis has been changed.

## Why

H (evaluation horizon and stall length) rests partly on old-model runs from 24 October. I (observation
depth and reward weights) is thin, because the weights and the discount were never swept. Both may be
stale or belong in another appendix.

## Files to view

Read in this order.

1. `thesis/Appendices/H.Horizon.tex` (PDF: `appendix/H_horizon/H.Horizon.pdf`). Look at the two figures
   `app_horizon_trace.png` and `app_horizon_gain.png`, whose captions say "earlier graph runs of 24 October".
   The table `tab:app:horizon` and the stall-length part are current.
2. `appendix/H_horizon/old_graph_runs_2026-10/` (the runs behind those two figures, old model).
   Figure code: `thesis-progress/scripts/images/appendix_measures.py`, `horizon_trace()` and `horizon_gain()`.
3. `thesis/Appendices/I.Reward.tex` (PDF: `appendix/I_reward/I.Reward.pdf`). Only the field-of-view table
   `tab:app:window` has data. Script: `appendix/I_reward/scripts/window.py`.
4. `thesis/Appendices/J.Training.tex`, to see whether I would fit in it.
5. `thesis/Appendices/overview.tex`, the table that lists every appendix.
6. Where the main thesis cites them: `Chapters/4.Implementation.tex` line 669 (`app:reward:method`),
   `Chapters/5.Experiments.tex` lines 330 and 418 (`app:horizon`), `J.Training.tex` line 22 (`app:reward`).

## Questions to decide

1. **I into J?** Both are training values. Proposal: one appendix, "Training setup".
2. **Can H's two figures be redrawn from current rows?** E and F rows all have horizon 10000. If yes, H is
   current and the old runs are not needed. If no, cut the two figures and keep the table and the stall part.
3. **Where does H go?** Keep as its own, or a subsection of E (both set the test protocol).
4. **Letters.** Merging shifts the letters. Every label goes through `tools/sync_xrefs.py --build`, and
   `overview.tex` and the folder names in `appendix/` follow. Keep the labels `app:horizon` and `app:reward`
   valid so the chapters still resolve.

## After the decision

Show a review PDF first if the change is large (`decisions/active/readability_review/`), then apply.
Update `appendix/README.txt`, `appendix/MANIFEST.txt` and the "Where in the zip" column.
