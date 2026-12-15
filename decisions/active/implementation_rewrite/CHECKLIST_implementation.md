# CHECKLIST_implementation.md

Old file: `implementation_old.tex` (read-only, never edit). Live file: `implementation.tex`, a link to
`thesis/Chapters/4.Implementation.tex`. Ledger: `LEDGER_implementation.md` (70 rows, made by
`ledger_extract_impl.py`). Same process as `../method_rewrite/`.

## Rules for the agent
- Nothing in `thesis/Chapters/` changes until the author has answered the decisions below and said "start".
- One section per session. Draft, update this file and the ledger, build, report, STOP. Continue only when the author writes "next".
- Tick `drafted` and `built` yourself. Only the author ticks `reviewed`.
- Every ledger row needs a decision (KEPT, MOVED, CUT) before the chapter counts as done. Never write the ledger by hand
  except the decision and location columns. Row count stays 70.
- Anything marked NEEDS AUTHOR stays a TODO in the text until the author answers.
- A moved paragraph keeps its wording and its reasons (author rule). A cut is listed in the ledger with the reason.
- The Implementation holds how the model was built and run. The model is in the Problem Formulation and the Method, the
  experimental choices and the values are in the Experiments and the appendices, results are in the Experiments. No run
  outcome here.
- The Problem Formulation and the Method point back only. The Implementation may point back to them in words, and
  forward to the Experiments only to say where a value is set.
- Tags: ADD new text, FIX change existing text, SHORTEN, MOVE to another place, CUT delete, KEEP unchanged apart from term fixes, CHECK or VERIFY look it up in the code.
- Check every claim against `slap-mapd-coupling` (the code decides from the results phase on).
- Tag changes `% [Axx]` in the chapter and add an entry to `GAPS.md`.

## What the chapter must give (the test for every row)
1. The parts of the software and how they fit, so the reader can find the model in the code.
2. What the model leaves open and the code decided, with the reason (ties, padding to a cap, the action slots).
3. Evidence that the code is the model (rule checks, the reproduction of Ma et al.).
4. Reproducibility (seeds, streams, settings, what is logged and that the tables come from the rows alone).
5. The stack (software, hardware) and how training and the tests were run.
6. Where the code and data are.

## Author decisions (fill in before starting)
- [x] D1 How wide is the chapter. (a) Lean, engineering only: parts, checks, reproducibility, the network as built, training as run, code and data. Generator, evaluation protocol, Token Passing and the cost analysis move out. (b) As now, regrouped, with the repeats cut. I recommended (b+), see the review PDF `review_implementation_outline_2026-12-09.pdf`. Answer (author, 2026-12-09): (a), with a small adjustment so that the warehouse generator stays. The chapter is engineering only and the generator is part of how the simulator is built.
- [x] D2 The warehouse generator (L015 to L025). Stays (A157 put it here, how a warehouse is built is how the simulator works), or the shape of a warehouse goes to the Experiments setup and only the coding stays. Answer (author, 2026-12-09, read from "a with a small adjustment so it fits for the warehouse as well"): it stays. NEEDS AUTHOR to confirm the reading, and whether the sizes and the number of blocks (the experimental choices) are said only in the setup, the generator part pointing to them.
- [x] D3 Token Passing (L042 to L046). Under (a) it leaves the chapter. Where to: the Experiments as the baseline, or a short section at the end of the Method. The Method rewrite made it a reference planner and not a controller (A191) and has no section on it. The label `sec:impl:reference` is cited 8 times (Discussion, Experiments, Appendix D). Answer: Author, 2026-12-09: yes, to the Experiments as the baseline. The author asked if Token Passing is part of how the warehouse was created. Partly. The generator builds warehouses that meet Token Passing's structural conditions (well-formed MAPD instances, Appendix D) and a Token Passing load sweep sets the load of each fleet (Experiments, Appendix E). The planner's own rules do not shape the warehouse. So the sentence on well-formedness stays in the generator part (L024, L287 to L289 of the old file), the rules of the planner move.
- [x] D4 Evaluation (L063 to L067). Under (a) it goes to the Experiments setup. The seed split is there already, so the test procedure (validation, sampling from the policy, the replay of the orders) is added to it. Confirm. Answer: Author, 2026-12-09: yes.
- [x] D5 Computational cost (L047 to L054). Under (a) how decision time is timed (L048) can stay with the simulator, the reasons for its growth (L049 to L054) go to the Experiments (where it is measured) or the Discussion. One label, `sec:impl:cost`, is cited once. Answer: Author, 2026-12-09: yes, the reasons for the growth go to the Experiments, how decision time is timed stays.
- [x] D6 Training (L055 to L062). Under (a) PPO, the seeds, the episode cut and the warm start (L056 to L060) go to the end of the Method (Learning) and the runners, the stack and the machines (L056 first part, L061, L062) stay. Confirm. Answer: Author, 2026-12-09: yes.
- [x] D7 "How standing still is read" (L029 to L032) is part of the definition of the storage rule. Move to the Method (Storage rules) or stay. The tie rule (L033) stays. Answer: Author, 2026-12-09: yes (to the Storage rules in the Method).
- [x] D8 Logging. Fold "What is logged" (L012 to L014) into "Correctness and reproducibility", two or three sentences and the pointer to the appendix. Answer: Author, 2026-12-09: yes, as in the review PDF. The backlog sentence and the override flag sentence stay in the folded text for now (item 1.4).
- [x] D9 Order of the sections. Parts first, then verification, then the generator, then the controllers, then training, evaluation, code and data (as now), or the generator after the controllers. Answer: Author, 2026-12-09: yes, and "use the best order". I first kept the order as it was, then changed it the same day. Order now: 6.1 The warehouse generator, 6.2 The simulator, 6.3 The controllers as built, 6.4 Training, 6.5 Evaluation (leaves for the Experiments), 6.6 Code and data. Reason: the simulator part names the warehouse streams ("the warehouse each have one") and "once per warehouse" before a warehouse is made, so the generator, where a warehouse is first made, comes first. The simulator then plays on it, the controllers act in its routing stage, training follows from the controllers, code and data come last. The checklist headings below keep the old part names, the order in the chapter is the one above.

## 6.0 Chapter opening
- [ ] 0.1 FIX: the opening says what the chapter gives, in the order of the sections, in one paragraph (now it says what the simulator does and points to the setup).  (from: L002)
  - drafted [x]  built [x]  reviewed by author [ ]  note: new opening, [A228]

## The simulator (now 6.2: parts and order of a step, correctness and reproducibility, logging)
- [ ] 1.1 FIX: the parts of a step named once, the pointer to the loop figure checked (the log is written in stage 5, A197).  (from: L006, L008)
  - drafted [x]  built [x]  reviewed by author [ ]  note: conflict resolution pointer in words, stray comment text removed. The stage-5 pointer to the loop figure is unchanged, check against fig:methodloop is still open
- [ ] 1.2 CHECK: "all agents move at the same time ... choose in turns" against the code, and the reward-last sentence.  (from: L007, L008)
  - drafted [x]  built [x]  reviewed by author [ ]  note: turns checked against training/env.py (centralised one turn per agent, section turn k holds the k-th robot of every zone, decentralised one turn for all). The reward-last sentence not checked
- [ ] 1.3 FIX: fold "What is logged" into "Correctness and reproducibility" (D8). Keep the claim that the tables and figures come from the rows alone, and the pointer to Appendix `app:repro`.  (from: L012 to L014)
  - drafted [x]  built [x]  reviewed by author [ ]  note: folded into 6.1.2, label sec:impl:logging kept on it, xrefs synced
- [ ] 1.4 MOVE: the override flag sentence to the measures (Experiments setup) or keep one clause here.  (from: L014)
  - drafted [x]  built [x]  reviewed by author [ ]  note: author 2026-12-14: apply in the appendix. Backlog sentence cut (app:repro:logged already says it), override sentence added to app:repro:logged, both gone from 6.2, [A235]
- [ ] 1.5 CHECK: random streams, the hard-rule checks and the reproduction of Ma et al. against the code and `app:repro`.  (from: L010, L011)
  - drafted [x]  built [x]  reviewed by author [ ]  note: the streams of the orders, docks, put-away and the per-agent draw confirmed in multi_agent_env.py and training/policy.py. 2026-12-14: checked against the code and applied, [A236]. Stage numbers, stage 5 logging, reward last and the streams hold. Hard rules and the stream list cut from 6.2, the per-agent draw stays. app:repro:checks clause fixed

## The warehouse generator (now 6.1, D2). The distance table is said in the generator and in the parts of a step (L025, L006), say it once
- [ ] 2.1 KEEP or MOVE per D2. Check against `instances/generator.py`. The figure `impl_warehouse.png` follows the viewer style.  (from: L015 to L025)
  - drafted [x]  built [x]  reviewed by author [ ]  note: kept, checked against _build_v2 and configs/fleet_16. Four differences fixed: the lanes carry no leaf (the outer aisles do), the workstations come in groups of four, the docks are on the left wall, and the Token Passing sentence comes in. Not checked: the four steps to a lane
- [ ] 2.2 FIX: say what the Experiments set (sizes, how many blocks) and what the generator fixes (the shape).  (from: L016, L017)
  - drafted [x]  built [x]  reviewed by author [ ]  note: the size is said as following from the number of agents, given in the setup, no value in the part

## 6.3 The controllers as built
- [ ] 3.1 KEEP or MOVE per D7 (standing still). The tie rule and the storage period stay. Check `eq:standstill` against the code.  (from: L028 to L034)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 3.2 FIX: the network part gives sizes and engineering only, the design is in the Method. Check the nine numbers per vertex, the widths and the weight counts against `models/gnn_encoder.py` and `base_model.py`. The Method now says five features, the code has nine columns (five role flags), say so once.  (from: L036 to L041)
  - drafted [x]  built [x]  reviewed by author [ ]  note: [A241] opening and the table `tab:impl:parts` rewritten, widths and the weight counts checked against the code. Padding sentence on messages not checked
- [ ] 3.3 KEEP, MOVE or CUT per D3. If it stays, the reason for Token Passing and not Token Passing with Task Swaps is a design reason, say where it is told once.  (from: L042 to L046)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 3.4 KEEP or SHORTEN per D5. No measured number here.  (from: L047 to L054)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:

## 6.4 Training (D6)
- [ ] 4.1 KEEP or MOVE per D6. Check the runners, the episode cut, the checkpoint interval and the warm start against `training/` and the configs.  (from: L055 to L061)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 4.2 CHECK: the table of machines and the software versions against `RUNS.md` and the environment files.  (from: L061, L062)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:

## 6.5 Evaluation (D4)
- [ ] 5.1 KEEP or MOVE per D4. The seed split is said once, in the setup. This part points back to it.  (from: L063 to L067)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:

## 6.6 Code and data
- [ ] 6.1 CHECK: the commands (`simulate`, `train`, `resume`, `evaluate`, `sweep`), the configs folder and the archive list against the repository. The archive is not built yet.  (from: L068 to L070)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:

## Final check
- [ ] Every ledger row decided. Every label of the old chapter still defined or moved (also `\myfig`, and the labels the Method and the appendices point to: `sec:impl:steps`, `sec:impl:validation`, `sec:impl:logging`, `sec:impl:generator`, `sec:impl:storage`, `sec:impl:network`, `sec:impl:reference`, `sec:impl:cost`, `sec:impl:training`, `sec:impl:evaluation`, `sec:impl:code`, `tab:impl:parts`, `tab:impl:networksize`, `tab:exp:compute`, `fig:impl:warehouse`).
- [ ] `python3 tools/sync_xrefs.py --build` after a change of label. No unresolved `\ref`, no multiply defined label.
- [ ] The Introduction outline and the Terminology page still describe the chapter. Check the sentence "describes how the simulator and the controllers were built and run".
- [ ] Style: short sentences, no dashes, no colons or semicolons joining clauses, UK spelling, one name for one idea.
