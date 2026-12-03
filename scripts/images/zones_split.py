"""Figure for sec:pf:controllers: how the floor of a small warehouse is split into zones.

The zone panel of claim_mask.py without the halo and the agents, so the Problem Formulation can
show the split before the Method has the halo. Zones are blocks of neighbouring aisles in the
viewer's zone tints, as in warehouses.py panel (b).

Run from the workspace root:

    python3 thesis-progress/scripts/images/zones_split.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from base import OUT, PG, aisle_node, dock_mark, plt, shelf_slot, work_mark  # noqa: E402
from claim_mask import AISLES, ROWS, graph, zone_of  # noqa: E402
from warehouses import GROUP_COLOURS, ZONE_EDGE, ZONE_TINT, _tint  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch, Rectangle  # noqa: E402


def main():
    pos, role, adj = graph()
    _, cuts = zone_of(0)
    fig, ax = plt.subplots(figsize=(9, 3.9))
    low, high = -1.5, ROWS + 2.5
    edges = [AISLES[0] - 0.6] + cuts + [AISLES[-1] + 0.6]
    for z in range(len(edges) - 1):
        ax.add_patch(Rectangle((edges[z], low), edges[z + 1] - edges[z], high - low, lw=0,
                               fc=_tint(GROUP_COLOURS[z], ZONE_TINT), zorder=0))
        ax.text(edges[z + 1] - 0.25, high - 0.3, f"zone {z + 1}", ha="right", va="center",
                fontsize=12, color=GROUP_COLOURS[z])
    for x in cuts:
        ax.plot((x, x), (low, high), color=ZONE_EDGE, lw=1.2, ls=(0, (4, 2)), zorder=0.5)
    for (x0, y0), (x1, y1) in {tuple(sorted((pos[v], pos[w]))) for v in adj for w in adj[v]}:
        ax.plot((x0, x1), (y0, y1), color=PG["edge"], lw=1.0, zorder=1)
    for v, r in role.items():
        p = pos[v]
        if r == "aisle":
            aisle_node(ax, p, s=26)
        elif r == "shelf":
            shelf_slot(ax, *p, half=0.26)
        elif r == "workstation":
            work_mark(ax, p, s=120)
        else:
            dock_mark(ax, p, s=140)
    ax.set_xlim(edges[0] - 0.1, edges[-1] + 0.1)
    ax.set_ylim(low - 0.1, high + 0.1)
    ax.set_aspect("equal")
    ax.invert_yaxis()
    ax.axis("off")
    handles = [
        Line2D([], [], marker="s", ls="", mfc="white", mec=PG["slot_rim"], ms=8, label="shelf"),
        Line2D([], [], marker="s", ls="", mfc=PG["work_f"], mec=PG["work_e"], ms=8,
               label="workstation"),
        Line2D([], [], marker="^", ls="", mfc=PG["dock_f"], mec=PG["dock_e"], ms=9, label="dock"),
        Patch(fc=_tint(GROUP_COLOURS[1], ZONE_TINT), ec="none", label="zone"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=4, frameon=False, fontsize=11,
               labelcolor=PG["text"])
    fig.subplots_adjust(bottom=0.1, top=0.98, left=0.02, right=0.98)
    os.makedirs(OUT, exist_ok=True)
    fig.savefig(os.path.join(OUT, "zones_split.png"), dpi=200)


if __name__ == "__main__":
    main()
