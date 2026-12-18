# 01_correctness, partial report 3, 2026-12-16
Scope read in this part: all of `thesis/Chapters/4.Method.tex` (lines 1 to 1132, the comment blocks at the end skipped), Part A.
Method: read the text, compared with `environment/storage_estimates.py`, `storage/arrival.py`, `controllers/assignment.py`, `environment/observation.py`, `environment/zones.py`, `environment/spaces.py`, `resolution/conflict_resolution.py`, `models/gnn_encoder.py`, `models/rl_module.py`, `environment/reward_function.py`, `training/env.py`, `training/arm.py`, `multi_agent_env.py`. Nothing built or run.
Counts, Part A for the Method: matches 30, differs 0, small wording gaps 3 (F05, F06, F07), not found 0. Part B: not started.
Counts of this part: blocker 0, major 0, minor 0, nit 3

### F05 Vertex kind is described as one-hot, the code makes it multi-hot
- Severity: nit
- Where: thesis/Chapters/4.Method.tex:392 (The vertex features), against slap-mapd-coupling/src/slap_mapd_coupling/environment/observation.py:20 and `role_flags`
- Quote: "It is written as five numbers, each 0 or 1, with a 1 for the kind the vertex has."
- Problem: The code writes the kind as a multi-hot role (storage, delivery, endpoint, transit, receiving), "because VertexRole allows a vertex several roles". The text says one kind per vertex. The two agree only if no generated vertex has two roles, and the text does not say that.
- Why it matters: A reader who repeats the features on a vertex with two roles gets a different row.
- Fix: Either add one sentence to the Problem Formulation or the Implementation that no generated vertex has two roles (needs a check of `instances/generator.py`), or write "with a 1 for each kind the vertex has".
- Kind: needs code run
- Status: open

### F06 Demand rules learn the SKU's workstations from "the first order line", the code uses the section most lines went to
- Severity: nit
- Where: thesis/Chapters/4.Method.tex:108-110 (Storage rules), against multi_agent_env.py:804-806 (`_section_estimate`)
- Quote: "The demand rules learn them from the SKU's first order line, which always goes to a workstation of that category."
- Problem: The code takes, for each SKU, the section most of its lines went to in the last storage period, or the last one seen when no line came in the period (`max(seen, key=...)`, `_section_estimate`). Since every line of a SKU goes to its own section the effect is the same, but the rule in the text is not the one in the code.
- Why it matters: Small. The code decides, and a reader could think the estimate is fixed after the first line.
- Fix: Old: "The demand rules learn them from the SKU's first order line, which always goes to a workstation of that category." New: "The demand rules learn them from the order lines of the SKU, which always go to a workstation of that category."
- Kind: apply
- Status: open

### F07 Reward docstrings in the code use the old weight names
- Severity: nit
- Where: slap-mapd-coupling/src/slap_mapd_coupling/environment/reward_function.py:3-9 and 91 against thesis/Chapters/4.Method.tex:935-946
- Quote: "- n_blocked * 1[a_i is overridden at t]" and "- n_cng * delta_i(t)"
- Problem: The thesis names the weights n_override and n_crowd (eq:reward, tab:stepcosts). The code docstrings still say n_blocked and n_cng. The thesis does not claim anything wrong, but `AGENTS.md` says docstrings follow the notation table.
- Why it matters: A reader who opens the code to find the override weight will not find the thesis name.
- Fix: Rename in the docstrings only, not in the argument names (`override_penalty`, `congestion_reward_weight`), in a small PR of `slap-mapd-coupling`. Belongs to the reproducibility check as well.
- Kind: apply
- Status: open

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

## Notes, not findings
- The communication graph of eq:commgraph has no cap in the text. The code has a `max_messages` option that defaults to the number of agents minus one, so no sender is dropped (decentralised.yaml:92-93). Say in Appendix B or the Setup that it is unset.
- The code docstring of `ExperimentConfig.sku_sections` still says "each SKU belongs to one workstation". The yaml says a section of 20 SKUs served by 4 workstations. A docstring catch-up for the reproducibility check.

## Not checked yet
- Part A for the Implementation, the Experimental Setup and Appendix B (chunk 4), including the value of the scaled-label constant, the number of weights, the layer sizes, the PPO values, the evaluation settings.
- The Method paragraph on training per pair of controller and storage rule (a design statement, tested in the Setup).
- All of Part B.
