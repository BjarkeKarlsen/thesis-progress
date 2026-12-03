# RQ alignment tasks (2026-11-26)

From the review of main.pdf against the research questions (chat 2026-11-26).
Each task: an agent researches and drafts a section of the review PDF
`readability_review/rq_alignment/rq_alignment.pdf` (fragment `Tn.tex`, green new,
struck old, questions at the end). The author answers the questions. Then the change
is applied to the thesis one task at a time (they share `5.Experiments.tex`), with an
`[Axx]` tag and a GAPS entry. No thesis edits before approval.

## Decisions already taken by the author (2026-11-26)

- Keep four core RQs. No fifth RQ.
- RQ2: drop the higher load. RQ2 runs at the main load only, the load set from Token
  Passing (0.6 of its capacity under fixed storage). Revises [A131].
- The benchmark gets no Chapter 2 RQ. Its own question sits in its appendix section,
  plus one paragraph in Section 8.3.
- Replay the 16-agent test episodes to split blocked time into chosen and overridden
  waits (T7). Runs on the Lenovo after the fleet reward test and scale test. Ask before launch.
- Finish the benchmark as one complete shared set of seeds and conditions (T6).

## Answers so far (2026-11-26)

- X2 yes: delete the Regime 1 threat sentence, add "several training runs per rule would be needed".
- X3 yes: renumber the higher-load [A131] when its new GAPS entry is written.
- T1 Q4: the congestion-aware policies play the other sizes because that rule closes the loop,
  the coupling the thesis studies. Added to T1.tex item 7.
- X1 pending: author asked whether checkpoint 2 is too early (it is not: 1.87M of 2.02M steps).
- 2026-11-26 (later): author approved ALL suggestions (X1 checkpoint 2 everywhere, Q1 to Q42 as
  suggested). Agent numbers rechecked by rerunning the saved scripts: reproduce. thesis/ pulled to
  Overleaf (18f16fe). Applying T5, T2, T3, T1, T4 in that order (one agent, uncommitted), T8 in parallel
  (J.Training.tex only). T6 waits for the Lenovo reruns (centralised split, harness checks).
- T9, the zip (author): every run's data, traces and validation rows, plus the tested models.
  Build by script from a list, not by zipping ~/thesis_runs. Plus Appendix M (data and code).
- New: Table J.1 (chosen checkpoint per controller) is all TBD and lists untrained fleets 8 and 32.

## Tasks

| # | Task | Status |
|---|---|---|
| T1 | RQ3 rewording, motivation paragraph, mapping p. 51, "does not scale" claims p. 59 and p. 61 | research |
| T2 | RQ2 at the main load only: remove the higher load everywhere, paired congestion-aware vs demand contrast from existing rows | research |
| T3 | RQ1 (learned half "not estimable") and RQ4 answers, paired served-share intervals from existing rows | research |
| T4 | Discussion: messages sentence p. 61, waiting sentence p. 63 (drop), Pham and Bera p. 63 | research |
| T5 | Threats p. 64 (2000-step checkpoint) and p. 65 (one policy under every rule), contribution 3 p. 4, lock vs stall names | research |
| T6 | Benchmark: Appendix K section, Appendix D comparison, Chapter 8 paragraph, shared set to finish | research |
| T7 | Wait split replay (80 episodes, congestion-aware, 4 learned controllers, 20 seeds), then text | waits for the Lenovo |

## Verified facts the tasks can use

- Pham and Bera (arXiv 2309.10275v3) Table II, 80x80 density 0.1, success without
  crowd-aware reward vs full: 4 agents 75/85, 8 60/76, 16 47/57, 32 9/18, 64 3/9.
  Blocking is a loss term (Eq. 6), not a reward. Trained with up to 8 agents (Sec. V).
- Method p. 45: per step a forward move is best (+0.9), wait -0.2, override -0.7, away
  -1.1. Over a route a detour is cheaper than waiting. The step costs are Knippenberg's own.
- "One policy under every rule" (threat p. 65) is the dropped Regime 1 ([A114]):
  thesis-progress/results/dropped/regime1_fixed_trained/. Old 500k policies trained under
  fixed storage, played under fixed and congestion-aware, never demand. All intervals hold 0.
- Checkpoint mismatch: Table 8.4 with messages / congestion-aware uses checkpoint 3, the author
  chose checkpoint 2 (2026-11-23), the scale test plays checkpoint 2 (found by T1 and T3).
- GAPS.md has two entries tagged [A131] (embedding feedback, higher load).

## T10, the Implementation chapter (author 2026-11-26: "we need to fix this")

Chapter 7 is 1.5 pages while contribution 3 is the simulator. Gather the implementation parts from 8.1
(Table 8.3, training stages, warehouse construction) and Appendices D, J, K, L.4 into a 5 to 6 page
Chapter 7. Moved text keeps its wording. Also propose moving the distance label (5.7.2) to Method 6.3,
and a one-sentence Appendix G reason for "stored stock never moves". Review PDF first:
readability_review/implementation_chapter/implementation_chapter.pdf. Then apply after approval.

## 2026-11-27 status

T1 to T5 are in the thesis ([A147] to [A156]) and moved to `readability_review/done/rq_alignment_T1-T5/`. T6 stays in `readability_review/rq_alignment/` (benchmark, planned for Sunday 29 Nov). T7 waits for the Lenovo replay.
