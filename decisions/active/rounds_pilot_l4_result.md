# Rounds pilot, L = 4 against L = 2 (result, 2026-12-14)

Status: parked. Not in the thesis. Look at it another day. Appendix H (`app:cal:rounds`) is unchanged.

## What was run

- L = 4: Kaggle kernels `bjarkekarlsen/slap-pilot-rounds-l4` (iterations 1 to 49, stopped at the 11 h limit
  at 294000 steps) and `bjarkekarlsen/slap-pilot-rounds-l4-resume1` (iterations 50 to 84, exit code 0).
  Decentralised first stage, fleet 16, demand storage, `main` at 9ada3ff, `num_rounds` 4 (the spec of the
  run folder holds it, the resume kept it). Kernel folders: `cloud/kaggle_kernel_pilot_rounds_l4` and `..._resume1`.
- L = 2 baseline: the PC run `~/thesis_runs/training/fleet_16/decentralised/demand/` (84 iterations of 6000 steps).
- L = 4 run folder at home: `~/thesis_runs/training/pilot_rounds_l4/`.
- Both have 84 iterations, so they compare at equal steps (504000).
- No L = 2 twin on Kaggle (deleted at the author's wish), so machine and L are not separated.

## Training curves, `episode_tasks_completed`, mean per block of 14 iterations

| Iterations | L = 4 | L = 2 |
|---|---|---|
| 1 to 14 | 81 | 99 |
| 15 to 28 | 121 | 135 |
| 29 to 42 | 172 | 156 |
| 43 to 56 | 143 | 151 |
| 57 to 70 | 128 | 168 |
| 71 to 84 | 124 | 181 |

- L = 4 is ahead in 26 of the 84 iterations, and in the block 29 to 42 only.
- From iteration 57 L = 2 keeps climbing, L = 4 falls back to about 125.
- Best single iteration is the same, about 240 for both.

Last block (iterations 71 to 84), L = 4 against L = 2:

| Measure | L = 4 | L = 2 |
|---|---|---|
| `episode_return_mean` | 4950 | 9180 |
| `override_rate` | 0.20 | 0.11 |
| `standing_still_fraction` | 0.42 | 0.35 |

`override_rate` is 0.22 to 0.25 for L = 4 in blocks 29 to 70, against 0.08 to 0.09 for L = 2.

## What it supports

- One run each. Per-iteration scores are noisy and no seed spread was tested.
- Reading: L = 4 does not help, and may hurt. Not a claim that it hurts.
- Training curves only. The L = 4 policy has not been evaluated at home.
- Time per iteration, about 800 s on Kaggle against about 85 s on the PC at L = 2, is mostly the machine, so it says
  nothing about the cost of L.

## If picked up again

1. Evaluate the L = 4 policy at home (`slap-mapd evaluate ~/thesis_runs/training/pilot_rounds_l4`) against the L = 2
   baseline, same seeds. That is a stronger statement than the curves.
2. Then replace the last sentence of the rounds paragraph in `thesis/Appendices/H.Training.tex`. The reason for L = 2
   is the author's own TODO (comments B2), do not invent one.
3. Copy `decentralised_demand_training_progress.jsonl` to `thesis-progress/results/training/` if it should be kept in the repo.
