"""The corner of the 8-agent warehouse that every example of the Problem Formulation
uses, drawn plain: positions, moves, one-way lane and the named shelves and
workstation, with no stock, agent or route. Run from the workspace root."""
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from base import OUT, C, PG
from m8 import Warehouse
from instance import CROP, SHELF_A, WORKSTATION


def corner():
    wh = Warehouse(**CROP)
    pos = wh.pos
    fig, ax = plt.subplots(figsize=(6.4, 5.0))
    wh.draw(ax)
    for v, name in ((SHELF_A, "A"), (178, "B"), (172, "C")):
        ax.annotate(name, pos[v], ha="center", va="center", fontsize=9,
                    fontweight="bold", color=PG["slot_rim"], zorder=6)
    ax.annotate("W1", pos[WORKSTATION], ha="center", va="center", fontsize=7,
                fontweight="bold", color=C["del_e"], zorder=6)
    one_way = Line2D([], [], color="#2f6fae", marker="<", ms=6, lw=2, label="one-way move")
    ax.legend(handles=wh.legend_handles() + [one_way], loc="upper center", bbox_to_anchor=(0.5, -0.01),
              ncol=3, frameon=False, fontsize=10)
    ax.set_aspect("equal"); ax.set_axis_off()
    fig.savefig(f"{OUT}/instance_corner.png"); plt.close(fig)


if __name__ == "__main__":
    corner()
