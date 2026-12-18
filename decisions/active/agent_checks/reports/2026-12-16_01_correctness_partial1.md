# 01_correctness, partial report 1, 2026-12-16
Scope read so far: `thesis/Chapters/3.ProblemFormulation.tex` lines 1 to 545 (chapter opening, The warehouse, Agents and collisions, Conflict resolution, Items and orders, Tasks, A task's life, start of Who decides).
Method: read the text, compared with `resolution/conflict_resolution.py`, `storage/arrival.py`, `environment/multi_agent_env.py`, `core/experiment_config.py`, `configs/fleet_16/*.yaml`. No build, no tests run.
Counts so far, Part A: matches 9, differs 1, not found 0. Part B: not started.
Counts: blocker 0, major 0, minor 1, nit 1

### F01 Worked example of the pickup rule still uses the old letter w
- Severity: minor
- Where: thesis/Chapters/3.ProblemFormulation.tex:414-415 (Which shelf a pick takes from)
- Quote: "the rule gives $w_1 = \min(4,1) = 1$ and $w_2 = \min(4-1,\,5) = 3$."
- Problem: The equation above (eq:pickuprule, line 406) names the units taken from the i-th shelf n_i. [A214] renamed w_i to n_i and the example was left behind. The example also says "$A$ is $v_1$" while the equation uses $v_{\mathrm{str}}^{1}$.
- Why it matters: The reader cannot match the example to the equation, and the notation table decides n_i.
- Fix: Old: "$A$ is $v_1$ and $C$ is $v_2$, and the rule gives $w_1 = \min(4,1) = 1$ and $w_2 = \min(4-1,\,5) = 3$." New: "$A$ is $v_{\mathrm{str}}^{1}$ and $C$ is $v_{\mathrm{str}}^{2}$, and the rule gives $n_1 = \min(4,1) = 1$ and $n_2 = \min(4-1,\,5) = 3$." Also check the same letters in the figure `pickup_rule.png` (source `thesis-progress/scripts/images`).
- Kind: apply
- Status: open

### F02 The pickup rule leaves ties open, the code breaks them by vertex number
- Severity: nit
- Where: thesis/Chapters/3.ProblemFormulation.tex:395-404 against slap-mapd-coupling/src/slap_mapd_coupling/environment/multi_agent_env.py:1110
- Quote: "It takes as many free units as it can from the shelf nearest the workstation, then the rest from the next nearest, and so on."
- Problem: Two shelves equally near are ordered by vertex number in the code (`key=(distance + still, v)`). The text does not say so, although the model section says vertex numbers are used to break ties.
- Why it matters: A reader cannot repeat the rule on a warehouse with equal distances.
- Fix: Add "Shelves equally near are taken in order of vertex number." after "and so on."
- Kind: apply
- Status: open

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

## Not checked yet
- PF lines 545 to 769 (the storage rule, the controllers, How the layers interact, Objective and evaluation measure, Limits of the model).
- PF claims about categories ("no workstation belongs to two categories", orders pick one workstation) against instances/generator.py, and "travel cost" and the generator conditions (strongly connected, well-formed).
- Task assignment (the fixed rule, "same in every run"), `controllers/assignment.py`.
- The standing-still indicator (eq:blocked) against evaluation/metrics.py.
- Method, Implementation, Experimental Setup, Appendix B against configs, and all of Part B.
