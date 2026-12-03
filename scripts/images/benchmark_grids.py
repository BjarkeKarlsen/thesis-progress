"""
Our warehouse next to two MAPF benchmark maps, all drawn as cell grids ([A145], Appendix D).
(a) the small warehouse of Ma et al. (2017), the map the Token Passing check runs on
(slap-mapd-coupling benchmarks/ma2017.py, MA2017_MAP). (b) a corner of the MovingAI map
warehouse-10-20-10-2-1 (Stern et al. 2019), data/movingai/. (c) our 16-agent warehouse, seed 42
(data/warehouses_fleet.json, from warehouses_data.py).

Every cell is drawn, and a short grey line joins two cells an agent can move between, so a
cell that touches another without a move is visible. On a benchmark grid every open
neighbour is a move. In ours a shelf, workstation, dock or parking cell has one move only,
to the aisle cell beside it.

Run:  PYTHONPATH=slap-mapd-coupling/src ~/.venvs/rl/bin/python \
          thesis-progress/scripts/images/benchmark_grids.py      (from the workspace root)
Out:  thesis-progress/scripts/Images/benchmark_grids.png, copy to thesis/Images/
It also prints, per map, the share of task cells with one neighbour (the table of Appendix D).
"""
import json
import os
import statistics
import sys
from collections import Counter

from matplotlib.patches import Rectangle

sys.path.insert(0, os.path.dirname(__file__))
from base import OUT, PG, plt, role_handles  # noqa: E402
from appendix_data import panel_title  # noqa: E402

from slap_mapd_coupling.benchmarks.ma2017 import MA2017_MAP  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
MOVINGAI = os.path.join(HERE, "data", "movingai", "warehouse-10-20-10-2-1.map")
OURS = os.path.join(HERE, "data", "warehouses_fleet.json")
CROP = (0, 0, 21, 35)  # rows, columns of the MovingAI corner, the size of Ma et al.'s map
BLOCK = "#c3cad1"      # a cell with no vertex: a rack, a wall
FACE = {"": "white", "storage": "white", "delivery": PG["work_f"], "receiving": PG["dock_f"],
        "endpoint": PG["park_f"], "task": "white"}
RIM = {"storage": PG["slot_rim"], "task": PG["slot_rim"], "delivery": PG["work_e"],
       "receiving": PG["dock_e"], "endpoint": PG["park_e"]}
STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def grid_map(rows, task_cells):
    """Cells, roles and moves of a four-neighbour grid. `task_cells(r, c)` says whether an open
    cell is where a task is picked up or delivered."""
    open_ = {(r, c) for r, line in enumerate(rows) for c, ch in enumerate(line) if ch in ".eGr"}
    roles = {cell: ("task" if task_cells(*cell) else "") for cell in open_}
    moves = {(a, (a[0] + dr, a[1] + dc)) for a in open_ for dr, dc in STEPS
             if (a[0] + dr, a[1] + dc) in open_}
    return len(rows), len(rows[0]), roles, moves


def ma2017():
    rows = list(MA2017_MAP) if isinstance(MA2017_MAP, (list, tuple)) else MA2017_MAP.strip().splitlines()
    return grid_map(rows, lambda r, c: rows[r][c] == "e")


def movingai(crop=True):
    lines = open(MOVINGAI).read().splitlines()
    rows = lines[lines.index("map") + 1:]
    r0, c0, h, w = CROP if crop else (0, 0, len(rows), len(rows[0]))
    rows = [line[c0:c0 + w] for line in rows[r0:r0 + h]]
    # No task cells are given. A cell beside a rack is where a shelf would be reached.
    def beside_rack(r, c):
        return any(0 <= r + dr < h and 0 <= c + dc < w and rows[r + dr][c + dc] in "@T"
                   for dr, dc in STEPS)
    return grid_map(rows, beside_rack)


def ours(fleet=16):
    w = next(d for d in json.load(open(OURS))["sizes"] if d["fleet"] == fleet)
    xs = sorted({p[0] for p in w["positions"].values()})
    ys = sorted({p[1] for p in w["positions"].values()}, reverse=True)
    cell = {int(v): (ys.index(p[1]), xs.index(p[0])) for v, p in w["positions"].items()}
    roles = {cell[int(v)]: r for v, r in w["roles"].items()}
    moves = {(cell[int(s)], cell[int(t)]) for s, t, *_ in w["edges"]}
    return len(ys), len(xs), roles, moves


def neighbours(roles, moves):
    nb = {c: set() for c in roles}
    for a, b in moves:
        nb[a].add(b)
        nb[b].add(a)
    return nb


def draw(ax, h, w, roles, moves, title):
    ax.add_patch(Rectangle((-0.5, -0.5), w, h, fc=BLOCK, ec="none", zorder=0))
    for (r, c), role in roles.items():
        ax.add_patch(Rectangle((c - 0.5, r - 0.5), 1, 1, fc="white", ec="#e3e7eb", lw=0.4,
                               zorder=1))
    for (a, b) in moves:
        ax.plot([a[1], b[1]], [a[0], b[0]], color=PG["edge"], lw=0.9, zorder=2,
                solid_capstyle="round")
    for (r, c), role in roles.items():
        if role:
            ax.add_patch(Rectangle((c - 0.32, r - 0.32), 0.64, 0.64, fc=FACE[role], ec=RIM[role],
                                   lw=1.0, zorder=3))
    ax.set_xlim(-0.5, w - 0.5)
    ax.set_ylim(h - 0.5, -0.5)
    ax.set_aspect("equal")
    ax.axis("off")
    panel_title(ax, title)


def report(name, roles, moves):
    nb = neighbours(roles, moves)
    task = [len(nb[c]) for c, r in roles.items() if r]
    count = Counter(task)
    print(f"{name:34s} task cells {len(task):5d}, one neighbour {count[1] / len(task):.2f}, "
          f"mean neighbours {statistics.mean(task):.2f} (all cells "
          f"{statistics.mean(len(x) for x in nb.values()):.2f}), {dict(sorted(count.items()))}")


def main():
    maps = (("(a) Ma et al. (2017)", ma2017()),
            ("(b) MovingAI warehouse, a corner", movingai()),
            ("(c) ours, 16 agents", ours()))
    fig, axes = plt.subplots(1, 3, figsize=(15, 5.2),
                             gridspec_kw=dict(width_ratios=[m[1][1] for m in maps]))
    for ax, (title, (h, w, roles, moves)) in zip(axes, maps):
        draw(ax, h, w, roles, moves, title)
        report(title, roles, moves)
    # The corner cuts corridors at its edge, so the table counts the whole map.
    h, w, roles, moves = movingai(crop=False)
    report("MovingAI warehouse, whole map", roles, moves)
    for fleet in (8, 32, 64):
        h, w, roles, moves = ours(fleet)
        report(f"ours, {fleet} agents", roles, moves)
    handles = role_handles(("storage", "delivery", "receiving", "endpoint"))
    handles[0].set_label("shelf, or task cell")
    handles.append(plt.Line2D([], [], marker="s", ls="", mfc=BLOCK, mec=BLOCK, ms=10,
                              label="rack or wall"))
    handles.append(plt.Line2D([], [], color=PG["edge"], lw=1.2, label="move"))
    fig.legend(handles=handles, loc="lower center", ncol=len(handles), frameon=False,
               bbox_to_anchor=(0.5, -0.02), labelcolor=PG["text"])
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    out = os.path.join(OUT, "benchmark_grids.png")
    fig.savefig(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
