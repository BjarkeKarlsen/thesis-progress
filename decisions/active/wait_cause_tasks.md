# Why the learned controllers wait on the large map (tasks, written 2026-11-29)

Nothing here is started or in the thesis. Read with `trace_tasks.md` (section "T-7 RESULT", hypotheses H1 to H5)
and `bench_large_tasks.md`. Reward code: `slap-mapd-coupling/src/slap_mapd_coupling/environment/reward_function.py`
(matches the thesis, Implementation chapter, "What an agent is rewarded for").

## STATUS 2026-11-29 (code for W-1 and W-2 written, uncommitted, no runs yet)

Worktree `~/worktrees/wait-probe`, branch `feat/greedy-wait-probe` (from `feat/trace-every-run`, so the phase 1 runs in
`bench-learned` and `served-pair` are untouched). Changes: `ModulePolicy(module, device, greedy=False,
on_probabilities=None)` in `training/policy.py` (greedy takes the most likely legal slot, ties to wait; the callback
gets `t, agent, p_wait, slot, n_legal` and only reads), passed through `run_learned` and `evaluate_run.play`.
`scripts/ma2017_large_trace.py` has `--greedy` and `--wait-log` (writes `wait_<name>_<map>_<agents>_<seed>.csv.gz`).
Test `test_greedy_takes_the_most_likely_legal_slot_and_sampling_stays_the_default` and 3 older policy tests pass
(run `PYTHONPATH=src ~/.venvs/rl/bin/python -m pytest tests/unit/test_policy.py -k ...`). The 16-agent replay takes the flags in a copy, `~/thesis_runs/traces/replay_trace_probe.py`
(`--greedy`, `--wait-log`, `--no-trace`; run with `PYTHONPATH=src` from `~/worktrees/wait-probe`; `replay_trace.py` itself is left
alone because the running phase 1 jobs call it). **Checked 2026-11-29 16:50:** sampled replay of seed 200000, decentralised congestion-aware checkpoint 10, with `--wait-log`
(output `~/thesis_runs/traces/probe/`) repeats the phase 1 row in all 71 shared fields. Only the timing differs, and the new code
adds two fields (`mean_blocked_chosen_time`, `mean_blocked_overridden_time`) that the phase 1 code did not have. So the flags
change no result. First reading of the log (16-agent warehouse, 160000 agent-turns, idle agents included): mean probability of
wait 0.064, chosen waits 6.3 %. The large-map smoke run (20 agents, 300 steps) gave 0.25, not like for like (different
length, idle agents), so only a pointer to H2. Earlier plan was: First run: sampled with `--wait-log` on seed 200000 of
decentralised/congestion_long checkpoint_000010, and check the row equals the phase 1 row (only timing may differ). Smoke run only (decentralised, congestion-aware checkpoint 10, large
map, 20 agents, 300 steps, includes agents without a task): sampled mean p_wait 0.25 and 25 % of slots wait, greedy 48 %
of slots wait. So greedy waits MORE, which points away from sampling noise (H3) and toward the policy preferring to wait
there. One short run, not a result. Full runs wait for the PC (phase 1 extra unit).

## W-1 and W-2 RESULT, large map (read 2026-11-29 17:15, seed 0, 3000 steps, checkpoint as in T-7; files `~/thesis_runs/traces/w1/`)

Shares are over all agent-turns (idle agents included). `finished` = tasks done of 1000 released.

| run | mean p(wait) | turns with p(wait) > 0.5 | waits chosen | finished |
|---|---|---|---|---|
| decentralised 20, sampled | 0.35 | 31 % | 35 % | 239 |
| decentralised 20, greedy | 0.49 | 51 % | 68 % | 21 |
| decentralised 100, sampled | 0.28 | 24 % | 28 % | 978 |
| decentralised 100, greedy | 0.43 | 42 % | 70 % | 136 |
| with messages 20, sampled | 0.33 | 17 % | 33 % | 98 |
| with messages 20, greedy | 0.36 | 19 % | 87 % | 21 |
| with messages 100, sampled | 0.46 | 39 % | 46 % | 352 |
| with messages 100, greedy | 0.40 | 28 % | 77 % | 44 |
| (16-agent warehouse, decentralised, sampled, seed 200000) | 0.064 | not computed | 6.3 % | |

- **H3 (sampled waits) is rejected.** Greedy does not remove the waiting, it makes it much worse. Only 21 tasks of 1000 finish
  with 20 agents (239 sampled). An agent whose most likely action is wait stays in the same state, so it picks wait again for
  ever. Sampling is what lets the sampled agents move on. The waiting is a preference of the policy in the states it meets there.
- **H2 gets support.** The mean probability of wait is 0.28 to 0.46 on the large map and 0.064 in our warehouse. The mean of the
  logged probabilities equals the share of waits chosen when sampled (0.347 against 0.348 at 20 agents), so the policy samples as
  it says.
- **The greedy rows' "mean blocked time" and travel time are over the few finished tasks only, ignore them.**
- **Not yet known:** whether greedy also freezes on our own 16-agent warehouse. If it does, a deterministic policy freezing is a
  general property of these policies and the large-map result is weaker evidence for H2. If it does not, it is the large map.
  Needs the greedy replay of seed 200000 (`replay_trace_probe.py --greedy --wait-log --no-trace`, about 4 min on the PC). Also needs
  the probability of wait split by task phase and by free against crowded cells (a join of the wait log with the full trace).
- Limits: one seed, one checkpoint per arm, 3000 steps.

## W-2 RESULT, overnight runs and the split of p(wait) (read 2026-11-30, scripts `~/thesis_runs/traces/w2_*.py`, data `~/thesis_runs/traces/w2/`)

Runs of `run_overnight_w.sh` (done 2026-11-29 22:42): our 16-agent warehouse, decentralised and with messages, congestion-aware,
seeds 200000 to 200004, sampled and greedy (20 runs), and the large map at 20 and 100 agents with the full trace and the
probability of wait (seed 0, 3000 steps, sampled). The wait log at step t belongs to trace step t+1 (checked: on the large map
wait chosen equals intent equal to position in all 20891 wait turns and 142 exceptions in 39109 non-wait turns).
`w2_summary.py` is the table of the runs, `w2_split.py` the split on the large map, `w2_small.py` the same split on ours.

**Our warehouse, 5 seeds, sampled.** Mean p(wait) 0.058 to 0.064 decentralised and 0.062 to 0.096 with messages, turns with
p(wait) above 0.5 at most 2.9 %. The large map gives 0.28 to 0.46. So H2 is supported on all five seeds, not only on 200000.

**Greedy freezes in our warehouse too.** All 10 greedy replays finish 0 tasks in the window (longest stand still 9723 to 9980 of
10000). It is not waiting (chosen waits 0 to 6 %). From about t = 1000 the state never changes: every agent holds a task and 5 of
16 (decentralised, seed 200000) or 8 of 16 (with messages, seed 200001) are overridden every step, repeating the refused move
for ever. So a deterministic policy freezing is general, but the mechanism differs from the large map (waits, 68 to 87 %). H3
stays rejected, and greedy is not evidence about the large map. The refused-move loop fits H1 (the blocker is not charged).

**Split by path distance to the goal (mean p(wait), agents with a task, not on the goal).** Ours is seed 200000 decentralised.

| steps to goal | ours | large dec 20 | large dec 100 | large msg 20 | large msg 100 |
|---|---|---|---|---|---|
| 1 to 5 | 0.05 | 0.02 | 0.02 | 0.04 | 0.03 |
| 6 to 20 | 0.06 | 0.02 | 0.03 | 0.11 | 0.11 |
| 21 to 50 | 0.07 | 0.06 | 0.07 | 0.26 | 0.37 |
| 51 to 100 | none | 0.30 | 0.32 | 0.35 | 0.50 |
| 101 to 200 | none | 0.92 | 0.92 | 0.47 | 0.55 |

- Ours: farthest goal 39 steps, mean 10. Large map: about half of task-carrying turns are more than 50 steps from the goal.
- **Decentralised:** within 50 steps p(wait) is 0.02 to 0.07, the same as ours. Beyond 100 steps it is 0.92 at both fleet sizes.
  The large-map mean (0.28 to 0.35) comes from the far goals. This sharpens H2 to "goals farther than anything seen in training".
  Not checked yet: how the observation encodes the goal (clipping or scaling of the direction cue), which would say why.
- **Phase** does not explain it (pickup and delivery alike, no-task agents wait little but are 0 to 14 % of turns).
- **Neighbours** do not explain it. A neighbour one step away does not raise the wait rate (0.19 against 0.35 at dec 20, 0.24
  against 0.29 at dec 100). Only 0.6 % and 7 % of chosen waits have a neighbour, close to the base rate of having one.
- **Cells:** shelf cells 0.49 against aisle 0.23, three-way cells 0.51 against four-way 0.22 (dec 20), NOT separated from
  distance. Waits spread over 2600 to 6100 cells, top 20 cells hold 3 to 23 %. Median wait run is 1 step. 23 to 26 % of the
  decentralised waits are in runs of 50 or more, almost none of 500 or more. One agent at 20 and two at 100 wait over 90 %
  of the time (decentralised only, agent 4 at 96 % at 20).
- **With messages** barely depends on distance. It depends on the congestion value in the observation: p(wait) 0.25 at value 0
  and 0.57 above 0 at 20 agents (0.29 and 0.59 at 100). In the decentralised arm the split goes the other way (0.37 and
  0.20), probably through location. This may be the separate fleet-size effect of the working view below (60 % of the turns at
  100 agents have any congestion, 26 % at 20).
- Limits: one seed and one checkpoint per arm on the large map, distance and cell type not separated, the 16-agent split is
  seed 200000 only.

**Next:** see the W-5 result below. W-3 (task length, large map against ours) is still worth having as a number.

## W-5 RESULT, the distance feature is the cause (2026-11-30, decentralised only, evaluation only, no retraining)

Observation code (`environment/observation.py`) gives each vertex two distance numbers. The relative distance is capped at plus or
minus 5 and says which way is closer. The absolute distance is the distance label over `DISTANCE_SCALE = 50`, not capped.
Our warehouse never has a goal farther than 39 steps, so the feature stays under 0.8 in training. On the large map it reaches 2 to 4.

Probe: `distance_feature()` in the worktree `~/worktrees/wait-probe` (uncommitted), switched by `SLAP_DIST_CLIP` (cap the label
in steps) and `SLAP_DIST_ADD` (added to the feature). Off when unset. Script `~/thesis_runs/traces/run_w5.sh`, table
`w5_compare.py`, output `~/thesis_runs/traces/w5/`. Baselines are the w2 runs. Same checkpoint and seeds as before.

| run | mean p(wait) | p(wait) by steps to goal (1-5, 6-20, 21-50, 51-100, 101-200) | tasks finished |
|---|---|---|---|
| ours, baseline | 0.064 | 0.05, 0.06, 0.07 | 1006 in window |
| ours, clip at 39 (control) | 0.064 | identical | 1006, row identical |
| ours, feature + 2 | **0.965** | 0.90, 0.94, 0.98 | **0** |
| large 20, baseline | 0.347 | 0.02, 0.02, 0.06, 0.30, 0.92 | 239 of 1000 |
| large 20, clip at 39 | **0.053** | 0.02, 0.02, 0.06, 0.07, 0.06 | 363 |
| large 100, baseline | 0.280 | 0.02, 0.03, 0.07, 0.32, 0.92 | 978 |
| large 100, clip at 39 | **0.057** | 0.02, 0.03, 0.07, 0.08, 0.06 | 1000 |

- **Cause.** Capping the feature at its largest training value removes the waiting on the large map. p(wait) goes from 0.35 and
  0.28 to 0.05 and 0.06, and at goals over 100 steps away from 0.92 to 0.06. That is the level of our own warehouse.
  Adding 2 to the feature in our own warehouse, with nothing else changed, makes the same policy wait 96 % of the time and finish nothing.
- **The control** (clip at 39 in our warehouse, where nothing exceeds 39) gives a row identical to the baseline, so the probe changes
  nothing when the value is in range.
- **What it is not.** It is not the map layout, the crowding or the reward. The relative distance (which way is closer) was never
  touched and still works, so the agent still knows the direction. It is one input leaving its training range.
- **What it is.** An out-of-range input, not a wrong normalisation. `/50` is a fixed constant and is the same in every warehouse by
  design ([A82]). The fault is that the policy trained on goals up to 39 steps gets values up to 4. The unbounded absolute distance
  is the weak spot. A cap at about 1, or training with larger distances, would remove it.
- **Effect on results.** With the cap, finished tasks rise from 239 to 363 at 20 agents (of 1000 released in 3000 steps) and
  978 to 1000 at 100. Mean blocked time falls from 56 to 9 and 56 to 15 steps.
- **Limits.** Decentralised arm only, one checkpoint, one seed on the large map (seed 200000 on ours), sampled. The with-messages
  arm waits on the congestion value instead, so this does not explain it and is untested. The earlier large-map conclusions
  (benchmark vs learned arms vs Token Passing) used the uncapped feature, so they need the capped rerun before they are used.
- **Thesis wording.** State it as a limit of the benchmark transfer, with the reason: one unbounded input. Do not call it a failure
  of the learned arms.

## W-6 RESULT, the with-messages arm (2026-11-30, evaluation only, no retraining; `run_w6.sh`, `w6_compare.py`, `~/thesis_runs/traces/w6/`)

Same probes as W-5 on `decentralised_comm/congestion_long_part2`, checkpoint 2. Baselines are the w2 runs.

| run | mean p(wait) | by steps to goal (1-5, 6-20, 21-50, 51-100, 101-200) | tasks finished |
|---|---|---|---|
| ours, baseline | 0.096 | 0.04, 0.09, 0.19 | 807 in window |
| ours, clip at 39 (control) | 0.096 | identical | 807, row identical |
| ours, feature + 2 | **0.849** | 0.87, 0.85, 0.84 | **1** |
| large 20, baseline | 0.330 | 0.04, 0.11, 0.26, 0.35, 0.47 | 98 of 1000 |
| large 20, clip at 39 | **0.117** | 0.04, 0.09, 0.13, 0.14, 0.13 | 331 |
| large 100, baseline | 0.464 | 0.03, 0.11, 0.37, 0.50, 0.55 | 352 |
| large 100, clip at 39 | **0.157** | 0.03, 0.09, 0.13, 0.14, 0.13 | 1000 |

- **Same cause.** Capping the distance feature cuts the waiting by about two thirds (0.33 to 0.12, 0.46 to 0.16), and finished
  tasks go from 98 to 331 and 352 to 1000. Adding 2 in our warehouse makes the arm wait 85 % and finish nothing. The control is identical.
- **After the cap the large map is close to ours.** Within 21 to 50 steps the arm waits 0.13 on the large map against 0.19 in ours.
  The cap leaves the far goals at 0.13 to 0.14, no longer rising with distance.
- **The congestion reading is withdrawn.** The earlier split (p(wait) 0.25 at congestion 0 and 0.57 above) was a correlation. In
  our warehouse the same congestion values (0.02 to 0.2) give p(wait) 0.06, and with the cap on the large map at 20 agents
  p(wait) is 0.116 at congestion 0 and 0.120 above, so the gap is gone. The congestion on the large map is also small (mean
  0.01 to 0.03 against 0.19 in ours), but that is not what drives the waiting.
- **What is left.** At 100 agents the capped arm still waits 0.157 against 0.117 at 20, and at congestion 0 it waits 0.22
  against 0.12 above 0. A smaller fleet-size effect may remain. Not tested, and not large enough to need an explanation yet.
- **Limits.** One checkpoint, one seed on the large map, seed 200000 on ours. The messages carry the senders' views, so the
  distance feature reaches the receiver through them too and the probe covers that path.
- **Conclusion for both arms.** The large-map waiting of the decentralised and the with-messages arm is one cause, the unbounded
  absolute distance feature. Remaining decision (the author's): cap or retrain, and rerun the large-map benchmark capped.

## W-7 STATUS, capped large-map benchmark (started 2026-11-30 12:54 on the PC, unit `bench-cap-pc`)

Decentralised and with messages, 100 to 500 agents, seeds 0 to 4, horizon 10000 (50 runs), same checkpoints and queue as the uncapped
benchmark, with `SLAP_DIST_CLIP=50` (distance feature at most 1, chosen because it finishes the [A82] intent of a feature near 0 to 1.
Not tested before the start. The first rows, dec 100 seed 0 against the 3000 step probe, are the check). Code: worktree `wait-probe`
(uncommitted). Script `~/thesis_runs/bench_large/run_cap_pc.sh`, rows `~/thesis_runs/bench_large_cap/rows/pc.jsonl`, log `queue.log` and
`runs.log` next to it. Seeds run outermost, so a cut-short queue still covers every fleet. Control: dec 100 seed 0 with no cap
(`rows/control.jsonl`), which should equal the original benchmark row, to show the wait-probe code does not change the benchmark.
The control and the capped queue share `rows/logs/`, so the log of dec_100_0 is mixed. The rows are separate and are what counts.

**W-7 seed 0 (read 2026-11-30 13:20, the other seeds are still running; `~/thesis_runs/bench_large_cap/compare.py` makes the table).**
The control (no cap, wait-probe code) gives dec 100 seed 0 service time 1272.874, the same as the original row to the last digit,
so the code does not change the benchmark. Mean service time in steps (tasks finished of 1000 in brackets, uncapped to capped):

| agents | Token Passing | dec uncapped | dec capped | with messages uncapped | with messages capped |
|---|---|---|---|---|---|
| 100 | 375 | 1273 (995) | 987 (1000) | 4115 (827) | 1373 (1000) |
| 200 | 229 | 714 (994) | 597 (1000) | 2954 (928) | 810 (1000) |
| 300 | 187 | 575 (996) | 483 (1000) | 2534 (957) | 641 (1000) |
| 400 | 172 | 604 (999) | 443 (1000) | 1970 (979) | 537 (1000) |
| 500 | 166 | 475 (995) | 448 (1000) | 1788 (972) | 490 (1000) |

- Capped, decentralised is 2.6 to 2.7 times Token Passing at every fleet, with messages 3.7 times at 100 agents falling to 3.0 at 500.
- The cap helps most with messages (service time cut to about a third or less) and finishes all 1000 tasks in every run.
- Still behind Token Passing, so other factors remain (travel about 2 to 4 times Token Passing's 68 to 98 steps, long waits for a free agent at 100 agents).

**W-7 RESULT, all 5 seeds (done 2026-11-30 14:50, 50 runs in 1 h 55 min on the PC; `compare.py` in `~/thesis_runs/bench_large_cap/`).**
Mean service time in steps over seeds 0 to 4, ratio to Token Passing in brackets. All capped runs finish all 1000 tasks (uncapped 820 to 997).

| agents | Token Passing | dec uncapped | dec capped | with messages uncapped | with messages capped |
|---|---|---|---|---|---|
| 100 | 371 | 1267 (3.4) | 993 (2.7) | 4280 (11.6) | 1377 (3.7) |
| 200 | 228 | 718 (3.1) | 606 (2.7) | 3080 (13.5) | 817 (3.6) |
| 300 | 186 | 568 (3.0) | 505 (2.7) | 2429 (13.0) | 639 (3.4) |
| 400 | 170 | 525 (3.1) | 467 (2.7) | 1966 (11.6) | 555 (3.3) |
| 500 | 166 | 487 (2.9) | 463 (2.8) | 1813 (10.9) | 505 (3.0) |

- Capped, decentralised is 2.7 to 2.8 times Token Passing at every fleet. With messages it is 3.7 times at 100 agents and 3.0 at 500.
- The cap cuts with-messages service time to about a third or less and decentralised by 5 to 22 %.
- Remaining gap: travel 173 to 283 steps (dec) and 214 to 299 (messages) against Token Passing's 68 to 98, and tasks waiting for a free agent (802 of 993 steps at 100 agents, dec).
- Not computed: seed spread of the capped means. Each mean is of 5 seeds.

**Written into the thesis 2026-11-30:** Appendix K, new subsection "What the large warehouse does to the distance input" (`thesis/Appendices/K.Checks.tex`, tables K.3 to K.5, review PDF `readability_review/review_appendix_k_distance_cap_2026-11-30.pdf`). Method and code unchanged, the cap is an evaluation setting. Open: whether the cap enters the model (A82 text and code, would need an [Axx] entry).

## W-8 RESULT, who is in the way when a move is refused (H1, our 16-agent warehouse; `~/thesis_runs/traces/w2_blockers.py`, 2026-11-30)

Sampled replays, seeds 200000 to 200004, decentralised and with messages (10 runs, 1.6 million agent-turns, greedy runs left out). 14.8 % of turns
are a refused move (237 000). For each, the agent standing on the vertex it wanted is classified, and chains of refused agents are followed to their root.
Counted per turn, so a long standoff weighs more than a short one.

| the agent in the way | share of refused moves |
|---|---|
| is itself refused (a chain or a ring) | 59 % |
| moved this step | 30 % |
| waited by choice | 11 % |

Following each chain to its root: 49 % end in a ring of refused agents where nobody can move, 38 % end at an agent that moved (ordinary traffic),
and 13 % end at an agent that waited by choice.

- **H1 holds for about a seventh of the refusals.** Only where the root is an agent that waits by choice (13 %, almost all with a task) is the one
  in the way not charged and free to stay. Half of the refusals are rings (probably head-on pairs, cycle length not split), where both agents are
  refused and both are charged the override penalty, yet nobody moves. That is a tie nobody breaks, not an uncharged blocker.
- **Consequence for a retrain.** A reward that charges the blocker would reach at most 13 % of the refusals directly. Related earlier result: the
  shared-bonus fleet reward (2026-11-26) made the decentralised arm worse. Not tested: a reward that charges the blocker, and a way to break ties.
- **Limits.** Sampled replays, one checkpoint per arm, per-turn counts, no split by cycle length, greedy runs (frozen refused loops) not included.

## W-9 RESULT, the rings, and where the turns go on the large map after the cap (2026-11-30)

- **Rings** (`~/thesis_runs/traces/w2_rings.py`, same 10 sampled runs as W-8). Every ring of refused agents is a pair (size 2, 83 000 agent-turns).
  An agent stays in one for a median 1 turn, mean 1.7, 99 % within 9 turns, longest 92. 9 % of ring turns sit in stays above 10 turns. So the
  sampling of the policy breaks the tie fast. Greedy never does (W-2, the frozen refused loops). Where on the map the pairs happen (dead ends, aisle
  ends) was not split.
- **Large map, capped, seed 0, 3000 steps** (`w5_turns_capped.py`, turns of an agent with a task, not on its goal):

| run | moved closer | moved away | moved sideways | waited by choice | refused |
|---|---|---|---|---|---|
| dec, 20 agents | 0.771 | 0.117 | 0.052 | 0.055 | 0.004 |
| dec, 100 agents | 0.708 | 0.142 | 0.067 | 0.060 | 0.023 |
| with messages, 20 agents | 0.668 | 0.106 | 0.102 | 0.118 | 0.005 |
| with messages, 100 agents | 0.613 | 0.132 | 0.111 | 0.120 | 0.024 |

  Closer minus away is a net 0.48 to 0.65 steps per turn. Refused moves are rare, so the pairs do not matter there. Why so many steps move away
  from the goal (stepping aside, detours around agents, dead ends) was not traced.
- Written as a proposal in `readability_review/review_model_discussion.pdf` version 7 (not in `5.Experiments.tex`). Retraining on Kaggle dropped by the author.

## W-10 RESULT, the scale test with the distance feature capped (pilot, 2026-11-30 15:31 to 16:22; `~/thesis_runs/scaling_cap/`, `compare.py`)

The 16-agent congestion-aware policies (decentralised, with messages) in the 8, 32 and 64 agent warehouses of the original scale test, same `job.sh`, same test
seeds, seeds 200000 to 200004 only, `SLAP_DIST_CLIP=39`. Code: worktree `cap-probe` (main bdfda94 plus the distance_feature probe). Served share as [A96] counts it.
Controls at 8 agents (no cap, and cap 39 where nothing exceeds it) give the original row, only the decision-time field differs.

| fleet, arm | served, original | served, capped | paired change | per seed (original to capped) |
|---|---|---|---|---|
| 32, decentralised | 0.526 | 0.565 | +0.039 | 0.16 to 0.38, 0.62 to 0.59, 0.66 to 0.64, 0.53 to 0.56, 0.67 to 0.65 |
| 32, with messages | 0.461 | 0.442 | -0.019 | 0.00 to 0.02, 0.62 to 0.54, 0.55 to 0.58, 0.48 to 0.44, 0.65 to 0.63 |
| 64, decentralised | 0.268 | 0.325 | +0.057 | 0.02 to 0.01, 0.19 to 0.23, 0.20 to 0.53, 0.49 to 0.46, 0.44 to 0.39 |
| 64, with messages | 0.244 | 0.225 | -0.018 | 0.00 to 0.00, 0.49 to 0.49, 0.50 to 0.50, 0.17 to 0.06, 0.07 to 0.07 |

- No run keeps up before or after (0 of 5 in all four cells). The mean gain of the decentralised arm comes from one seed in each cell (+0.22 at 32,
  +0.33 at 64), the other four change by -0.05 to +0.04. With messages the change is slightly negative. So the distance input is NOT the main reason the
  share served falls at 32 and 64 agents. RQ3 stands as written.
- Why it matters on the large map and hardly here: the distances there are 2 to 4 times the training range, here only moderately above it (trip distance
  through a shelf up to 57 at 32 and 72 at 64 agents, against 38 at 16, Appendix D).
- Limits: 5 of 20 seeds, one checkpoint per arm, cap 39 only, centralised and section-based arms not run (1 to 2 hours per episode).
- What is left unexplained: why the share served falls with the fleet. With messages seed 200000 serves 0.00 at both sizes (not looked at).

## What is known

- Large map, decentralised: 36 % chosen waits with 20 agents, 36 % at 50, 44 % at 100, 41 % at 200. With messages:
  34, 44, 51, 60 %. Almost no waiting agent has a neighbour (1 to 12 %). Refused moves 0 to 2 %. Waits on the goal 0 %.
- Our own 16-agent warehouse, same decentralised policy: 6 % chosen waits, 14 % refused (one episode).
- So the waiting depends on the map and the fleet, not only on the reward. It is not a jam.
- Reward: a chosen wait with a task costs 0.2, a move 0.1, being overridden 0.7. Shaping pays a step closer about
  0.9 more than a wait (same at any distance). Shaping is potential-based, so the real preference is the unshaped
  part: step costs plus the delay of the delivery bonus, about 0.1 per step at gamma 0.99. A wait is only about
  0.3 per step dearer than a move. Nothing charges an agent for standing in another agent's way (H1).

## Working view (not proven)

Both a generalisation limit and a weak policy signal.
- Generalisation: trained on 16 agents in our warehouse, so the large map looks unfamiliar and the policy falls back
  on waiting (H2). More training on our warehouse would not fix this. Training on the large map might (future work).
- Weak signal: the preference for moving is small, so an unsure policy drifts into waiting. It would remain after more
  training. The blocker is not charged either (H1), which matters in our warehouse (refused moves 14 %) and hardly
  on the large map.
- With messages there is a separate fleet-size effect (wait grows with the fleet). More training may not remove it.

## Tasks, in order

### W-1. Greedy evaluation on the large map (cheapest, a few minutes)
Check first whether the evaluation or `run_learned` has a greedy (argmax) option. Run decentralised, 20 agents, seed 0,
3000 steps, with the full trace, greedy and sampled. If the waiting mostly goes away greedy, the waits are sampled
(H3). If it stays, the policy prefers to wait. Also with messages at 20 and 100 agents. PC is busy with phase 1
(`trace-phase1-pc-extra`, about 1.5 h from 15:25 UTC), so ask before using it.

### W-2. T-8, the probability of wait at every agent step
Small hook in the policy, in a branch. Log it for the large map (20 and 100 agents) and our own 16-agent warehouse.
High on the large map and low in ours means the policy has shifted (H2). Low but sampled means H3. Compare agents
that stand still with agents that move, and the 9 stuck agents of the 100-agent decentralised run.

### W-3. Task length on the large map against our warehouse
With gamma 0.99 a long task makes the delivery bonus worth little when it arrives, and waiting looks cheaper. Compute
the distance pickup to delivery for tasks on the large map and in our warehouse (and the 8, 32, 64 agent versions).

### W-4. What a wait is worth in the value function (optional)
Read the critic's value for a state before and after a wait, large map against our warehouse, to see if the policy
"thinks" waiting is nearly free there.

### W-5. Decide the thesis wording after W-1 and W-2
- Benchmark limit: the policies were not trained on this map, and what they do there is mostly standing still, not
  blocking each other. State it as a limit, not as a failure of the model.
- Discussion, "what the model should have done differently" (open item 6 of `SESSION_CONTEXT.md`): the reward charges
  the stopped agent, not the one in the way, and the push to move is small (wait about 0.3 per step dearer).
- Future work (already decided 2026-11-29): a short fine-tune on a harder warehouse, does the policy adapt.

## What would count for what

| result | points to |
|---|---|
| waiting vanishes greedy | H3, sampled waits |
| probability of wait high on large map, low in ours | H2, policy shifted on an unseen map |
| probability of wait high in both | the reward signal (weak push), seen in the 16-agent case too |
| waiting falls with a fine-tune | H2, observation unfamiliar (future work) |
