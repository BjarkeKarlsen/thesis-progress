# Prompt for the Results session

Paste this whole file into a fresh Claude Code session started in `/home/bjarkek/Documents/thesis`. Written 2026-12-18. Hand-in is 5 January 2027.

## What this session is

The author reads the **Results chapter** (`thesis/Chapters/5.Results.tex`, printed as chapter 7) as the reader would, and Claude checks it and fixes it with them, one problem at a time. Afterwards the author reads the Discussion and the chapters after it in their own sessions. In this session you do not edit the Discussion, Related Work or the Conclusion. You record what a Results change means for them.

## Read first, in this order

1. `thesis-progress/decisions/active/HANDOVER_placement_workflow_2026-12-18.md`. It holds how the author and Claude work (one problem at a time, plain words with full context, check the facts first, exact old and new text, a temporary copy, a green and red comparison PDF, merge only on the author's word, backup, log, moves file) and how a text is tested as a reader. Work that way. Do not change, build or move any file before the author has said so.
2. `SESSION_CONTEXT.md`, the NEWEST 2026-12-18 block.
3. `thesis-progress/decisions/active/placement_map.md` (what each chapter is for, the tests, the training rows).
4. In `thesis-progress/decisions/GAPS.md` the entries A281 to A287. They are what changed in the Method, Implementation, Setup and Discussion that the Results must agree with.
5. `thesis-progress/decisions/active/agent_checks/reports/2026-12-17_03_red_thread.md` for the findings that touch the Results.

## What the Results must agree with (from the Setup, changed today)

- The **result** is the order service time for a fleet that keeps up, and the served share for a fleet that falls behind.
- The other measures either **explain** a result (where the time goes in three parts, orders finished, crowding, put-away time) or **guard** against a wrong reading. The guards are the keep-up check, backlog, lost units, stalls and locks. They now sit in the Setup section How a condition is judged, after the keep-up check. The paragraph titles are unchanged.
- Training is told in the Setup (Algorithm `alg:training`, the two stages with the reason, the equal budget) and the limit is in the Discussion (One training run per rule, trained on top of a first run).
- A suggestion of mine, not a decision: the Results could follow the same order, the answer first, then the explanation, then the guards. Ask the author before restructuring.

## How to read a section with the author

For each section of the Results, in this order, one at a time:
1. Say in plain words what the section claims and which question it answers (RQ1 to RQ4 of the Introduction).
2. Check each number and each direction ("rises", "falls", "about equal") against the appendix table it comes from (mostly Appendix J) and say what you could not check. Number checks against sources are also check 13 (`agent_checks/13_number_readiness.md`), do not repeat it, only flag.
3. Check that a reader who has not opened an appendix can follow it. Every term is defined earlier or at first use. Every table or figure is introduced with the reason it is shown.
4. Find repeats (a finding stated again in the Discussion or the Conclusion) and wording stronger than the evidence ("shows", "proves", "robust").
5. Propose the exact change, wait for the author's answer.

## Known open items for the Results

From the red thread check (find each quote again, the line numbers have moved):
- The relative gain between controllers has nothing to compare, because only Token Passing keeps up (finding F02).
- RQ3, the scale result, has no table or figure in the Results (F04).
- Design details sit in the Results, and the Setup does not mention 128 agents although the Costs part and the Conclusion use them (F09).
- Results appear in the Setup (F10), for example the interval of "3 to 6 points" and the trip range of a shelf.
- The Results end without a hand-over to Related Work (F12).
- The Conclusion's RQ1 ordering of the controllers is wider than the table (F14, the Conclusion is not edited here).
- Section 7.3 mixes two questions (F15).

New from today:
- The Training paragraph says several runs are still rising at 2 million steps, "among them the centralised controller under fixed and demand storage". The Discussion now says that 7 of the 12 chosen checkpoints are at 1.87 million steps or later. That includes the decentralised controller with messages under fixed and demand storage. Check the curves and make the Results agree.
- Question 1 asks for the gain in service time per controller, but only Token Passing keeps up, so for the learned controllers it is answered in served share. The author said this wording is settled with the Results. Propose how the Results should say it, and what it means for the Introduction's Question 1 and the Conclusion.
- A sentence in the Results should say, in plain words, which of the many numbers carry the argument, so the reader is not left with twenty measures for no reason.
- The other session's `thesis/Chapters/5.Results_tmp.tex` holds two sentences the Results lack: every policy serves more after the long stage than after the first, by 0.10 to 0.44 on the 20 test seeds (Table `tab:app:firststage` in Appendix H), and the timing runs were made on one PC (Table `tab:exp:compute`). They match rows T09 and T21 of the placement map. Do not touch the file. Ask the author whether to bring the two sentences in, and write them as an ordinary change.
- Three references are undefined in the main build, `tab:app:firststage`, `tab:app:scalecap` and `tab:app:lockslayout`. The labels exist in Appendices H, I and J and `sync_xrefs.py --build` does not pick them up. Find out why. The Results or the Discussion point to them.

## Cross effects to record, not to edit

Keep a short list for the author of anything in the Results that changes what the Discussion, Related Work or the Conclusion must say. Do not edit those chapters.

## Warnings

Another session's temporary files are in `thesis/Chapters/` and `thesis/Appendices/` (`4.Implementation_tmp.tex`, `5.ExperimentalSetup_tmp.tex`, `5.Results_tmp.tex`, `5.Discussion_tab_tmp.tex`, `H.Training_tab_tmp.tex`, `I.Checks_tab_tmp.tex`, `J.Results_tab_tmp.tex`) and hold unmerged work. Do not delete or edit them. The author will take them in another session. No sub-agents unless the author says so in the message. Never commit or push. The main text is about 86 pages against a limit of about 60, every addition should replace something.
