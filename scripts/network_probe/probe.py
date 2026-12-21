"""Look inside a trained decentralised policy (no messages, no pooling).

Two questions, one for each way a network can fail.
  Is the field of view too small for the choice?   (what does the network read, how far out?)
  Is the network too weak to use what it reads?     (does what it reads change what it does?)

The checkpoint is played unchanged. A hook on the window lookup (`module.encoder.lookup`) takes
the padded window of every agent after it is built and can change it before the encoder reads it.
Nothing in slap_mapd_coupling is edited, so the code stays as it was trained and evaluated.

influence  Plays the policy as trained. Every `--every` steps it also plays every agent's window
           through the network again with one input taken away, and with the gradient on.
             * change of the choice when an input is removed: how often the most likely move
               changes, and how far the move probabilities move (total variation distance).
             * the same when every vertex farther than k steps from the agent is removed.
               With L = 2 rounds and one more step for the move score the network reads 3 steps
               at most, so k >= 3 must change nothing. That is a check of the reading, not a
               result.
             * the gradient of the log probability of the likeliest move with respect to the
               vertex features, summed by distance from the agent and by feature. It says where
               the network looks.
             * how often the agent waits, by how many agents stand within one and two steps, and
               by how far the goal is.
ablate     Plays whole episodes with one input taken away all the time, so the choices change the
           traffic. It reports the served share, so the cost of losing an input is in the
           measure the thesis uses.

Run with ~/.venvs/rl/bin/python, without -I (the editable install must be found). The warehouse
tables are found with SLAP_WAREHOUSE_STORE=~/thesis_runs/warehouses.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any, Callable, Mapping, Optional

import numpy as np
import torch
from ray.rllib.core.columns import Columns

from slap_mapd_coupling.evaluation.evaluator import run_episode
from slap_mapd_coupling.training.config import split_seeds
from slap_mapd_coupling.training.evaluate_run import checkpoints_of, load_run_spec
from slap_mapd_coupling.training.policy import ModulePolicy, _batch
from slap_mapd_coupling.training.scaling_probe import probe_spec, probe_study
from slap_mapd_coupling.training.spec import SeedSplitConfig, build_experiment_config, load_spec
from slap_mapd_coupling.training.trainer import load_module

# The columns of node_features (models/gnn_encoder.py).
STORAGE, DELIVERY, ENDPOINT, TRANSIT, RELATIVE, OCCUPIED, CLAIMED, RECEIVING, LABEL = range(9)
FEATURE_NAMES = [
    "storage", "delivery", "endpoint", "transit", "goal direction", "occupied", "claimed",
    "receiving", "goal distance",
]
LABEL_SCALE = 50.0  # the distance label is the distance divided by this ([A82])
MAX_HOP = 6

# Inputs taken away. A mode is a function of the padded window that returns the changed window.
OTHERS = "no_other_agents"
CROWD = "no_crowding_signal"
GOAL = "no_goal"
KIND = "no_vertex_kind"
RADIUS = "radius_"
INPUT_MODES = [OTHERS, CROWD, GOAL, KIND]
RADII = [1, 2, 3, 4]


# ------------------------------------------------------------------ the window
def hop_distance(window: Mapping[str, torch.Tensor]) -> torch.Tensor:
    """Steps from the agent's own vertex to every vertex of its window, [B, N], over the edges
    both ways. A vertex that cannot be reached gets 99."""
    features = window["node_features"]
    batch, nodes = features.shape[0], features.shape[1]
    edges = window["edge_index"].long()
    real = window["edge_mask"] > 0
    adjacency = torch.zeros(batch, nodes, nodes)
    rows = torch.arange(batch)[:, None].expand_as(real)
    adjacency[rows[real], edges[..., 0][real], edges[..., 1][real]] = 1.0
    adjacency = ((adjacency + adjacency.transpose(1, 2)) > 0).float()
    distance = torch.full((batch, nodes), 99, dtype=torch.long)
    frontier = torch.zeros(batch, nodes)
    frontier[torch.arange(batch), window["own_index"].long()] = 1.0
    distance[frontier > 0] = 0
    seen = frontier.clone()
    for hop in range(1, 12):
        step = (torch.bmm(adjacency, frontier.unsqueeze(-1)).squeeze(-1) > 0).float() * (1 - seen)
        if step.sum() == 0:
            break
        distance[step > 0] = hop
        seen = seen + step
        frontier = step
    return distance * (window["node_mask"] > 0).long() + 99 * (window["node_mask"] <= 0).long()


def apply_mode(window: dict[str, Any], mode: Optional[str]) -> dict[str, Any]:
    """The window with one input taken away. None changes nothing."""
    if mode is None:
        return window
    out = dict(window)
    features = window["node_features"].clone()
    if mode == OTHERS:
        features[..., [OCCUPIED, CLAIMED]] = 0.0
    elif mode == CROWD:
        out["congestion"] = torch.zeros_like(window["congestion"])
    elif mode == GOAL:
        features[..., [RELATIVE, LABEL]] = 0.0
    elif mode == KIND:
        features[..., [STORAGE, DELIVERY, ENDPOINT, TRANSIT, RECEIVING]] = 0.0
    elif mode == "no_goal_label":
        features[..., LABEL] = 0.0
    elif mode == "no_goal_direction":
        features[..., RELATIVE] = 0.0
    elif mode.startswith("others_beyond_") or mode.startswith("goal_beyond_"):
        # Only the vertices farther than k steps lose the input. The nearer ones keep it.
        reach = int(mode.rsplit("_", 1)[1])
        columns = [OCCUPIED, CLAIMED] if mode.startswith("others") else [RELATIVE, LABEL]
        far = (hop_distance(window) > reach).unsqueeze(-1)
        features[..., columns] = features[..., columns] * (~far).float()
    elif mode.startswith(RADIUS):
        reach = int(mode[len(RADIUS):])
        keep = (hop_distance(window) <= reach) & (window["node_mask"] > 0)
        features = features * keep.unsqueeze(-1).float()
        edges = window["edge_index"].long()
        both = torch.gather(keep, 1, edges[..., 0]) & torch.gather(keep, 1, edges[..., 1])
        out["node_mask"] = keep.float()
        out["edge_mask"] = window["edge_mask"] * both.float()
    else:
        raise ValueError(f"unknown mode {mode}")
    out["node_features"] = features
    return out


class WindowHook:
    """Sits after the window lookup of a module. `mode` is applied to every window it builds,
    `grad` makes the vertex features a leaf that needs a gradient, and `last` is the window the
    network read on the latest call, as it read it."""

    def __init__(self, module: Any) -> None:
        self.mode: Optional[str] = None
        self.grad = False
        self.last: dict[str, Any] = {}
        lookup = module.encoder.lookup
        original = lookup.forward

        def forward(obs: Any) -> dict[str, Any]:
            window = apply_mode(original(obs), self.mode)
            if self.grad:
                window["node_features"] = window["node_features"].detach().requires_grad_(True)
            self.last = window
            return window

        lookup.forward = forward  # type: ignore[method-assign]


# ------------------------------------------------------------------ the policy
def legal_probabilities(logits: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """Softmax over the legal slots only. The largest logit is taken among the legal ones, since
    an illegal slot can be far above them and would underflow every legal weight to zero."""
    legal = np.where(mask > 0, logits, -np.inf)
    shifted = legal - legal.max(axis=-1, keepdims=True)
    weights = np.exp(shifted)
    return weights / weights.sum(axis=-1, keepdims=True)


class ProbingPolicy(ModulePolicy):
    """ModulePolicy that plays as trained and, every `every` steps, probes the same windows."""

    def __init__(self, module: Any, every: int) -> None:
        super().__init__(module)
        self.hook = WindowHook(module)
        self.every = every
        self.records: list[dict[str, Any]] = []
        self.tallies: dict[str, dict[str, list[float]]] = {}
        self.attribution_hop = np.zeros(MAX_HOP + 1)
        self.attribution_feature = np.zeros(9)
        self.attribution_n = 0

    def _logits(self, batch: dict, grad: bool = False) -> torch.Tensor:
        """The raw logits of the likeliest-move head. RLlib's _forward_inference runs under
        no_grad, so this calls the same _forward it wraps, after the same split of the action
        mask from the observation. The mask is applied by the caller."""
        _, batch = self._module._preprocess_batch(batch)
        with torch.set_grad_enabled(grad):
            out = self._module._forward(batch)
        return out[Columns.ACTION_DIST_INPUTS]

    def __call__(self, observations: Mapping[str, Mapping[str, Any]], t: int) -> dict[str, int]:
        slots = super().__call__(observations, t)
        if t % self.every == 0 and observations:
            self._probe(observations, slots, t)
        return slots

    def _probe(self, observations: Mapping[str, Mapping[str, Any]], slots: dict[str, int], t: int) -> None:
        agents = list(observations)
        mask = np.stack([np.asarray(observations[a]["action_mask"]) for a in agents])
        batch = _batch([observations[a] for a in agents])
        self.hook.mode = None
        base = legal_probabilities(self._logits(batch).numpy(), mask)
        window = self.hook.last
        hops = hop_distance(window).numpy()
        features = window["node_features"].numpy()
        top = base.argmax(axis=1)
        rows = np.arange(len(agents))

        # ---- an input taken away
        for mode in INPUT_MODES + [f"{RADIUS}{k}" for k in RADII]:
            self.hook.mode = mode
            other = legal_probabilities(self._logits(_batch([observations[a] for a in agents])).numpy(), mask)
            tally = self.tallies.setdefault(mode, {"change": [], "tv": []})
            tally["change"] += list((other.argmax(axis=1) != top).astype(float))
            tally["tv"] += list(0.5 * np.abs(other - base).sum(axis=1))
        self.hook.mode = None

        # ---- the gradient of the likeliest move, by distance and by feature
        self.hook.grad = True
        logits = self._logits(_batch([observations[a] for a in agents]), grad=True)
        leaf = self.hook.last["node_features"]
        legal = torch.as_tensor(mask > 0)
        masked = logits.masked_fill(~legal, float("-inf"))
        chosen = masked[torch.arange(len(agents)), torch.as_tensor(top)]
        (chosen - torch.logsumexp(masked, dim=1)).sum().backward()
        self.hook.grad = False
        scale = (leaf.grad * leaf.detach()).abs().numpy()  # [B, N, 9]
        for row in rows:
            total = scale[row].sum()
            if total <= 0:
                continue
            for hop in range(MAX_HOP + 1):
                self.attribution_hop[hop] += scale[row][hops[row] == hop].sum() / total
            self.attribution_feature += scale[row].sum(axis=0) / total
            self.attribution_n += 1

        # ---- when it waits
        own = window["own_index"].numpy()
        for row, agent in enumerate(agents):
            occupied = features[row, :, OCCUPIED] > 0.5
            self.records.append(
                {
                    "t": t,
                    "p_wait": float(base[row, 0]),
                    "waited": int(slots[agent] == 0),
                    "others_1": int((occupied & (hops[row] <= 1) & (hops[row] >= 1)).sum()),
                    "others_2": int((occupied & (hops[row] <= 2) & (hops[row] >= 1)).sum()),
                    "others_5": int((occupied & (hops[row] <= 5) & (hops[row] >= 1)).sum()),
                    "goal_steps": float(features[row, own[row], LABEL] * LABEL_SCALE),
                    "legal_moves": int(mask[row, 1:].sum()),
                }
            )


class FixedModePolicy(ModulePolicy):
    """ModulePolicy that plays with one input taken away from every window."""

    def __init__(self, module: Any, mode: Optional[str]) -> None:
        super().__init__(module)
        hook = WindowHook(module)
        hook.mode = mode


# ------------------------------------------------------------------ playing
def episode(
    run: Path,
    checkpoint: Path,
    seed_index: int,
    steps: int,
    make: Callable[[Any], ModulePolicy],
    target: Optional[Path] = None,
) -> tuple[Any, Any]:
    """One episode of `checkpoint` on the test seed `seed_index`. With `target`, a config of a bigger
    fleet (configs/fleet_32/decentralised.yaml), the episode is played in that warehouse with that
    many agents, as scaling_probe does. The policy stays as trained at 16 agents."""
    run_spec = load_run_spec(run)
    spec = probe_spec(run_spec, load_spec(target) if target else run_spec, None, steps, 0)
    split = SeedSplitConfig(
        training_seed=spec.experiment.seed,
        train_seed_count=spec.train_seed_count,
        validation_seed_count=spec.validation_seed_count,
        test_seed_count=max(spec.test_seed_count, 20),  # some saved specs list 6, the results use the same 20
    )
    seed = split_seeds(split).test[seed_index]
    # Every probe of a store prepares the same seeds, as scaling_probe asks. A probe that prepares only its own
    # seed rewrites the store's manifest, and a probe of another seed running at the same time then fails.
    study = probe_study(spec, seed, split_seeds(split).test)
    module = load_module(checkpoint)
    lookup = module.encoder.lookup
    lookup._pool = study.pool
    lookup._tables.clear()
    lookup._joined.clear()
    built = study.pool.warehouse(seed)
    policy = make(module)
    metrics = run_episode(
        built.instance.graph, built.skus, built.counts, built.capacities,
        build_experiment_config(spec, seed), None,
        positions=built.instance.positions, policy=policy, encoding_config=study.arm.encoding,
        zones=built.zones, pooling=study.arm.pooling, pool=study.pool,
    )  # fmt: skip
    return metrics, policy


def summarise(policy: ProbingPolicy) -> dict[str, Any]:
    out: dict[str, Any] = {"inputs": {}}
    for mode, tally in policy.tallies.items():
        out["inputs"][mode] = {
            "top_move_changes": float(np.mean(tally["change"])),
            "probability_moved_tv": float(np.mean(tally["tv"])),
            "n": len(tally["change"]),
        }
    n = max(policy.attribution_n, 1)
    out["gradient_share_by_hop"] = (policy.attribution_hop / n).round(4).tolist()
    out["gradient_share_by_feature"] = {
        name: round(float(value / n), 4) for name, value in zip(FEATURE_NAMES, policy.attribution_feature)
    }
    rows = policy.records
    waited = np.array([r["waited"] for r in rows], dtype=float)
    out["wait_share"] = float(waited.mean()) if len(rows) else None
    out["mean_p_wait"] = float(np.mean([r["p_wait"] for r in rows])) if rows else None

    def split(name: str, bins: list[tuple[str, Callable[[dict], bool]]]) -> dict[str, Any]:
        result = {}
        for label, test in bins:
            part = [r for r in rows if test(r)]
            result[label] = {
                "n": len(part),
                "waits": round(float(np.mean([r["waited"] for r in part])), 4) if part else None,
            }
        return result

    out["waits_by_others_within_1"] = split(
        "others_1", [(label, lambda r, k=k: r["others_1"] == k if k < 2 else r["others_1"] >= 2) for label, k in [("0", 0), ("1", 1), ("2+", 2)]]
    )
    out["waits_by_others_within_2"] = split(
        "others_2", [("0", lambda r: r["others_2"] == 0), ("1 to 2", lambda r: 1 <= r["others_2"] <= 2), ("3+", lambda r: r["others_2"] >= 3)]
    )
    out["waits_by_goal_steps"] = split(
        "goal_steps", [("0 to 5", lambda r: r["goal_steps"] <= 5), ("6 to 15", lambda r: 5 < r["goal_steps"] <= 15), ("16 to 30", lambda r: 15 < r["goal_steps"] <= 30), ("over 30", lambda r: r["goal_steps"] > 30)]
    )
    out["waits_alone_and_free"] = split(
        "free", [("no agent within 2 steps and 2+ legal moves", lambda r: r["others_2"] == 0 and r["legal_moves"] >= 2)]
    )
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=["influence", "ablate"])
    parser.add_argument("run_dir", type=Path)
    parser.add_argument("--checkpoint", type=int, required=True, help="the number of the checkpoint")
    parser.add_argument("--steps", type=int, default=3000)
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1])
    parser.add_argument("--every", type=int, default=5)
    parser.add_argument("--modes", nargs="+", default=None, help="ablate only; baseline is always played")
    parser.add_argument("--target", type=Path, default=None, help="a bigger fleet's config, to play the policy there")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    checkpoint = next(c for c in checkpoints_of(args.run_dir) if int(c.name.split("_")[-1]) == args.checkpoint)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    for seed_index in args.seeds:
        started = time.perf_counter()
        if args.command == "influence":
            metrics, policy = episode(args.run_dir, checkpoint, seed_index, args.steps,
                                      lambda module: ProbingPolicy(module, args.every), args.target)
            row = {"run": str(args.run_dir), "checkpoint": args.checkpoint, "seed_index": seed_index,
                   "steps": args.steps, "served_share": metrics.served_share, **summarise(policy)}
            records = args.output.with_suffix(f".seed{seed_index}.records.jsonl")
            records.write_text("\n".join(json.dumps(r) for r in policy.records), encoding="utf-8")
            with args.output.open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(row) + "\n")
            print(f"influence seed {seed_index}: served {metrics.served_share}, {time.perf_counter() - started:.0f} s", flush=True)
        else:
            for mode in [None] + (args.modes or INPUT_MODES + [f"{RADIUS}{k}" for k in RADII]):
                metrics, _ = episode(args.run_dir, checkpoint, seed_index, args.steps,
                                     lambda module, mode=mode: FixedModePolicy(module, mode), args.target)
                row = {"run": str(args.run_dir), "checkpoint": args.checkpoint, "seed_index": seed_index,
                       "steps": args.steps, "target": str(args.target) if args.target else None, "mode": mode or "baseline", "served_share": metrics.served_share,
                       "throughput": metrics.throughput, "keeps_up": metrics.keeps_up,
                       "longest_stand_still": metrics.longest_stand_still,
                       "mean_blocked_time": metrics.mean_blocked_time,
                       "mean_blocked_overridden_time": metrics.mean_blocked_overridden_time,
                       "mean_blocked_chosen_time": metrics.mean_blocked_chosen_time}
                with args.output.open("a", encoding="utf-8") as handle:
                    handle.write(json.dumps(row) + "\n")
                print(f"ablate seed {seed_index} {mode or 'baseline'}: served {metrics.served_share}, {time.perf_counter() - started:.0f} s", flush=True)


if __name__ == "__main__":
    main()
