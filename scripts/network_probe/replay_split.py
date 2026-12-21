"""Play the chosen checkpoint of any arm at 16 agents, as trained, and write where its lost time goes.

Blocked steps per pick are split into moves the policy chose that conflict resolution turned into a
wait (overridden) and waits the policy chose (chosen). The split is not in the older test rows.
No input is changed. Same seeds and length as probe.py ablate, so the numbers sit beside it.

    python replay_split.py ARM RUN_FOLDER CHECKPOINT --output OUT.jsonl
    ARM is centralised, section, decentralised or decentralised_comm. RUN_FOLDER is the folder of
    ~/thesis_runs/training/fleet_16/ARM/, such as fixed_long_part2.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from slap_mapd_coupling.training.config import split_seeds
from slap_mapd_coupling.training.evaluate_run import checkpoints_of, load_run_spec
from slap_mapd_coupling.training.scaling_probe import play_probe, probe_spec, probe_study
from slap_mapd_coupling.training.spec import SeedSplitConfig, load_spec


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("arm")
    parser.add_argument("run_folder")
    parser.add_argument("checkpoint", type=int)
    parser.add_argument("--steps", type=int, default=4000)
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3])
    parser.add_argument("--target", type=Path, default=None, help="a bigger fleet's config")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    run = Path.home() / "thesis_runs/training/fleet_16" / args.arm / args.run_folder
    checkpoint = next(c for c in checkpoints_of(run) if int(c.name.split("_")[-1]) == args.checkpoint)
    run_spec = load_run_spec(run)
    spec = probe_spec(run_spec, load_spec(args.target) if args.target else run_spec, None, args.steps, 0)
    split = SeedSplitConfig(
        training_seed=spec.experiment.seed,
        train_seed_count=spec.train_seed_count,
        validation_seed_count=spec.validation_seed_count,
        test_seed_count=max(spec.test_seed_count, 20),  # some saved specs list 6, the results use the same 20
    )
    seeds = split_seeds(split).test
    args.output.parent.mkdir(parents=True, exist_ok=True)
    for index in args.seeds:
        started = time.perf_counter()
        study = probe_study(spec, seeds[index], seeds)
        metrics = play_probe(study, spec, checkpoint, seeds[index], None)
        row = {
            "arm": args.arm, "run": args.run_folder, "checkpoint": args.checkpoint,
            "seed_index": index, "steps": args.steps, "target": str(args.target) if args.target else None, "served_share": metrics.served_share,
            "mean_blocked_time": metrics.mean_blocked_time,
            "mean_blocked_overridden_time": metrics.mean_blocked_overridden_time,
            "mean_blocked_chosen_time": metrics.mean_blocked_chosen_time,
            "longest_stand_still": metrics.longest_stand_still,
        }  # fmt: skip
        with args.output.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(row) + "\n")
        print(f"{args.arm} {args.run_folder} seed {index}: served {metrics.served_share}, "
              f"{time.perf_counter() - started:.0f} s", flush=True)


if __name__ == "__main__":
    main()
