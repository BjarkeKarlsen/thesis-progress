# Results restructure, text that leaves the chapter (A264 draft, nothing applied)

The draft is `thesis/Chapters/5.Results_tmp.tex` and `5.Discussion_tmp.tex`. The diff PDFs are `thesis/pdf/5.Results_diff.pdf` and `5.Discussion_diff.pdf`.

## R1 The position traces of the locks

To: Appendix J, in the section with the lock table (`tab:app:locks`), wording unchanged. It is an analysis of causes, not a result. Original lines 262 to 270 of `5.Results.tex` of 2026-12-16.

```latex
The position traces of 8 replayed episodes show where the locks sit. They
hold 367 pairs of neighbouring agents that stood still for 200 steps or more,
and two episodes, one at 32 and one at 64 agents, hold 284 of them. In four
pairs out of five, one agent waits for a vertex the other holds while the
other is bound elsewhere. In one pair out of seven the two face each other.
About half of the agents stand at a workstation, a shelf or a dock, or next to
a workstation, and the rest stand in the aisles. % [A136]
```

## R2 Why decision time grows with the fleet

To: the Discussion, first section, as a new paragraph, six paragraphs unchanged apart from the first sentence. Already in `5.Discussion_tmp.tex`.

## R3 The sentence on how Token Passing plans

To: the Discussion, in What was expected, after the sentence on closing the loop. Already in `5.Discussion_tmp.tex`.

## R4 Pointer to repair at the merge

Appendix J says the lock is "defined in Chapter exp:results" (line 230). The lock is defined in the setup, so it should point to `sec:exp:setup`.

## Cut, not moved

- The old opening recap and the closing recap of Costs (repeats of the findings).
- The paragraph Paired by seed, as a paragraph. Its caution is one sentence in RQ1 (pointing to Warm-up and pairs of the setup), its three numbers are in the table.
- The lost-unit shares of the section-based, centralised and messages controllers, they are in Table `tab:app:lost:16` of Appendix J.
- The intervals of RQ2 and RQ1, now in two tables copied from Table `tab:app:paired:16` (Appendix J).
