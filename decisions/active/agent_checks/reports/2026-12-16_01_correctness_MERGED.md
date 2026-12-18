# 01_correctness, MERGED report, 2026-12-16
Made by `merge_reports.py` from the partial reports below. Do not edit by hand, edit the partial and merge again.

Counts: blocker 0, major 1, minor 2, nit 6, total 9

## Partial reports in this merge

| File | Findings | Scope line |
|---|---|---|
| `2026-12-16_01_correctness_partial1.md` | 2 | Scope read so far: `thesis/Chapters/3.ProblemFormulation.tex` lines 1 to 545 (chapter opening, The warehouse, Agents and collisions, Conflict resolution, Items and orders, Tasks, A task's life, start of Who decides). |
| `2026-12-16_01_correctness_partial2.md` | 2 | Scope read in this part: `thesis/Chapters/3.ProblemFormulation.tex` lines 536 to 769 (The storage rule, The controllers, How the layers interact, Objective and evaluation measure, Limits of the model), plus the open PF i |
| `2026-12-16_01_correctness_partial3.md` | 3 | Scope read in this part: all of `thesis/Chapters/4.Method.tex` (lines 1 to 1132, the comment blocks at the end skipped), Part A. |
| `2026-12-16_01_correctness_partial4.md` | 2 | Scope read in this part: `thesis/Chapters/4.Implementation.tex` (whole), `thesis/Chapters/5.ExperimentalSetup.tex` (whole), `thesis/Appendices/B.Parameters.tex` (whole), Part A. This closes Part A of check 01. |

## What is still open (from the last partial)

(from 2026-12-16_01_correctness_partial4.md)
## Not checked yet
- All of Part B (chunks 5, 6, 7): the numbers of the Abstract, Introduction, Setup, Results, Discussion and Conclusion against Appendix J and `thesis-progress/results/`, including the five numbers listed above.

## Findings, by severity

### 01-F03 "The only randomness in the warehouse" leaves out three random choices
- Severity: major
- Where: thesis/Chapters/3.ProblemFormulation.tex:733-735 (Limits of the model, Deterministic execution), against slap-mapd-coupling/src/slap_mapd_coupling/environment/multi_agent_env.py:531, 543, 589
- Quote: "the only randomness in the warehouse is which orders arrive, which dock each shipment and put-away uses and where the starting stock sits."
- Problem: The code draws three more things from the seed. The priority order of conflict resolution (line 531, and the Problem Formulation itself says "at random" at line 147), the split of the SKUs into categories (line 543, `random.Random(f"{episode_seed}:sections").shuffle`, the fleet 16 yaml says "a random split per seed"), and the starting vertices of the agents (line 589, `_initial_agent_vertices` shuffles the endpoints with the seed).
- Why it matters: The sentence is a claim about the model and it is false as written, and it contradicts the Conflict resolution subsection. An examiner who knows that the priority order is random will find it.
- Fix: Old: "the only randomness in the warehouse is which orders arrive, which dock each shipment and put-away uses and where the starting stock sits." New: "the randomness is in which orders arrive, which dock each shipment and put-away uses, where the starting stock and the agents start, which SKUs form a category and the priority order of conflict resolution. All of it is drawn from the run seed." Check the last sentence against the Implementation (Seeds) before applying.
- Kind: apply
- Status: open

### 01-F01 Worked example of the pickup rule still uses the old letter w
- Severity: minor
- Where: thesis/Chapters/3.ProblemFormulation.tex:414-415 (Which shelf a pick takes from)
- Quote: "the rule gives $w_1 = \min(4,1) = 1$ and $w_2 = \min(4-1,\,5) = 3$."
- Problem: The equation above (eq:pickuprule, line 406) names the units taken from the i-th shelf n_i. [A214] renamed w_i to n_i and the example was left behind. The example also says "$A$ is $v_1$" while the equation uses $v_{\mathrm{str}}^{1}$.
- Why it matters: The reader cannot match the example to the equation, and the notation table decides n_i.
- Fix: Old: "$A$ is $v_1$ and $C$ is $v_2$, and the rule gives $w_1 = \min(4,1) = 1$ and $w_2 = \min(4-1,\,5) = 3$." New: "$A$ is $v_{\mathrm{str}}^{1}$ and $C$ is $v_{\mathrm{str}}^{2}$, and the rule gives $n_1 = \min(4,1) = 1$ and $n_2 = \min(4-1,\,5) = 3$." Also check the same letters in the figure `pickup_rule.png` (source `thesis-progress/scripts/images`).
- Kind: apply
- Status: open

### 01-F08 The Implementation lists what the seed decides, and leaves out three of the random choices
- Severity: minor
- Where: thesis/Chapters/4.Implementation.tex:19 and 26 (Setting up a run), same cause as F03
- Quote: "The seed decides everything random in a run. It gives the warehouse, the orders, the docks and the starting stock."
- Problem: The seed also gives the split of the SKUs into categories (multi_agent_env.py:543), the starting vertices of the agents (multi_agent_env.py:589) and the priority order (said at line 28, so the chapter contradicts its own opening). The streams named in line 26 are the order, dock and starting stock streams, the put-away stream of the random rule and the category stream are not named.
- Why it matters: The chapter is the one place that says how a run is repeated exactly. A list that is incomplete makes the claim "everything random" look wrong.
- Fix: Old: "It gives the warehouse, the orders, the docks and the starting stock." New: "It gives the warehouse, the orders, the docks, the starting stock, the split of the SKUs into categories, where the agents start and the priority order." Apply together with F03 so that both chapters list the same things.
- Kind: apply
- Status: open

### 01-F02 The pickup rule leaves ties open, the code breaks them by vertex number
- Severity: nit
- Where: thesis/Chapters/3.ProblemFormulation.tex:395-404 against slap-mapd-coupling/src/slap_mapd_coupling/environment/multi_agent_env.py:1110
- Quote: "It takes as many free units as it can from the shelf nearest the workstation, then the rest from the next nearest, and so on."
- Problem: Two shelves equally near are ordered by vertex number in the code (`key=(distance + still, v)`). The text does not say so, although the model section says vertex numbers are used to break ties.
- Why it matters: A reader cannot repeat the rule on a warehouse with equal distances.
- Fix: Add "Shelves equally near are taken in order of vertex number." after "and so on."
- Kind: apply
- Status: open

### 01-F04 "Fixed rule, the same in every run" is not true of Token Passing
- Severity: nit
- Where: thesis/Chapters/3.ProblemFormulation.tex:513-514 and 529 (Who decides, tab:decisions), against `controllers/assignment.py` (the `Assigner` that Token Passing replaces) and 4.Implementation.tex:117
- Quote: "Task assignment gives each waiting task to a free agent, by one fixed rule, the same in every run. It is not compared."
- Problem: In the runs of the reference planner Token Passing takes its own tasks (Implementation line 117, "so it does not use the assignment rule"). [A202] and [A203] settled that the Problem Formulation does not mention Token Passing, so the sentence is true for the three compared controllers only.
- Why it matters: Small. A reader who meets Token Passing in the Results may ask which assignment it used.
- Fix: Option A, leave as decided. Option B, end the sentence with "for the three controllers". Advice: B, three words, no new topic.
- Kind: author decision
- Status: open

### 01-F05 Vertex kind is described as one-hot, the code makes it multi-hot
- Severity: nit
- Where: thesis/Chapters/4.Method.tex:392 (The vertex features), against slap-mapd-coupling/src/slap_mapd_coupling/environment/observation.py:20 and `role_flags`
- Quote: "It is written as five numbers, each 0 or 1, with a 1 for the kind the vertex has."
- Problem: The code writes the kind as a multi-hot role (storage, delivery, endpoint, transit, receiving), "because VertexRole allows a vertex several roles". The text says one kind per vertex. The two agree only if no generated vertex has two roles, and the text does not say that.
- Why it matters: A reader who repeats the features on a vertex with two roles gets a different row.
- Fix: Either add one sentence to the Problem Formulation or the Implementation that no generated vertex has two roles (needs a check of `instances/generator.py`), or write "with a 1 for each kind the vertex has".
- Kind: needs code run
- Status: open

### 01-F06 Demand rules learn the SKU's workstations from "the first order line", the code uses the section most lines went to
- Severity: nit
- Where: thesis/Chapters/4.Method.tex:108-110 (Storage rules), against multi_agent_env.py:804-806 (`_section_estimate`)
- Quote: "The demand rules learn them from the SKU's first order line, which always goes to a workstation of that category."
- Problem: The code takes, for each SKU, the section most of its lines went to in the last storage period, or the last one seen when no line came in the period (`max(seen, key=...)`, `_section_estimate`). Since every line of a SKU goes to its own section the effect is the same, but the rule in the text is not the one in the code.
- Why it matters: Small. The code decides, and a reader could think the estimate is fixed after the first line.
- Fix: Old: "The demand rules learn them from the SKU's first order line, which always goes to a workstation of that category." New: "The demand rules learn them from the order lines of the SKU, which always go to a workstation of that category."
- Kind: apply
- Status: open

### 01-F07 Reward docstrings in the code use the old weight names
- Severity: nit
- Where: slap-mapd-coupling/src/slap_mapd_coupling/environment/reward_function.py:3-9 and 91 against thesis/Chapters/4.Method.tex:935-946
- Quote: "- n_blocked * 1[a_i is overridden at t]" and "- n_cng * delta_i(t)"
- Problem: The thesis names the weights n_override and n_crowd (eq:reward, tab:stepcosts). The code docstrings still say n_blocked and n_cng. The thesis does not claim anything wrong, but `AGENTS.md` says docstrings follow the notation table.
- Why it matters: A reader who opens the code to find the override weight will not find the thesis name.
- Fix: Rename in the docstrings only, not in the argument names (`override_penalty`, `congestion_reward_weight`), in a small PR of `slap-mapd-coupling`. Belongs to the reproducibility check as well.
- Kind: apply
- Status: open

### 01-F09 Lock thresholds in the table script are not the ones of the thesis
- Severity: nit
- Where: thesis-progress/scripts/collect_evaluation.py:45-48 against thesis/Chapters/5.ExperimentalSetup.tex:379-390 and thesis/Appendices/J.Results.tex:230-244
- Quote: "LOCK_THRESHOLDS = (500, 1250)" (script) and "for 200 steps in a row" (Setup)
- Problem: The Setup, [A136] and Appendix J use 200 steps, and 500 as a second column. The script that collects the evaluation rows has 500 and 1250 and a comment that the thesis threshold is "chosen from how the numbers spread". The Appendix J table is probably made by another script, so this may be a stale constant and not an error in a table.
- Why it matters: Someone who reruns the tables from the handed-in scripts may get other lock counts. Belongs to the reproducibility check.
- Fix: Find which script makes `tab:exp:locks` and Appendix J's lock table, and set the constants there to 200 and 500. Remove or update the constant and the comment in `collect_evaluation.py` if it is unused.
- Kind: needs code run
- Status: open


## Verified lists and notes of each partial

<!-- 2026-12-16_01_correctness_partial1.md -->
## Verified against code (match, no finding)
1. Priority order drawn once per run at random from the seed and held fixed (conflict_resolution.py:57-66, multi_agent_env.py:589).
2. Following is allowed, a row of agents moves together or waits together, a competitor for one vertex waits, a cycle all wait (conflict_resolution.py module docstring and `resolve_conflicts`).
3. Refill rule, one pallet of Q units per Q units ordered, remainder carried over (arrival.py:180-188, multi_agent_env.py:758).
4. The counter grows with the units ordered (multi_agent_env.py:1091) and shrinks by every arriving pallet, also an unplaced one (arrival.py:186, `_put_away` counts it as unplaced).
5. A pallet goes whole onto one shelf, never split, a pallet that fits nowhere is lost (arrival.py `_put_away`, `whole`).
6. The orders come from their own random stream and never from stock (multi_agent_env.py `_draw_order_lines` docstring).
7. An order line that cannot be served waits, is retried every step, oldest first, and keeps the release time of its order (multi_agent_env.py:1092, 1110-1140).
8. The dock of a put-away and a shipment is drawn at random in all three fleet 16 configs (`dock_choice: random`, `shipping: true`). The code default is "nearest", so this holds for the thesis runs and not for a bare `ExperimentConfig`.
9. The parking rule (nearest free parking vertex not stood on, not given, not needed) exists in multi_agent_env.py around lines 895-912, read quickly only.

<!-- 2026-12-16_01_correctness_partial2.md -->
## Verified against code (match, no finding)
1. Pick frequency is the number of order lines per step over the last storage period, lines not units (storage_estimates.py:6-11, `record_order`, `close_window`).
2. Standing-still estimate averages the steps the finished picks from a shelf stood still, over the last five readings (storage_estimates.py `record_pick_standing_still`, `SHELF_READINGS = 5`, multi_agent_env.py:1365). The text says "the last few storage periods". The number 5 must be in the Method or Appendix B, to be checked in chunk 3 and 4.
3. Fixed storage uses the pick frequency only for the overflow, demand storage for every pallet (arrival.py `putaway_fixed`, `putaway_demand`).
4. A pallet that fits nowhere is lost, and the counter is reduced by it all the same (arrival.py `refill_amounts`, `_put_away`), so the text at lines 284 and 602-603 agrees with the code.
5. The storage update sees what is on the shelves and on the way (`given = self._shelf_and_transit()`), eq:updateroom and eq:updatearrived are enforced by `StorageState`.
6. Zones are disjoint and cover the movable vertices, one zone is allowed (`zones_by_aisle`, `num_zones >= 1`).
7. Order service time runs from the earliest release to the shipment's finish, only orders released in [warm-up, T] and finished count (evaluator.py:410-475).
8. A category is a group of workstations, a section of 20 SKUs served by 4 neighbouring workstations in the fleet 16 yaml (decentralised.yaml:64-71, 139).

<!-- 2026-12-16_01_correctness_partial3.md -->
## Verified against code (match, no finding)
1. Shelf cost eq:shelfscore is rho_pick * d_pick + rho_put * d_put, with d_put the mean over docks (dock choice random) and d_pick the mean over the workstations of the SKU's section (arrival.py `_refill_scores`, `leg_weighted_distance`, `receiving_distance`, `pick_distance` with `sku_delivery`).
2. Put frequency is units per step over the period divided by Q (`refills = unit_estimate / refill_units`).
3. Congestion-aware shelf cost is the shelf cost plus beta * rho_pick * omega (`pick_extra` is added to the pick leg, which `picks` weighs).
4. tab:rulerank. Fixed, home shelf first and then the shelf cost. Demand, the shelf cost. Congestion-aware, the congestion-aware cost for the put-away and d_G plus omega (no beta) for the pick (`multi_agent_env.py:1110-1114`).
5. The standing-still estimate is the plain mean of the last five readings, a shelf with no pick keeps its average and one with no reading reads 0 (`ShelfStandingStill`, `SHELF_READINGS = 5`). The five is stated in the Method at line 222, so the open point of partial 2 is closed.
6. Demand and congestion-aware storage take the SKUs by pick frequency, fixed by index (`_by_demand`, `sorted(x_prev.skus)`). Ties by vertex number, and by the plain trip first when stock is placed (`_refill_scores` sort key).
7. Fixed storage home shelves at the start, most popular SKU first, the free shelf nearest the workstations of its section (`_section_homes`).
8. A pallet goes whole to the first shelf with room (`_put_away`, `whole`).
9. Task assignment. FIFO by release time then task index, the nearest free agent by d_G from its vertex to the pickup, ties by the priority order, a free agent is one with no active task (`assign_tasks`, `free_agents`).
10. Field of view is the vertices within d_obs of the agent (`local_subgraph`), crowding is the other agents over the other vertices of the field of view with max(1, .) (`occupancy_fraction`), the distance label is d_G(v, target), the relative label is capped at plus or minus d_obs (`relative_eta`), the scaled label is the label over one constant, 50, with no cap (`DISTANCE_SCALE`). The value 50 is not in the Method, it must be in Appendix B or the Setup (chunk 4).
11. Nine numbers per vertex: five kinds, eta, occupied, claimed, scaled distance (`NODE_FEATURE_DIM = 9`).
12. The readout is the own embedding, then the message mean or the pooled mean, then the crowding last (gnn_encoder.py docstring). Messages are the sender's own final embedding and the receiver takes the mean. Pooling is over the whole window for the centralised and over the zone for the section-based, none for the decentralised.
13. Claim mask. A move is switched off if an earlier agent ends there, if an agent that has not chosen stands there, or if it is a swap, and wait is never switched off (`move_blocked`, `claim_mask`). Agents in other zones count as not having chosen.
14. Zones are blocks of consecutive aisles, as equal as possible, with the halo of eq:halo (`zones_by_aisle`, `halo`), the window of a section agent is the zone with its halo, the pool is the zone only (training/env.py:205-214).
15. Credit. Whole fleet for the centralised, the zone at the start of the step for the section-based, the agent alone for the decentralised (`team_mean` called for the first two only, `_groups_at_start`).
16. Reward. Progress potential within the task only, Phi(t+1) taken as 0 when the next task differs or there is none, no payment without a task at t, delivery bonus, move cost for every vertex change (a refused move is not a move), wait cost when serving a task and standing still, override on top of the wait, crowding on every step (reward_function.py `potential`, `reward_terms`).
17. The critic reads the same agent vector z_i as the policy (rl_module.py docstring).

<!-- 2026-12-16_01_correctness_partial3.md -->
## Notes, not findings
- The communication graph of eq:commgraph has no cap in the text. The code has a `max_messages` option that defaults to the number of agents minus one, so no sender is dropped (decentralised.yaml:92-93). Say in Appendix B or the Setup that it is unset.
- The code docstring of `ExperimentConfig.sku_sections` still says "each SKU belongs to one workstation". The yaml says a section of 20 SKUs served by 4 workstations. A docstring catch-up for the reproducibility check.

<!-- 2026-12-16_01_correctness_partial4.md -->
## Verified against code or by recomputation (match, no finding)
1. Number of weights in tab:impl:network. Encoder: layer 1 NBR (9+9)*32+32 = 608, UPD (9+32)*32+32 = 1344, layer 2 NBR 64*32+32 = 2080, UPD 64*32+32 = 2080, sum 6 112. Decentralised without messages z has 33 numbers (32 + crowding), move head (33+32)*32+32 + 33 = 2 145, wait head 1 121, value head 1 121, total 10 499. With messages z has 65, move head (65+32+32)*32+32+33 = 4 193, wait 2 145, value 2 145, total 14 595. Centralised and section-based z has 65, move head (65+32)*32+32+33 = 3 169, wait 2 145, value 2 145, total 13 571. All four numbers of the table are reproduced.
2. Embedding width 32, two layers, one hidden layer of 32 in every head, nine input numbers per vertex (decentralised.yaml `model`, `NODE_FEATURE_DIM = 9`).
3. Conflict resolution algorithm (Algorithm 1) against `resolve_conflicts`: ready agent first in the priority order, override only for a move that is refused, agents left in a cycle wait with the flag set.
4. The generator builds the aisles strongly connected and checks well-formedness, and raises if either fails (generator.py:512-521, validation.py).
5. The priority order is drawn once per run from the episode seed (multi_agent_env.py:531). The order, put-away and dock streams are separate (multi_agent_env.py:532-534).
6. Training. PPO of RLlib 2.57, one complete episode per runner and iteration (`batch_mode="complete_episodes"`, train batch is runners times horizon), three runners in the run scripts (the `train` command defaults to 0, `resume` to 3), 250 training, 5 validation and 20 test seeds, a checkpoint every 3 iterations and every one kept (`frequency: 3`, `num_to_keep: null`).
7. Versions. Python 3.10, PyTorch 2.13 with CUDA 12.6, RLlib 2.57 are the ones installed in `~/.venvs/rl`. The PC (i7-9700K, 8 cores, 32 GB, RTX 2070 Super) agrees with Appendix H tab:exp:compute.
8. Checkpoint choice. Of the checkpoints that keep up on every validation seed the shortest mean pick service time, else the highest throughput, ties to the later one (evaluate_run.py:245-265). The test uses sampled moves (evaluate_run.py:22, 88).
9. The gain test is a two-sided t interval over seeds (comparison.py:80, scipy `stats`).
10. Every value of Appendix B that the yaml holds. beta 1, five readings, service level 0.99, Delta 100, n_deliver 10, n_override 0.5, n_crowd 0.1, c_wait 0.2, c_move 0.1, gamma 0.99, d_obs 5, L 2, hidden width 32, head width 32, 3 zones, learning rate 0.0003, clip 0.2, GAE lambda 0.95, minibatch 128, 5 epochs, entropy 0.02, value-loss coefficient 1.0, seed counts 250, 5, 20, training budget 500 000 on episodes of 2000. The KL penalty and value-loss clip are left at the RLlib defaults (no override in `build_ppo_config`).
11. Tab:exp:warehouses for all four sizes against the four yaml files (aisles and blocks, 16 vertices per agent, 5 shelves per agent, 2.5 SKUs per agent, workstations and docks), and the loads 0.09, 0.18, 0.3, 0.6 (arrival_rate).
12. Orders. Mean 5 lines (shifted Poisson), 1 to 5 units per line, Zipf weight 1/(r+1) (`zipf_weights`), rotation by 5 per cent every 200 steps so one round takes 4000 steps, the worked example (40 SKUs, 2 places) is right, a category of 20 SKUs holds four times the lines of an order, the SKU split per seed, the orders do not depend on stock.
13. The starting stock. Each SKU alone on a random shelf, half the 80 shelves empty with 40 SKUs, home shelves from the popularity at t = 0 that never move (`_section_homes`).
14. Stall length 36 over the arrival rate is 400, 200, 120 and 60 at 8, 16, 32 and 64 agents (yaml `stall_length`). Keep-up threshold 0.9. The warm-up arithmetic in the Setup (50 storage updates and 25 shifts in 5000 steps) is right for Delta 100 and a period of 200.
15. Shipments count with the picks in the served share (evaluator.py:589, 679). Order completion counts orders released in the measured window and finished (evaluator.py:410-475).
16. The same capacity table in Appendix B and Appendix E (52, 56, 54, 52).

<!-- 2026-12-16_01_correctness_partial4.md -->
## Cannot be found in the repository (needs a run folder or Part B)
1. The test horizon 10 000 steps and warm-up 5 000 (a command option of `evaluate`, set per run, see evaluate_run.py:294). Check against tab:evalparams in Appendix D and the test specs in the run folders.
2. The second training stage, 2 000 000 steps on episodes of 16 000, and the first stage on episodes of 2000. The yaml has the 500 000 stage only, the long runs are `fleet_16/<arm>/<regime>_long` run folders (RUNS.md).
3. The decision-time runs, "the last 1000 of a run of 3000 steps" (Setup line 405).
4. "Token Passing's agents wait at most 74 steps at any fleet size" (Setup line 384) and "20 seeds give an interval of 3 to 6 points either side" (Setup line 550). Part B, against Appendix J and `thesis-progress/results/`.
5. "From about 17 to 38 steps, averaged over 50 seeds" at 8 agents (Setup line 123), Appendix D and `thesis-progress/results/`. Part B.

<!-- 2026-12-16_01_correctness_partial4.md -->
## Notes, not findings
- The Implementation names five commands (`simulate`, `train`, `resume`, `evaluate`, `sweep`). The code has seven, `validate` and `prepare-warehouses` are not named. The repository `AGENTS.md` still says the verbs are "simulate/train/sweep", which is out of date.
- The yaml comment says "the arm, model, PPO and checkpoint sections are illustrative, not thesis values". The values still equal Appendix B, so no conflict, but the comment should be removed or changed to say the values are the thesis values.

