# Reading list for 27 November

What to read, in what order, and what to answer. Write your answer in the **Answer** column
("ok" means take the suggestion). Each part at the end is one hand-off: give it to one agent once
its questions are answered.

All paths are from `thesis-progress/decisions/active/` unless they start with `thesis/`.

The reader has answer a lot of the answer in the tex where it start with a % and then the comment. Where X or x is set in the text here is confirm, but the other is d or D for discussion/argue with the reader for it they should go in or not. Then dash - is remove it

---

## Step 1. Check what is already in the thesis (about 45 min)

Today's changes are in the thesis files, **uncommitted and not on Overleaf yet**. Read them in
`thesis/main.pdf` and the appendix PDFs. Tags `[A146]` to `[A153]` mark every change in the `.tex`
files, and `GAPS.md` has one entry per tag.

| Where in main.pdf | What changed | Tag |
|---|---|---|
| 2.1, 2.2 | New RQ2 (main load only), new RQ3, motivation paragraph for RQ3 | A148, A150 |
| 2.3 | Contribution 3: only Token Passing gives a clean storage comparison | A147 |
| 8.1 | Table 8.1, the mapping paragraph (one paragraph for RQ1 to RQ4), stalls | A147 to A150 |
| 8.2 opening, RQ1 | Learned gain "cannot be measured", served share compared seed by seed | A149 |
| 8.2 Table 8.4 | With messages, congestion-aware is checkpoint 2: 0.78 (6). Bold removed for centralised | A149, A153 |
| 8.2 Table 8.5 | **Red cell**: lock count of with messages, congestion-aware. Waits for the lock replays | A149 |
| 8.2 Table 8.6 | New column: congestion-aware against demand under Token Passing | A148 |
| 8.2 RQ2, RQ3, RQ4 | Rewritten on paired contrasts | A148 to A150 |
| 8.2 Keeping up | Order times 700 to 1710 against 215 to 280 | A153 |
| 8.2 Costs | Long stage 25 to 55 hours | A149 |
| 8.3 Discussion | Messages sentence, van Knippenberg, Pham and Bera, "14 to 20 %" | A150, A152 |
| 8.3 Threats | Checkpoint threat corrected, Regime 1 sentence gone, lock vs stall | A147 |
| Appendix E | Higher load removed, RQ3 sentences fixed | A148, A153 |
| Appendix H | 31 of 240 runs stall | A147 |
| Appendix J | Table J.1 filled, Figures J.1 to J.3, Table J.2 hours | A151 |
| Appendix L | New paired table, 32/64-agent table, stall paragraph | A147, A149, A150 |

**Decide:** commit and push all of this to Overleaf? Answer: ______

---

## Step 2. Read the Implementation chapter proposal (about 30 min)

`readability_review/implementation_chapter/implementation_chapter.pdf` (12 pages).
Green is new, struck goes, blue is moved text with where it comes from.

| # | Question | Suggestion | Answer |
|---|---|---|---|
| I1 | Keep 7.1 to 7.4, add generator, training, evaluation, code and data as 7.5 to 7.8? | Yes | x |
| I2 | Decision-time explanation to 7.3, numbers stay in 8.2? | Yes | x |
| I3 | Profile numbers (93 % input, 3 % network) in Chapter 7? | Yes | d  | 
| I4 | Appendix D keeps only a pointer where its build steps were? | No, keep a 3 to 4 sentence summary so D reads alone | x, d |
| I5 | Table 8.2 (four warehouse sizes) stays in 8.1? | Yes | |
| I6 | Table 8.3 hardware | Write what ran: Kaggle mostly CPU (GPU only first part of five runs), Colab CPU, T4 and L4 | |
| I7 | Draw the pipeline figure? | No, text is enough | d,  |
| I8 | Keep the wait-split sentences in 7.2 and 7.7? | Yes (replay being set up) | X |
| I9 | Archive every saved checkpoint? | Yes, about 0.5 MB each | d|
| I10 | Leave the 2.4 GB warehouse tables out of the archive? | Yes, include the script that rebuilds them | X, but this has to be done for when we want to create the zip of the data. We should start to create a thesis appendix folder for where the code goes and where the logs and that data goes. This need to be noted down for session. |
| I11 | Evaluation code (131b6b1 + served counts) is on a branch, not main | Merge before hand-in (you open the PR), archive names the commit | Should be merged. I will |
| I12 | Say in 7.7 that the test samples each move from the policy? | Yes | d, should we not have presented it earlier as a training, val, test split and all of them are the same. And then here just refere to it again, Thhen state this with the val and test is important due to we know the performance on the same warehouse.  |
| I13 | "A zone keeps about five agents" gets "up to 64 agents"? | Yes | X  |
| I14 | Training total 500 or 520 hours? | 520 (measured) | X, or whow many GPU and CPU hours?  |
| I15 | Rename 5.7.2 "The current target", put the target in o_i(t) instead of the distance label? | Yes | X |
| I16 | Appendix G sentence ("stored stock never moves") in the Scope item? | Yes | d, yes if true but i thought it moved |

---

## Step 3. Read the cuts, Conclusion and abstract proposal (about 30 min)

`readability_review/cuts_and_conclusion/cuts_and_conclusion.pdf` (12 pages).
Part 5 is a placement table of the Problem Formulation (about 50 rows). Read the table, then the
three big moves A, B, C.

| # | Question | Suggestion | Answer |
|---|---|---|---|
| C1 | Conclusion opens Ch. 9 with one paragraph per RQ, before Future work? | Yes | |
| C2 | RQ1 answer: served shares, or only "cannot be measured"? | "Cannot be measured" plus one sentence: about 0.8 under congestion-aware | |
| C3 | Keep the sentence on where the one-lane locks sit? | Keep | |
| C4 | Memory both as a threat and in Future work? | Fine, one point in two roles | |
| C5 | Abstract names Token Passing and the 14 to 20 % gain? | Yes | |
| C6 | Formal learning problem (5.8) to Appendix C? | Yes | |
| C7 | Training objective J(θ) to the Method? | Yes | |
| C8 | Cut the table of what each controller sees? | Yes | |
| C9 | Does o_i(t) move with the distance label? | No, stays in the PF with the target (I15) | |
| C10 | "One agent per workstation at a time" to the Token Passing section? | Yes | |
| C11 | The Part 5 placement table: which rows do you disagree with? | (list row numbers) | |

---

## Step 4. Two small questions on today's fixes

| # | Question | Suggestion | Answer |
|---|---|---|---|
| S1 | Order-time range: "700 to 1380, and 1710 on the one seed section-based keeps up under demand storage"? | Yes | |
| S2 | Remove the last bold in Table 8.4 (section-based, demand), so the table has none? | Yes | |

---

## Step 5. Check the Lenovo runs

Set up today, details in `~/thesis_runs/rq_followup_2026-11-26/README` (status command there).
They start only after the fleet reward test on the Lenovo is done.

- [ ] 3 lock replays (with messages, congestion-aware, checkpoint 2), fills the red cell in Table 8.5
- [ ] T7 wait split replay, 80 episodes, 6 to 10 h
- [ ] T6 centralised benchmark reruns (30) and two harness checks

---

## Hand-offs, one agent each (after your answers)

Order matters: A and B both edit 8.1 and 8.2, so A goes first and B after it. The others can run
beside them.

| Part | Agent task | Inputs | Waits for |
|---|---|---|---|
| A | Apply the Implementation chapter | implementation_chapter.pdf + answers I1 to I16 | your answers |
| B | Apply the cuts, Conclusion, abstract and PF moves | cuts_and_conclusion.pdf + answers C1 to C11 | Part A done |
| C | Small fixes S1, S2 | this file | your answers |
| D | Lock count into Tables 8.5 and L, redraw `fleet16_seeds.png` | lock replay rows | lock replays |
| E | Wait split into Results and Discussion ("Why the learned controllers fall behind") | T7 rows | T7 replay |
| F | Benchmark: apply T6 (Appendix K section, Appendix D comparison, 8.3 paragraph) | `readability_review/rq_alignment/T6.tex` + reruns | T6 reruns |
| G | Zip and archive script (Appendix/7.8 "code and data") | answers I9 to I11 | near the end |
| H | Commit and push to Overleaf | everything above you approved | your go |

Background, if needed: `rq_alignment_tasks.md` (all decisions so far) and
`readability_review/rq_alignment/rq_alignment.pdf` (the applied T1 to T6 drafts).
