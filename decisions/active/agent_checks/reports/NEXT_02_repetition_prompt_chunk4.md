Paste `common_rules.md`, then `02_repetition.md`, then this. Written 2026-12-16 after partial 3 and the apply A273.

You continue check 02 (repetition). Read first, in full: `reports/2026-12-16_02_repetition_partial1.md` (F01 to F27), `partial2.md` (F28 to F40) and `partial3.md` (F41 to F52), including "Settled by the author", "Checked and kept", "Not checked" and, in partial 3, "Extensions of earlier findings" and "For the final merge". Do not repeat their findings. Do not use background agents or sub-agents. Do not edit, move or delete any thesis file. Do not run a build, git, or `merge_reports.py`. Work one appendix at a time. Write the report with the Write tool to `reports/2026-12-16_02_repetition_partial4.md` in the format of `partial3.md` (header, counts, clusters table, settled items, findings F53 onwards with Severity, Where, Quote, Problem, Why it matters, Fix, Kind, Status: open, then "Checked and kept", "Not checked", "Belongs to another check"). When your context is nearly full, stop, say what you covered, and write the prompt for the next agent.

## Rules the author set today (2026-12-16), they decide every fix

1. The thesis holds the decision and the reason for it. The appendix is extra detail and points back. When a sentence is said in the thesis and again in an appendix, the thesis copy stays and the appendix copy becomes a pointer or goes. Where a number matters to the thesis, the thesis states it and the appendix keeps the table only.
2. Cut a repeat only when the reader still understands without it. If the cut would lose the meaning, keep it and say why in "Checked and kept".
3. The Background says no sentence of the form "the thesis takes X from this system". The Problem Formulation points back only, never forward.
4. Each appendix is its own paper (Summary, body, Conclusion). Judge repeats between an appendix and the main text. Inside one appendix, report only when the middle text tells the Summary a third time.

## Applied already (A273, A274), do not report again

- The same-values reason now lives in the Setup, Values. The checkpoint rule lives in the Setup, The checkpoint. The two training stages live in the Setup, Two stages. The reason for the congestion weight lives in the Method (Congestion-aware storage). The reorder counter reasons live in the Setup (How many pallets arrive).
- Appendix H, G and E were already cut to point at those (F41, F42, F44 to F46, F48, F49).
- The well-formed definition and figure stay in the Background. Appendix D will lose its copy (F10, decided). Report only if something else in D repeats the Background.
- The drop from validation to test is 0.25 (the table of Appendix H), already fixed in the Discussion.
- Do not report anything the partials list as settled (A179, A249 to A252, A258, A259, A262, A264 to A269).

## Scope of this chunk

Read in full: `thesis/Appendices/I.Checks.tex`, `J.Results.tex`, `D.Warehouses.tex`. Read `E.StorageValues.tex` and `F.Horizon.tex` outside the lines already quoted in partial 1 (F11, F13, F14, F15, F18, F25, F26). Line numbers moved after edits today. Check every line with `grep -n` before you quote it.

Then run a near-duplicate script (python3 -I, strip comments and maths, sentences of 7 words or more, word 4-grams, overlap 0.3 or more, drop pairs within 6 lines of each other). Write it fresh in your scratchpad directory, the old copy is gone. Run it from `thesis/Appendices` on the appendix files against `../Chapters/5.ExperimentalSetup.tex` and `../Chapters/5.Results.tex`. Read every pair it reports.

Look in particular for:
- the warehouse and order design told in D and in the Setup (F14, decided as author decision, give the home and the cut);
- the safety stock fix told in D and E (F13);
- the numbers of the Results tables told again in J (F11, F15), the Results keep the findings, J keeps the table;
- Token Passing checked against Ma et al. in I and in the Discussion and Related Work (F18);
- the keep-up check and the served share defined in I, J and the Setup (F02);
- the lock and stall definitions in F, I and J (F04);
- the same fix told as a story in two papers (F13), where only the final value matters for the thesis.

If you have room after that: `4.Method.tex` lines 138 to 239 (storage rules), the section-based and decentralised subsections, and the tail after the last section; `G.Reward.tex` lines 60 to 135; `B.Parameters.tex` lines 25 to 101; `H.Training.tex` lines 270 to 335; `A.Notation.tex`.

When a finding of an earlier partial gets another place, write "add to Fxx" with the place and do not write a new finding.

## After this chunk

The author will run the final merge (`merge_reports.py 02_repetition`) and the hand-written final report. Do not do either. End your reply with the counts, the largest new clusters, and what you did not check.
