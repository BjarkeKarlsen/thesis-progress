# Handover 2026-12-21: network probe, conflict issue, penalty sweep

Written so the work can continue on another machine. Read this, then `network_probe_2026-12-21.md` and
`conflict_resolution_issue_2026-12-21.md` (same folder). Nothing here is applied to the thesis chapters.

## What was done today

* A probe of the trained decentralised policies (script `scripts/network_probe/probe.py`, `replay_split.py`).
  Results, figures and tables: `results/network_probe/` (figures `network_probe.png`,
  `network_probe_arms_scale.png`, `conflict_issue.png`). Raw per-agent records stay in
  `~/thesis_runs/network_probe_2026-12-21/` on the PC.
* Findings (see the two notes): the window is 5 steps and the choice depends on 3, checked exactly. At 16
  agents under fixed and demand storage the decentralised policy loses most time to moves the conflict rule
  overturned. Messages remove most of it. The same network is level with the others under congestion-aware
  storage, so capacity is not the general cause. The best policy needs its full view at 16, 32 and 64
  agents. The overturned share is flat during training while standing still falls.
* A hypothesis, not a finding: the override penalty (0.5, "set, not tested") is too small, or the agents
  cannot tell where clashes happen. The penalty sweep below decides it.

## Runs still going (all started 2026-12-21)

| Run | Where | Expected done (CET) | How to bring it home |
|---|---|---|---|
| penalty 2.0, fixed storage | Kaggle `bjarkekarlsen/slap-penalty2-dec-fixed` | 17:00 to 17:30 | `kaggle kernels output bjarkekarlsen/slap-penalty2-dec-fixed -p DIR` |
| penalty 0.5 control, fixed | Kaggle `slap-penalty05-dec-fixed` | 17:15 to 17:45 | same |
| penalty 1.0, fixed | Kaggle `slap-penalty1-dec-fixed` | 17:30 to 18:00 | same |
| penalty 4.0, fixed storage | Kaggle `slap-penalty4-dec-fixed`, started about 15:00 | about 18:30 to 19:00 | same |
| penalty 1.0, demand storage | Kaggle `slap-penalty1-dec-demand`, started about 15:05 (Colab refused a third session, two at a time) | about 18:30 to 19:00 | same |
| penalty 2.0, demand storage | Colab session `c16-dec-dem-pen2` | about 19:30 | `colab.bash fetch c16-dec-dem-pen2 16 decentralised demand` with `SUFFIX=_penalty2` (a watcher on the PC does it every 30 min) |
| penalty 0.5 control, demand | Colab session `c16-dec-dem-ctl` | about 19:30 | same with `SUFFIX=_control05` |
| 20-seed repeat, seeds 0 to 9 | Lenovo `thesis-eval`, `/root/thesis_runs/network_probe/rep20/` | about 15:30, comm reruns later | copy the folder |
| 20-seed repeat, seeds 10 to 19 | PC `~/thesis_runs/network_probe_2026-12-21/rep20/` | about 16:00 | local |
| learned storage evaluation, 4 seeds | PC `~/thesis_runs/training/learned_storage_dec_full/eval4b/` | about 16:00 to 16:30 | local, `rows.jsonl` and a report |

The Colab watchers (`colab.bash watch ...`) run on the PC. If the PC is off the Colab runs go on, but nothing
is fetched. Start the fetch again from a machine with the Colab CLI logged in.

The Kaggle kernels read the 500k config of `fleet_16/decentralised.yaml` and change only `override_penalty`.
Compare each against the control and against the old baseline `fleet_16/decentralised/fixed` at equal steps.
What to read, from the progress file (`*_training_progress.jsonl`): `override_rate`,
`standing_still_fraction`, `episode_tasks_completed`. Then evaluate the chosen checkpoints on the test seeds
as for any run, and use `probe.py`/`replay_split.py` for the overturned and chosen split. What each outcome
means is in `conflict_resolution_issue_2026-12-21.md`, section 4.

## What the author still has to decide

* The penalty 4.0 (fixed) and demand 1.0 runs were started at the author's word. The sweep is then 0.5, 1.0, 2.0, 4.0
  for fixed storage and 0.5, 1.0, 2.0 for demand storage. Read freezing (standing still up, tasks completed down) at 4.0.
* The thesis text. The proposed paragraphs are in `network_probe_2026-12-21.md`, section 12, and in the chat of
  the day. Nothing is applied. Results go in an appendix, not the Method.
* The learned storage pilot: if the evaluation shows it did not learn, it goes in the Discussion as a pilot
  (cut-off 29 December).

## Things that went wrong, so they are not repeated

* **Shared warehouse store race.** Several probe or evaluation processes that share one store directory
  rewrite its `manifest.json` (the window size for the seeds it prepares) and a process of another seed then
  fails with a shape mismatch (for example 55 against 48). The 64 agent demand probe, the with-messages
  replays and the first learned storage evaluation crashed this way. Fix: every probe passes the same
  20-seed list, and a new group of jobs uses its own copy of the store (`~/thesis_runs/wh_eval`,
  `/root/thesis_runs/wh2` on the Lenovo). Finished episodes are valid, the crash raises an error and does not
  give wrong numbers.
* **Saved spec with 6 test seeds.** The with-messages fixed run lists 6 test seeds in its spec. The probe now
  uses `max(test_seed_count, 20)` so the same 20 seeds 200000 to 200019 are used everywhere.
* **RLlib `_forward_inference` runs under no_grad.** The gradient part of the probe calls `_forward` after
  `_preprocess_batch`.
* **Softmax over legal slots.** The first probe took the maximum over all slots and gave NaN for the fixed
  policy. Fixed. First output kept in `first_influence_nan_bug/`.
* **Zeroing a flag says "free", not "unknown".** The "others beyond k" and "goal beyond k" cuts overstate how
  much an input is needed. The cut that hides whole vertices (`radius_k`) is the cleaner one.

## Where things are

* Notes: `thesis-progress/decisions/active/network_probe_2026-12-21.md` (the probe, sections 1 to 12),
  `conflict_resolution_issue_2026-12-21.md` (the issue, the arithmetic, how to present it, the literature
  values).
* Scripts: `thesis-progress/scripts/network_probe/` (`probe.py`, `replay_split.py`).
* Results: `thesis-progress/results/network_probe/` (tables as jsonl, `summ_*.py`, `fig_*.py`, figures).
* Kaggle kernel folders: `thesis-progress/decisions/active/cloud/kaggle_kernel_penalty{05,1,2}_dec_fixed`,
  `kaggle_kernel_learned_storage_dec_resume1`. Colab: `colab_cli/colab.bash` with `SUFFIX` and `PATCH`
  (the one-line patches are in `colab_cli/patches/penalty2.patch` and `penalty1.patch`, `override_penalty`
  in `configs/fleet_16/decentralised.yaml`).
* Memory notes of this work: `project_network_probe.md`, `project_learned_storage_port.md` in
  `~/.claude/projects/-home-bjarkek-Documents-thesis/memory/` (copy this folder to keep them).

## What to copy to another machine

* `~/Documents/thesis/` (2 GB, all three repos with their uncommitted work: `thesis` 10 files,
  `thesis-progress` 21 files, `slap-mapd-coupling` 3 files).
* `~/.claude/projects/-home-bjarkek-Documents-thesis/memory/` (300 KB) so the memory comes along.
* From `~/thesis_runs/`: `network_probe_2026-12-21/` (24 MB), `training/learned_storage_dec_full/` (3 MB),
  `training/nettest_mem64_congestion/` (29 MB). The rest of `~/thesis_runs` (11 GB) is not needed to read
  these results.
* Credentials are not in the folder. The Kaggle CLI and the Colab CLI need to be logged in again on the other
  machine to fetch the runs above.
