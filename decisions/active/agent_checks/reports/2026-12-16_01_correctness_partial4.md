# 01_correctness, partial report 4, 2026-12-16
Scope read in this part: `thesis/Chapters/4.Implementation.tex` (whole), `thesis/Chapters/5.ExperimentalSetup.tex` (whole), `thesis/Appendices/B.Parameters.tex` (whole), Part A. This closes Part A of check 01.
Method: read the text, compared with `configs/fleet_16/decentralised.yaml` and the fleet 8, 32 and 64 yaml files, `main.py`, `training/config.py`, `training/evaluate_run.py`, `evaluation/comparison.py`, `evaluation/evaluator.py`, `environment/multi_agent_env.py`, the installed libraries of `~/.venvs/rl`. The number of weights was recomputed by hand from the layer sizes. Nothing built or run.
Counts, Part A for these files: matches 45, differs 0, small gaps 2 (F08, F09), cannot be found in the repository 5 (listed below). Part B: not started.
Counts of this part: blocker 0, major 0, minor 1, nit 1

### F08 The Implementation lists what the seed decides, and leaves out three of the random choices
- Severity: minor
- Where: thesis/Chapters/4.Implementation.tex:19 and 26 (Setting up a run), same cause as F03
- Quote: "The seed decides everything random in a run. It gives the warehouse, the orders, the docks and the starting stock."
- Problem: The seed also gives the split of the SKUs into categories (multi_agent_env.py:543), the starting vertices of the agents (multi_agent_env.py:589) and the priority order (said at line 28, so the chapter contradicts its own opening). The streams named in line 26 are the order, dock and starting stock streams, the put-away stream of the random rule and the category stream are not named.
- Why it matters: The chapter is the one place that says how a run is repeated exactly. A list that is incomplete makes the claim "everything random" look wrong.
- Fix: Old: "It gives the warehouse, the orders, the docks and the starting stock." New: "It gives the warehouse, the orders, the docks, the starting stock, the split of the SKUs into categories, where the agents start and the priority order." Apply together with F03 so that both chapters list the same things.
- Kind: apply
- Status: open

### F09 Lock thresholds in the table script are not the ones of the thesis
- Severity: nit
- Where: thesis-progress/scripts/collect_evaluation.py:45-48 against thesis/Chapters/5.ExperimentalSetup.tex:379-390 and thesis/Appendices/J.Results.tex:230-244
- Quote: "LOCK_THRESHOLDS = (500, 1250)" (script) and "for 200 steps in a row" (Setup)
- Problem: The Setup, [A136] and Appendix J use 200 steps, and 500 as a second column. The script that collects the evaluation rows has 500 and 1250 and a comment that the thesis threshold is "chosen from how the numbers spread". The Appendix J table is probably made by another script, so this may be a stale constant and not an error in a table.
- Why it matters: Someone who reruns the tables from the handed-in scripts may get other lock counts. Belongs to the reproducibility check.
- Fix: Find which script makes `tab:exp:locks` and Appendix J's lock table, and set the constants there to 200 and 500. Remove or update the constant and the comment in `collect_evaluation.py` if it is unused.
- Kind: needs code run
- Status: open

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

## Cannot be found in the repository (needs a run folder or Part B)
1. The test horizon 10 000 steps and warm-up 5 000 (a command option of `evaluate`, set per run, see evaluate_run.py:294). Check against tab:evalparams in Appendix D and the test specs in the run folders.
2. The second training stage, 2 000 000 steps on episodes of 16 000, and the first stage on episodes of 2000. The yaml has the 500 000 stage only, the long runs are `fleet_16/<arm>/<regime>_long` run folders (RUNS.md).
3. The decision-time runs, "the last 1000 of a run of 3000 steps" (Setup line 405).
4. "Token Passing's agents wait at most 74 steps at any fleet size" (Setup line 384) and "20 seeds give an interval of 3 to 6 points either side" (Setup line 550). Part B, against Appendix J and `thesis-progress/results/`.
5. "From about 17 to 38 steps, averaged over 50 seeds" at 8 agents (Setup line 123), Appendix D and `thesis-progress/results/`. Part B.

## Notes, not findings
- The Implementation names five commands (`simulate`, `train`, `resume`, `evaluate`, `sweep`). The code has seven, `validate` and `prepare-warehouses` are not named. The repository `AGENTS.md` still says the verbs are "simulate/train/sweep", which is out of date.
- The yaml comment says "the arm, model, PPO and checkpoint sections are illustrative, not thesis values". The values still equal Appendix B, so no conflict, but the comment should be removed or changed to say the values are the thesis values.

## Not checked yet
- All of Part B (chunks 5, 6, 7): the numbers of the Abstract, Introduction, Setup, Results, Discussion and Conclusion against Appendix J and `thesis-progress/results/`, including the five numbers listed above.
