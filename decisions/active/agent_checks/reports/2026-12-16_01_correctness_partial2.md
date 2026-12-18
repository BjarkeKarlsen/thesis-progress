# 01_correctness, partial report 2, 2026-12-16
Scope read in this part: `thesis/Chapters/3.ProblemFormulation.tex` lines 536 to 769 (The storage rule, The controllers, How the layers interact, Objective and evaluation measure, Limits of the model), plus the open PF items of partial 1 (categories, task assignment, eq:blocked). With partial 1, the whole Problem Formulation has now been read.
Method: read the text, compared with `environment/storage_estimates.py`, `environment/multi_agent_env.py`, `environment/zones.py`, `controllers/assignment.py`, `storage/arrival.py`, `evaluation/evaluator.py` (`order_metrics`), `configs/fleet_16/decentralised.yaml`. Nothing built or run.
Counts, Part A for the Problem Formulation (partial 1 and 2 together): matches 20, differs 2 (F01, F03), small gaps 2 (F02, F04), not found 0. Part B: not started.
Counts of this part: blocker 0, major 1, minor 0, nit 1

### F03 "The only randomness in the warehouse" leaves out three random choices
- Severity: major
- Where: thesis/Chapters/3.ProblemFormulation.tex:733-735 (Limits of the model, Deterministic execution), against slap-mapd-coupling/src/slap_mapd_coupling/environment/multi_agent_env.py:531, 543, 589
- Quote: "the only randomness in the warehouse is which orders arrive, which dock each shipment and put-away uses and where the starting stock sits."
- Problem: The code draws three more things from the seed. The priority order of conflict resolution (line 531, and the Problem Formulation itself says "at random" at line 147), the split of the SKUs into categories (line 543, `random.Random(f"{episode_seed}:sections").shuffle`, the fleet 16 yaml says "a random split per seed"), and the starting vertices of the agents (line 589, `_initial_agent_vertices` shuffles the endpoints with the seed).
- Why it matters: The sentence is a claim about the model and it is false as written, and it contradicts the Conflict resolution subsection. An examiner who knows that the priority order is random will find it.
- Fix: Old: "the only randomness in the warehouse is which orders arrive, which dock each shipment and put-away uses and where the starting stock sits." New: "the randomness is in which orders arrive, which dock each shipment and put-away uses, where the starting stock and the agents start, which SKUs form a category and the priority order of conflict resolution. All of it is drawn from the run seed." Check the last sentence against the Implementation (Seeds) before applying.
- Kind: apply
- Status: open

### F04 "Fixed rule, the same in every run" is not true of Token Passing
- Severity: nit
- Where: thesis/Chapters/3.ProblemFormulation.tex:513-514 and 529 (Who decides, tab:decisions), against `controllers/assignment.py` (the `Assigner` that Token Passing replaces) and 4.Implementation.tex:117
- Quote: "Task assignment gives each waiting task to a free agent, by one fixed rule, the same in every run. It is not compared."
- Problem: In the runs of the reference planner Token Passing takes its own tasks (Implementation line 117, "so it does not use the assignment rule"). [A202] and [A203] settled that the Problem Formulation does not mention Token Passing, so the sentence is true for the three compared controllers only.
- Why it matters: Small. A reader who meets Token Passing in the Results may ask which assignment it used.
- Fix: Option A, leave as decided. Option B, end the sentence with "for the three controllers". Advice: B, three words, no new topic.
- Kind: author decision
- Status: open

## Verified against code (match, no finding)
1. Pick frequency is the number of order lines per step over the last storage period, lines not units (storage_estimates.py:6-11, `record_order`, `close_window`).
2. Standing-still estimate averages the steps the finished picks from a shelf stood still, over the last five readings (storage_estimates.py `record_pick_standing_still`, `SHELF_READINGS = 5`, multi_agent_env.py:1365). The text says "the last few storage periods". The number 5 must be in the Method or Appendix B, to be checked in chunk 3 and 4.
3. Fixed storage uses the pick frequency only for the overflow, demand storage for every pallet (arrival.py `putaway_fixed`, `putaway_demand`).
4. A pallet that fits nowhere is lost, and the counter is reduced by it all the same (arrival.py `refill_amounts`, `_put_away`), so the text at lines 284 and 602-603 agrees with the code.
5. The storage update sees what is on the shelves and on the way (`given = self._shelf_and_transit()`), eq:updateroom and eq:updatearrived are enforced by `StorageState`.
6. Zones are disjoint and cover the movable vertices, one zone is allowed (`zones_by_aisle`, `num_zones >= 1`).
7. Order service time runs from the earliest release to the shipment's finish, only orders released in [warm-up, T] and finished count (evaluator.py:410-475).
8. A category is a group of workstations, a section of 20 SKUs served by 4 neighbouring workstations in the fleet 16 yaml (decentralised.yaml:64-71, 139).

## Not checked yet
- The statement of the Section-based controller that "an agent crossing into a neighbouring zone is taken over, and its task stays with it", and the strip past the edge (`environment/zones.py` `halo`, `training/arm.py`), read only to the level of the zone cover.
- That the decentralised controller does not see other agents' choices (messages are in the Method).
- eq:blocked against how `blocked_ticks_by_task` is counted (task active and agent standing still), only the use of it was read.
- Everything in Method, Implementation, Setup, Appendix B and all of Part B.
