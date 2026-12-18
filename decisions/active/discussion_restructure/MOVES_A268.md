# Discussion restructure (A268 draft, nothing applied)

Drafts: `thesis/Chapters/5.Discussion_tmp.tex` and `5.RelatedWork_tmp.tex`, diff PDFs `thesis/pdf/5.Discussion_diff.pdf` and `5.RelatedWork_diff.pdf`. The script that builds them from the current files is `discussion_restructure.py` in this folder (it works on line numbers, so only while the Discussion is unchanged).

## Where each old part went

- Chapter opening (the retell of the Results) and the section What was expected and what was found: cut, hypotheses are not in the thesis (author). Kept from it: Why adaptation helps (now Why demand storage helps), the sentence that Token Passing plans each path ahead (into the closing-the-loop paragraph), the two reasons for the controllers (paragraph The controllers), the window of the decentralised controller (Scale), the load assumption (one sentence in the Limitations paragraph on the warehouses and the load).
- Why the learned controllers fall behind (241 words): three paragraphs (Locks and long waits, Waits of one agent, Training length).
- What could have been done differently: three paragraphs in the first section, plus Longer test runs.
- The congestion-aware rule: section Demand storage and closing the loop, same paragraphs.
- Scale and messages (new section): the Threats items on training at 16 agents only and on the distance label, the sentence on the window, and the sentences on messages from The network was set once.
- Why decision time grows with the fleet: its own section, text unchanged.
- What the model leaves out, Choices that shape the results, Threats to validity: one section Limitations in three parts (The model, The method and the training, The experiments). Labels `sec:disc:model`, `sec:disc:design` (cited by the Method), `sec:disc:threats` are on the three parts.
- Relation to earlier work: moved to Related Work as the section How the results compare with earlier work, label `sec:rw:compare`. One change, "the Token Passing of this thesis" says "the Token Passing used here".

## Limits that were said more than once, now said once

- Stored stock never moves: the paragraph and the Threats item are one paragraph.
- One training run per rule: the paragraph One policy per storage rule and the Threats item are one paragraph. Why the rise is not proof keeps its own first reason.
- Token Passing chooses its own tasks: the Threats item is cut, The assignment rule is fixed says it.
- The storage values set by sweeps of Token Passing: one sentence in The warehouses and the load are set from Token Passing.
- The policies were trained at 16 agents only: in Scale.

## Numbers that appear first in the Discussion and have no table in the thesis (author to decide)

80 to 321 steps and 9 to 16 (longest stand-still of one agent), 10 to 24 and about 2 steps per pick (standing-still time), 0.66 to 0.80 and 0.63 to 0.76 (the retrained policies), 0.04 to 0.08 (owed shipments), 0.06 to 0.26 (validation against test), 14 and 27 per cent and 5 of 20 (warehouses with a lock-prone layout). They come from checked entries of `GAPS.md` (A112 for the shipments, A136 for the locks, A149 and the long-training entries for the rest) and from result files in `thesis-progress/results`, not from any table in the thesis. Options: a small table in the Results or Appendix J, or cut the number and keep the statement.
