# Large-map benchmark: two tasks (written 2026-11-29)

Both come from the large warehouse of Ma et al. (2017), Figure 6 (81 x 101 cells, 632 start cells,
50 tasks per step, 1000 tasks, 100 to 500 agents, seeds 0 to 4). Rows are in
`~/thesis_runs/bench_large/rows/` (kaggle_dec, kaggle_comm, kaggle_tp, pc; Lenovo rows in
`/root/bench_large/rows/lenovo.jsonl`, 19 of 20 on 2026-11-29). Table K.4 of Appendix K ([A159]) reports them.
Neither task is started. Nothing here is in the thesis. Both are for the author to approve before any run.

## Task A. Why do the learned controllers lose so much on the large map?

**What the rows show (mean service time, steps; Token Passing on the same tasks).**

| agents | Token Passing | decentralised | with messages |
|---|---|---|---|
| 100 | 370 | 1267 | 4280 |
| 200 | 228 | 718 | 3080 |
| 300 | 186 | 568 | 2444 |
| 400 | 170 | 525 | 1966 |
| 500 | 166 | 487 | 1813 |

- Service time splits as wait for an agent + travel + blocked. At 100 agents decentralised is about 990 + 180 + 100,
  so most of it is tasks waiting in the queue for a free agent, not the trips.
- Travel is 2.6 to 2.7 times Token Passing's (180 to 260 against 68 to 98), so agents detour.
- Blocked time is mostly chosen waits (90 to 100 steps, 800 to 1000 with messages). Overridden moves are 4 to 38.
  On the small map overridden moves were about two thirds. So the pattern differs from the small map.
- Not every run finishes. Decentralised leaves 5 to 9 of 1000 tasks open at the horizon 10000, with messages up
  to 195 (100 agents). Token Passing finishes all.
- With messages is worse than without on the large map. On the small map it was better.
- The policies are the 16-agent ones and never saw this map (6581 open cells, against about 370 in training).
  This is the untrained scale test on a much bigger map, so a drop is expected. How big and why is not known.

**What is NOT known.** The cause. The only guess so far (not tested, not in the thesis): with messages an agent
has far more neighbours than at 16 agents. There are no traces or replays of any large-map run.

**First reading of the traces (seed 0, 100 agents, horizon 6000, run 2026-11-29; traces in
`~/thesis_runs/bench_large_trace/traces/` and `lenovo_traces/`).** Not in the thesis.
- Token Passing: 96 to 97 of 100 agents move at every step, about 1.6 tasks finished per step, all 1000 done at
  step 883.
- Decentralised: only about 77 move early and 65 to 70 in the middle. 20 to 35 agents stand still with a task at
  every step (blocked time 200 to 310 task steps per 10 steps, almost all chosen waits, 5 to 40 overridden).
  About 0.43 tasks finished per step. Travel 178 against 68. 978 of 1000 are done by step 3000, then it crawls
  to 992 at 6000 with 92 agents free and 8 tasks open.
- With messages: only 42 to 55 of 100 move, 450 to 575 blocked task steps per 10 steps, about 0.1 tasks per
  step, 577 of 1000 done at step 6000. Travel 367.
- NOT a lock. No pair of neighbouring agents both stands still for 50 steps in either learned run (pairs 0, longest
  pair stand-still 104 and 71). So the loss is many agents waiting or wandering all the time, not a jam.
- The few agents that stand still for 50 steps or more (2 to 7 at a time, runs up to 153) stand alone, with
  3 or 4 open neighbour cells and none occupied. So these are single agents that choose to stay while holding a
  task. That is also the tail of the decentralised run (8 tasks open for thousands of steps).
- Seed 1 (decentralised 990 of 1000 done, with messages 566, same moving and blocked levels) confirms seed 0.
- **Most waits happen with nobody next to the agent.** Of the agents holding a task that stood still at a
  snapshot (from step 200), only 8 to 10 % have another agent on a neighbouring cell, in both learned arms and
  both seeds. Moving agents with a neighbour are 3 to 10 %. So the many chosen waits are not mostly an agent
  held back by a neighbour. Check: `look neighbours dec0`.
- **What this means for the reward argument (hypothesis, NOT established).** Discussion point 4(a) says the reward
  charges the stopped agent and not the agent in the way, so the blocker has no reason to move. The trace does
  not support that as the main cause here, because most waiting agents have nobody beside them. It does not
  rule it out either: only cells next to the agent were checked, one snapshot per 100 steps, and an agent may
  wait for a blocker two cells ahead. Also, the policies never saw this map, so standing still in free space may
  be an out-of-distribution habit and not a result of the reward. The same neighbour check on our own
  warehouse (16 agents, replays of the test seeds, `look`-style count) is what would test the reward argument.
  Until then write 4(a) as the argument from the reward design and the 16-agent blocked time, not from this map.
- What the trace cannot show: whether the waits are agents dithering back and forth. Positions are every 100
  steps. A window of per-step positions (say 200 steps in the middle of a run) would tell.
- Seed 1 (Lenovo) was still running at the time of writing. Check that it shows the same picture.

**Proposed steps (smallest first).**
1. (DONE for seed 0, see above.) One run each of decentralised and with messages at 100 agents, seed 0, with a position trace and the
   existing measures (`longest_pair_stand_still` from PR #216, blocked split, per-agent stand-still count). Use a
   shorter horizon (for example 3000 steps) and compare with Token Passing's trace of the same seed.
2. Where do the stand-stills sit: at workstations, in aisles, face to face, or spread out? Is there a lasting lock
   (finished stuck at 995 of 1000 suggests so)? Does the count of stand-still agents grow with time?
3. With messages: how many neighbours does an agent hear at 100 agents, against 16 agents? Does the message
   tensor or the row key (12 agent bits in the benchmark, see `bench_row_key`) change anything beyond size?
4. Compare the same policy on the small map at 100 agents of its own warehouse, if the question is "size of
   map" against "number of agents".
5. Write the answer as a short Appendix K paragraph, or keep it as a limit. No retraining (no time, and the
   thesis states that the 16-agent policies are the scale test).

**Cost.** A traced 100-agent run was about 24 min on Kaggle (decentralised, 10000 steps). Run it on the Lenovo
after the last `bench-large` run ends. Ask the author before using the PC.

## Task B. Why is our Token Passing 20 to 42 % faster than Ma et al. on the large map?

**What the rows show.** Service time, ours against Figure 7 of the paper: 370 / 463 (-20 %) at 100 agents,
228 / 330 (-31 %), 186 / 302 (-38 %), 170 / 289 (-41 %), 166 / 284 (-42 %) at 500. Seeds agree closely.
On the small map ours matches their Table 1 within about 10 % (mean 8 % faster).

**Already checked (2026-11-26 and 27).**
- Task rule: ours is the paper's (nearest task whose pickup and delivery end no other path).
- Release: 50 a step, all 1000 by step 19. Non-task endpoints are the fleet's starting cells, as in the paper.
- Start placement (100 agents, seed 0): random 375, top rows first 410, left side only 402 (paper 463). Explains
  up to about 35 of the 90 steps at 100 agents. Cannot explain a gap that grows with the fleet.
- A rough count (mean shortest path 58 between endpoints, about 3 paths per task at 500 agents) gives about 170
  against ours 166 and the paper's 284. The paper would need paths of about 95 steps.

**Candidates left (none tested).**
1. The map. The text says 81 x 81. Figure 6 is 721 x 581 px (ratio 1.24), so 81 x 101. A different map changes
   path lengths. Compare the cell counts the paper states with ours.
2. How the paper counts service time at 50 tasks per step (from release or from the first claim, mean over
   tasks or over agents, includes the queue or not). Read the definition in the paper again, word by word.
3. Whether Figure 7 really is service time in steps, or something close (makespan, or time per task). Our
   makespan range is 455 to 971, so compare that too.
4. Implementation details the paper does not give: tie-breaks in the task rule and in the path search, whether a
   free agent rests at its cell or moves to a non-task endpoint, and whether delivery counts when the agent
   arrives or when it leaves.
5. Whether the paper's Token Passing ran on a smaller time budget or a different tick (more than one move
   per step is unlikely, but the 8 % on the small map hints at a counting detail).

**First reading of the paper (2026-11-29, steps 1 and 3 below done in part). Not in the thesis.**
- Definition (Section 3.1): service time is "the average number of timesteps needed to finish executing each task
  after it was added to the task set". Ours is finish step minus release step, mean over finished tasks. Same.
  A task is finished at the delivery, and "executing" starts at the pickup (the task leaves the task set there).
  So candidate 2 (counting rule) is not the cause, unless the paper's own code differs from its text.
- Figure 7 is finished tasks per 100 step window, and it agrees with its own table. Reading the 100 agent curve
  by eye gives about 1007 tasks in all and a mean service time of about 470 (table 463). So candidate 3 (a
  different measure) is out too. The paper's runs really finished later than ours.
- The text says "81 x 81" (Figure 6 caption too). Figure 6 itself is wider than tall. 81 rows fit exactly (20 blocks
  of four rows plus one), and 101 columns fit 8 blocks, so 81 x 101 is a clean pattern and 81 columns is not
  (6 blocks give 79). So 81 x 81 looks like a typo for the height. Not proven.
- Shape of the curves, ours against the paper at 100 agents (ours from the traces):
  - Same plateau height at the start: ours 150 to 170 finished per window, the paper 130 to 140.
  - Ours first finishes a task at step 30 and has 55 finished at step 100. The paper's curve is still near 25 at
    step 100 and first rises at about 45. So agents in the paper need about 1.5 times as long for a first trip.
  - The paper's tail is long: about 110 per window from step 600 to 900, last task at about 1050. Ours drops
    after 700 and ends at 880 (makespan 899 averaged).
  - At 200 to 500 agents the paper's curves all follow one ramp up to step 150 whatever the fleet, then peak at
    only 200 (200 agents) to 300 (500 agents) per window. They end at about 750 for 500 agents, ours at 518.
- So the gap is not a counting difference. It is slower trips in the paper from the start, which grows with the
  fleet like a congestion effect. What can still explain it: map width (101 against some other width), where the
  agents start (the earlier test: left side only 402 against 463), and tie-breaks or the path search.
- Sources checked later the same day (arXiv 1705.10868 and the authors' slides `aamas17_slides.pdf`, slide 56):
  - The arXiv text is the same as the AAMAS text (same table, same "81 x 81"). The slides say the small map is
    21 x 35, which our pattern gives exactly (rows 1 + 4 x 5, columns 13 + 11 x 2), and the large map "81 x 81"
    again. The large map picture is the same 721 x 581 image. It shows 8 shelf blocks across, about 20 down, and
    agents in the double columns on BOTH sides. So our 81 x 101 map and two-sided starts match the picture. The
    map and "left side only" are very unlikely causes. (Not pixel counted today, the 2026-11-26 count stands.)
  - No code and no map file is published (author pages give the PDF and slides only). The map exists only as the
    picture. Hang Ma could be asked by email, the author's decision.
  - Left open by the paper: the order the token is given in ("while an agent that requests the token exists"),
    tie-breaks in the task rule and A*, and which of the 632 start cells hold the agents. Their A* only removes
    vertex and swap collisions. Ours also keeps the cell the step before and after, which is stricter, so it
    should be slower than theirs, not faster.
- Cannot be settled by reading. Next would be runs of our Token Passing at 100 and 500 agents (about 3 min each at
  100) on variants: starts on one side only, a narrower map, and the token order (id order against random).
  Ask the author before using the PC.

**Variant runs (started 2026-11-29 11:55 UTC on the Lenovo, author said yes, with this rule fixed in advance).**
- Script `thesis-progress/scripts/ma2017_variants.py` (copy at `/root/code/bench_trace/scripts/`), 100 agents, seeds
  0 to 4, five variants: base, order_reverse, order_random, starts_top, starts_left. 25 runs, about 4 to 6 min
  each on the one free core (niced, the training and replays use the other five). Rows
  `/root/bench_variants/out/variants.jsonl`, log `/root/bench_variants/run.log`. `base` must equal the benchmark rows
  (checked on seed 0 up to step 120: 55 finished at step 100, same as the trace).
- Rule: if one variant moves the mean service time by 10 % or more towards 463, check it at 500 agents. Report it
  only as "consistent with, not shown", since the paper does not say which choice it made. If none does, one line
  in Appendix K ("token order and start cells were varied and did not close the gap") and stop. No second round.
- Correction: our first finished task is at step 24 (seed 0), not "about 30". The review PDF v6 says 30. Fix it
  with the results.

**Proposed steps.**
1. Read the paper (`thesis-progress/papers/3091125.3091243.pdf`) again for map size, the service time definition
   and Figure 7's axes. Write down what it states and what it leaves open.
2. Count our map cells against any number the paper gives.
3. Recompute our own Token Passing rows with each alternative counting rule from candidate 2 (no new runs, the
   rows or a replay give start, claim and finish steps). See which reproduces 463 to 284.
4. Only then, if nothing explains it, say so plainly in Appendix K: ours is not a reproduction on this map, and
   the learned controllers are compared with our Token Passing on the same tasks only (already the wording of
   [A159]).

**Cost.** Mostly reading and counting. No Lenovo time unless step 3 needs a replay.
