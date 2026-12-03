# Traces of every run, and what the large-map traces found (written 2026-11-29)

Nothing here is in the thesis and nothing in this file is started. Author asked 2026-11-29: write the findings
and the hypotheses down as tasks, and get a trace of every run we have done, so every case can be argued, "maybe
we only understand some of the issues on every map". Read with `bench_large_tasks.md` (tasks A and B, first
reading of the large-map traces) and `~/thesis_runs/bench_large_trace/README.md` (how to look at a trace).

## STATUS 2026-11-29 12:45 (author said yes to the order; defaults for decisions 2 and 3 as proposed)

- **T-1 changed.** The study already has a per-step trace writer (`evaluation/trace.py`, format 2, used by the
  viewer, `play(..., trace_path=)`). It records every agent at every step: vertex, intent, moved, overridden, task,
  phase and goal, plus the vertex roles and edges. So no new tracer. Done: `scripts/ma2017_large_trace.py --full`
  writes the same format for Ma et al.'s maps (branch `feat/trace-every-run`, commit 32dc240, on top of PR #220,
  no PR yet). `~/thesis_runs/traces/replay_trace.py` replays one 16-agent test episode with the trace on.
  **Checked:** the traced replay of decentralised, congestion-aware, seed 200000 repeats all 72 fields of the
  original test row (only the timing field differs). Size: about 2.5 MB gzipped per 16-agent episode (4 min on the
  PC), about 7 MB for a 100-agent large-map run of 6000 steps. So phase 1 is about 600 MB, not 7 GB.
- **Reader:** `~/thesis_runs/traces/trace_look.py` (summary, agent, still) counts what H1, H4 and H5 ask for, on
  any trace of this format. Missing: the policy's probability of wait (H3), which needs a hook in the policy.
- **Chosen checkpoints for phase 1** (the [A60] rule at f_up 0.9, `choice09.py`): all as the evaluation chose
  except with messages, congestion-aware: rule 2, evaluation 3 (the thesis reports 2). Job lists
  `~/thesis_runs/traces/jobs_pc.txt` (decentralised and with messages, 120) and `jobs_lenovo.txt` (centralised and
  section, 120), seed by seed, 20 test seeds 200000 to 200019.
- **RUNNING since 12:37:** PC unit `trace-phase1-pc` (3 processes, nice 19) and Lenovo unit `trace-phase1` (4
  processes, nice 19, next to `central_200_4`), log `traces/phase1.log` on each machine, output
  `traces/phase1/<arm>_<run>/..trace.jsonl.gz` and `.row.json`. PC unit `trace-large-full-pc`: the two large-map
  runs again with `--full` (T-2), output `~/thesis_runs/traces/large/`.
- **First numbers (one episode, decentralised, congestion-aware, seed 200000, 16 agents, from step 5000):** 80 %
  of agent-steps with a task are moves, 6 % chosen waits, 14 % refused. 69 % of refused moves are into a vertex
  whose holder also stood still. 36 % of chosen waits have another agent next to them. 26 % of moves return to the
  vertex held two steps earlier (could be going into and out of a dead end, check). On the large map (300 steps,
  100 agents) chosen waits are 19 % and refused 1 %. So the two maps fail in different ways. One episode each,
  no conclusion yet.

## WHAT THE FULL LARGE-MAP TRACES TELL US (2026-11-29, seed 0, 100 agents, steps 500 to 6000)

Counts over agent-steps with a task. Files `~/thesis_runs/traces/large/full_*.trace.jsonl.gz`, read with
`trace_look.py summary --from 500`. Both reruns repeat the earlier results exactly (992 and 577 tasks done).

| | decentralised | with messages |
|---|---|---|
| moving / chosen wait / refused | 55 / 44 / 1 % | 48 / 51 / 0 % |
| chosen waits with another agent on a neighbouring vertex | 7 % | 8 % |
| chosen waits on the agent's own goal vertex | 0 % | 0 % |
| per agent, share of task steps spent waiting: median (range) | 23 % (7 to 99 %) | 51 % (39 to 69 %) |
| agents waiting more than 80 % of the time | 9 of 100 | 0 of 100 |
| wait runs: median length, share of wait steps in runs of 50+ steps | 1 step, 35 % | 1 step, 7 % |
| wait share to pickup / to delivery | 45 / 42 % | 50 / 52 % |
| wait share on cells marked `e` / `.` | 58 / 31 % | 47 / 54 % |

**What it tells us.**
1. **The loss is not a jam and not blocking.** Refused moves are 0 to 1 %. No locks. Almost no waiting agent has a
   neighbour. No waiting agent stands on its own goal (H5 not supported). So the learned controllers simply spend
   about half of their task steps standing still in free space.
2. **The two arms fail in different ways.** Decentralised: most agents wait a fifth to a quarter of the time in
   short bursts, and 9 of 100 agents are stuck for hundreds of steps (a third of all waiting steps sit in runs of 50
   or more, longest 691). With messages: every agent stops and goes, about half of the time, in short bursts, and
   hardly any stand for long. So messages did not cause a few stuck agents, they slowed the whole fleet.
3. **It does not depend on the task phase.** Waiting is the same on the way to the pickup and on the way to the
   delivery.
4. **Our own warehouse is different.** There the same decentralised policy waits 6 % of its task steps by choice
   and has 14 % refused moves (one episode, 16 agents). On the large map it is 44 % chosen waits and 1 % refused. So
   the failure changes with the map, not only in size. This supports H2 (the policies do not carry over to a map and
   a fleet they never saw) more than H1, but it does not prove it.
5. **The reward argument (H1, Discussion 4(a)) is not shown by this map.** A refused move is rare here. On our own
   warehouse refusals are the larger part (14 %), and 69 % of them run into an agent that is itself standing still.
   That is the data to use for H1, and only after the 16-agent traces (phase 1) are read.

**What we do not know.** Why the policy waits. A wait may be the policy's own choice (sampled), or something in the
observation that looks unlike training. The reversals (13 to 17 % of moves return to the vertex held two steps
earlier) may be dithering or dead-end trips. One seed of the full trace (seed 1 agrees with the light trace).

**New tests that separate the explanations (add to the tasks below).**
- **T-7. Sweep the fleet on the large map** (decentralised, 20, 50, 100, 200 agents, same seed and rate, 3000
  steps, with the full trace). If the waiting falls with fewer agents, it is crowding or the fleet size seen
  in the observation. If not, it is the map. On the small map the same policy kept pace at 30 and 50 agents
  (chosen waits about 2 per task), so the map is not the whole story. About 10 min per run on the PC.
- **T-8. Log the policy's probability of wait** at every agent step (H3), for the stuck and the other agents of the
  large map and for our own warehouse. Needs a small hook in the policy, in a branch.
- **T-9. Same arm, same checkpoint, same fleet on a map built like ours but larger** (our generator at 100
  agents, the 100-agent warehouse of the scale test), to split "never seen a map" from "never seen a large
  fleet". The scale test rows at 64 agents have no trace yet (phase 4).

## T-7 RESULT: fleet sweep on the large map (read 2026-11-29, seed 0, 3000 steps, counts from step 500)

Files `~/thesis_runs/traces/t7/full_*.trace.jsonl.gz`, read with `trace_look.py summary --from 500`. Shares of agent-steps with a task.

| agents | dec: move / wait / refused | dec: wait next to an agent | comm: move / wait / refused | comm: wait next to an agent | Token Passing wait |
|---|---|---|---|---|---|
| 20 | 63 / 36 / 0 % | 1 % | 66 / 34 / 0 % | 4 % | 1 % |
| 50 | 63 / 36 / 1 % | 3 % | 56 / 44 / 0 % | 5 % | 2 % |
| 100 (earlier) | 55 / 44 / 1 % | 7 % | 48 / 51 / 0 % | 8 % | |
| 200 | 57 / 41 / 2 % | 12 % | 39 / 60 / 1 % | 11 % | done at step 591 |

- Decentralised waits about 36 % even with 20 agents and almost no neighbours. So crowding does not explain the waiting, it is mostly the map (H2).
- With messages the wait grows with the fleet (34, 44, 51, 60 %). Messages add a fleet-size effect.
- Waits on the goal vertex 0 % (H5 not supported). Reversals 11 to 18 % of moves, Token Passing 1 % (H4 open).
- Refused moves 0 to 2 %. This is NOT evidence for or against H1 (the reward argument), since few moves are refused.
- Open: why the policy waits. Needs T-8 (probability of wait, separates H3 sampled waits from H2) and a look at what a wait costs in the reward on this map. One seed.

## FUTURE WORK (author decided 2026-11-29): a short fine-tune on the large map

**Decision:** leave it as future work in the thesis. The question for later: is a fine-tuned policy something to
train on a harder warehouse, and does the policy adapt to it? No retraining now. T-7 and T-8 run as planned.

Idea: warm start from the trained 16-agent policy and train one or two iterations on Ma et al.'s large map.
- **For.** A diagnostic. If a little training removes the waiting, the policy was fine and the observation was
  unfamiliar (H2). If it does not, the cause is deeper (reward, credit, the stand-still habit).
- **Against, cost.** Not measured. The benchmark needs a training environment on that map (the benchmark adapter is
  not an RLlib env, so this is code work and a reward check, about a day). One step at 100 agents took about
  0.14 s, so an iteration of tens of thousands of steps is hours on one machine. At 30 to 50 agents it is cheaper.
- **Against, risk.** The warm start of the fleet reward run got worse, with a critic that no longer fitted the
  new reward. A one or two iteration fine-tune may only show noise, or first make things worse.
- **Against, the thesis.** The benchmark is a validation result of the controllers (decided 2026-11-27), not a
  training study. A fine-tuned policy is a new condition: budget fixed in advance, training and validation seeds
  apart from the test seeds, the untrained result reported next to it, ideally the same budget from random weights
  too, and the added compute stated. Token Passing needs none, so the comparison must say so.
- **Order.** First T-7 (fleet sweep) and T-8 (probability of wait), which cost minutes and say whether training can
  help. Decide after phase 1 is read and by about 5 Dec for the 17 Dec hand-in. If the thesis only needs the limit
  stated ("not trained on this map, so it waits"), no retraining is needed.

## Findings so far (large map, 100 agents, seeds 0 and 1, horizon 6000)

1. Token Passing: 96 to 97 of 100 agents move at every step, 1.6 tasks done per step, all 1000 done by step 883.
2. Decentralised: 65 to 77 agents move, 20 to 35 stand still with a task, 0.43 tasks per step, 990 to 992 of 1000
   done at 6000, travel 178 against 68. With messages: 42 to 55 move, 0.1 tasks per step, 566 to 577 done, travel 367.
3. No lock. Pairs of neighbouring agents both still for 50 steps: none in either learned run.
4. Blocked time is chosen waits (90 to 100 steps, 430 to 1000 with messages), overridden moves are few.
5. Only 8 to 10 % of the agents that stood still with a task had another agent on a neighbouring cell (Token
   Passing not measured). Moving agents with a neighbour: 3 to 10 %.
6. A few agents (2 to 7) stand alone for 50 to 463 steps with open neighbour cells. They cause the decentralised
   tail (8 to 10 tasks open for thousands of steps).

## Hypotheses (each with its test and what would count against it)

- **H1. The reward charges the stopped agent and not the agent in the way, so the blocker has no reason to
  leave (Discussion point 4(a)).** Test: on our own 16-agent warehouse, count for each waiting agent whether
  another agent holds a vertex it wants next, up to two cells ahead, and whether that agent could move on.
  Counts against: the waiting agents of the 16-agent runs mostly have free cells ahead, as on the large map.
  Not shown by the large map (finding 5).
- **H2. On the large map the waits are an out-of-distribution habit.** The policies never saw 81 x 101 cells,
  agents on 'e' cells with one neighbour, or fleets of 100. Test: the same neighbour count on the 16-agent
  warehouse and on the small map of Ma et al. (10, 30, 50 agents), where the policies also did not train.
  Counts for H2: the share of waiting agents with no neighbour is low in our warehouse and high on both
  benchmark maps. Counts against: it is high everywhere.
- **H3. The waits are chosen on purpose by the policy, from sampling.** Evaluation is sampled, so an agent that
  gives "wait" even a small chance will stand still some steps and may repeat it. Test: log the policy's
  probability of wait for every agent at every logged step and compare agents that stand still with those that
  move. Counts against: the stuck agents have a low probability of wait.
- **H4. Detours come from agents leaving a dead end the wrong way or dithering.** (Travel 2.6 to 5 times Token
  Passing's.) Test: per-step positions for a window of 200 steps, count agents that reverse (go back to the cell
  they left) per step. Counts against: reversals are rare and travel is long because the paths are long.
- **H5. The lone stuck agents stand on their own pickup or delivery cell and cannot leave or finish.** Test: log
  each agent's target and task stage, and check whether a stuck agent stands on its target. Counts against: they
  stand away from it.

## Tasks

### T-1. Make the trace general (needed for everything below)
The large-map tracer (`scripts/ma2017_large_trace.py`, PR #220) is the base. It must also work for our warehouse
runs (`WarehouseMAPDEnv`, with docks, workstations and shelves) and attach to a replay without changing its
result (the T7 replay of 80 episodes matched every row, so replays are a safe base). Add per agent and logged step:
target vertex and task stage (to pickup, carrying, put-away), the role of its cell, the chosen action and the
policy's probability of wait (H3), whether a neighbouring cell is occupied and whether the agent it wants to move
to is standing still. Add per-step positions for a chosen window (H4). Write the graph and the roles once per run
as a side file so `look` can draw any map. Test: result fields equal with and without the trace.

### T-2. Test H5 and H3 on the existing large-map case (PC, about 30 min after T-1)
Rerun dec and with messages at 100 agents, seed 0, with the added fields. Report where the stuck agents stand
and what the policy gave for wait.

### T-3. Test H1, H2 and H4 on our own warehouse (16 agents)
Replay two or three test seeds per arm with the trace (decentralised, with messages, centralised, section; demand
and congestion-aware storage). Compare the share of waiting agents with a blocker ahead, with Ma et al.'s maps.

### T-4. A trace of every run we have done
Done by replay, with the same code as the original run (a replay must reproduce its row exactly, as in T7),
case by case so that each case can be argued. Order by what answers the most per hour:

| phase | what | episodes | rough cost |
|---|---|---|---|
| 1 | 16-agent test matrix: 4 arms x 3 storage rules x 20 test seeds, plus Token Passing 3 x 20 | 240 + 60 | T7 took 5.5 h for 80 on the Lenovo (centralised and section 9 to 13 min each, decentralised about 4). About 10 to 15 h with the Lenovo and the PC together |
| 2 | Fleet reward runs at 16 agents (2 arms x 20 seeds, same seeds) | 40 | 1 to 2 h |
| 3 | Small map of Ma et al. (10, 30, 50 agents, every 5 and 2 steps, seeds 0 to 4, four learned arms and Token Passing) | about 150 | minutes each, 2 to 4 h |
| 4 | Scale test 8, 32 and 64 agents (4 arms x 20 seeds) | 240 | 64-agent centralised took about 10 h per episode, so a sample (seeds 0 to 2) for that one |
| 5 | Large map, 100 to 500 agents, five controllers, seeds 0 to 4 | 145 | decentralised and Token Passing are cheap, with messages hours, section and centralised 10 h and more at 200 agents. Sample: 100 and 300 agents, seeds 0 and 1 |

Phases 1 to 3 should be complete. Phases 4 and 5 are sampled where the cost forbids more. Size: about 0.3 to 1.5 MB
per episode, so 300 to 600 MB in all. Result files above 5 MB stay out of git (NordLocker), the rest goes to
`~/thesis_runs/traces/<case>/`. Add a short README per case with the `look` commands.

### T-5. A `look` for every case
Generalise `~/thesis_runs/bench_large_trace/look.py` to read the side file (any map), and add: compare two
traces, the share of waiting agents with a neighbour, agents that reverse, where tasks wait, and a one-line
summary per trace so all traces of a phase can be tabled.

### T-6. Write up what each case shows
After T-3 and T-4, one paragraph per case in the notes (not the thesis yet): what the trace shows, which
hypothesis it supports or rejects. Some cases will stay unexplained, say so. The thesis wording of Discussion
point 4(a) follows from H1 only after T-3.

## Decisions for the author

1. Order: T-1 first, then T-2 (PC), T-3 and phase 1 together. Agree?
2. Phases 4 and 5 sampled as proposed, or every episode of them (weeks of compute for the 64-agent and large-map
   centralised and section runs)?
3. Where the traces go: `~/thesis_runs/traces/` and NordLocker for big files, and the trace code lands in PR #220
   or a new PR after it?
