"""Variants of our Token Passing on Ma et al.'s large map (task B in bench_large_tasks.md).

The paper leaves open the order the token is given in and which start cells the agents use. This
reruns our Token Passing (same code as the benchmark) with one of those changed, to see whether it
moves the service time towards the published 463 (100 agents) and 284 (500 agents).

    python scripts/ma2017_variants.py --agents 100 --seeds 0 1 2 3 4 --variants base order_random ...
        --out DIR

Variants (each changes one thing, the rest is the benchmark's):
  base          random start cells, agents ask in id order. Must equal the benchmark rows.
  order_reverse agents ask in falling id order
  order_random  agents ask in a random order, drawn again at every step
  starts_top    the first N of the 632 cells, top rows first
  starts_left   N cells drawn at random from the left half only

One JSON line per run goes to DIR/variants.jsonl: the service time and makespan, the step of the
first finished task, tasks finished by step 50, 100 and 200 (the paper's curve starts at about 45
and is about 25 at step 100 for 100 agents), and the 100-step window peak. Runs already in the file
are skipped, so the script can be restarted.
"""

from __future__ import annotations

import argparse
import json
import random
import time
from pathlib import Path

from slap_mapd_coupling.benchmarks.ma2017 import (
    MAPS,
    TaskListEnv,
    config_for,
    task_sequence,
)
from slap_mapd_coupling.core.tasks import active_tasks_by_agent
from slap_mapd_coupling.instances.grid import START, cells, grid_graph, parse_map
from slap_mapd_coupling.planners.driver import step_with_planner
from slap_mapd_coupling.planners.token_passing import TokenPassingPlanner

VARIANTS = ("base", "order_reverse", "order_random", "starts_top", "starts_left")


class OrderedTokenPassing(TokenPassingPlanner):
    """TokenPassingPlanner.assign with the order of asking as a parameter. The body is a copy of
    the planner's, so `base` is checked to give the benchmark's rows exactly."""

    def __init__(self, order: str, seed: int) -> None:
        super().__init__()
        self._order_name = order
        self._order_rng = random.Random(seed + 7)

    def _order(self, locations) -> list:
        ids = sorted(locations)
        if self._order_name == "order_reverse":
            return ids[::-1]
        if self._order_name == "order_random":
            self._order_rng.shuffle(ids)
        return ids

    def assign(self, graph, fleet, tasks, t):  # noqa: ANN001
        self._use(graph)
        locations = fleet.locations()
        self._sync(locations, t)
        held = active_tasks_by_agent(tasks, t)
        unassigned = sorted(
            (task for task in tasks if task.status(t) == "waiting"), key=lambda task: task.task_id
        )
        assignments = {}
        idle = False
        for agent_id in self._order(locations):
            if not self._asks(agent_id, t):
                continue
            here = locations[agent_id]
            task = held.get(agent_id)
            if task is not None:
                goals = (
                    (task.delivery_vertex,)
                    if task.pickup_time is not None
                    else (task.pickup_vertex, task.delivery_vertex)
                )
                self._commit(agent_id, t, self._plan(agent_id, here, goals, t, True) or (here,))
                continue
            chosen = self._take_a_task(agent_id, here, unassigned, t)
            if chosen is not None:
                task, path = chosen
                assignments[task.task_id] = agent_id
                unassigned.remove(task)
                self._commit(agent_id, t, path)
            else:
                idle = True
                self._commit(agent_id, t, self._stay_or_park(agent_id, here, unassigned, t))
        if idle:
            self._count_endpoint_wait(unassigned)
        return assignments


def starts_for(variant: str, num_agents: int, seed: int, rows) -> list:
    candidates = cells(rows, START)
    if variant == "starts_top":
        return sorted(candidates)[:num_agents]  # (row, col) order, top rows first
    if variant == "starts_left":
        width = max(col for _, col in candidates) + 1
        left = [c for c in candidates if c[1] < width // 2]
        return random.Random(seed).sample(left, num_agents)
    return random.Random(seed).sample(candidates, num_agents)  # as benchmark instance()


def run_variant(variant: str, agents: int, seed: int, frequency: float, horizon: int) -> dict:
    rows = parse_map(MAPS["large"])
    graph = grid_graph(rows, starts_for(variant, agents, seed, rows))
    sequence = task_sequence(frequency, seed, layout="large")
    planner = OrderedTokenPassing(variant, seed)
    env = TaskListEnv(graph, sequence, config_for(agents, frequency, seed, horizon), planner)
    started = time.time()
    while env.t < horizon:
        step_with_planner(env, planner)
        if len(env.tasks) == len(sequence) and all(t.finish_time is not None for t in env.tasks):
            break
    finish = sorted(t.finish_time for t in env.tasks if t.finish_time is not None)
    service = sum(t.finish_time - t.release_time for t in env.tasks if t.finish_time is not None)

    def by(step: int) -> int:
        return sum(1 for f in finish if f <= step)

    window = max((by(s) - by(s - 100) for s in range(100, (finish[-1] if finish else 100) + 1)), default=0)
    return {
        "variant": variant,
        "agents": agents,
        "seed": seed,
        "frequency": frequency,
        "horizon": horizon,
        "finished": len(finish),
        "makespan": finish[-1] if len(finish) == len(sequence) else None,
        "service_time": service / len(finish) if finish else None,
        "first_finish": finish[0] if finish else None,
        "finished_by_50": by(50),
        "finished_by_100": by(100),
        "finished_by_200": by(200),
        "window_peak": window,
        "num_diverged": planner.num_diverged,
        "seconds": round(time.time() - started, 1),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--agents", type=int, default=100)
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    parser.add_argument("--variants", nargs="+", default=list(VARIANTS), choices=VARIANTS)
    parser.add_argument("--frequency", type=float, default=50.0)
    parser.add_argument("--horizon", type=int, default=10_000)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    path = args.out / "variants.jsonl"
    done = set()
    if path.exists():
        for line in path.read_text().splitlines():
            row = json.loads(line)
            done.add((row["variant"], row["agents"], row["seed"]))
    for seed in args.seeds:
        for variant in args.variants:
            if (variant, args.agents, seed) in done:
                continue
            row = run_variant(variant, args.agents, seed, args.frequency, args.horizon)
            with path.open("a") as handle:
                handle.write(json.dumps(row) + "\n")
            print(json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
