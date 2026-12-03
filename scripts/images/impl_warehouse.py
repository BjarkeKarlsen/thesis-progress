"""Figure for the Implementation chapter, the warehouse generator: a generated warehouse at
16 agents (data/warehouse_m16.json, from instance_data16.py) with its parts labelled.

Run from the workspace root: python3 thesis-progress/scripts/images/impl_warehouse.py
Writes thesis-progress/scripts/Images/impl_warehouse.png.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import matplotlib.pyplot as plt

import m8
from base import OUT, PG, role_handles
m8.DATA = os.path.join(os.path.dirname(__file__), "data", "warehouse_m16.json")


GREY = PG["text"]


def bracket(ax, x, y0, y1, text, y_text=None):
    """A bracket right of the warehouse spanning y0 to y1, with its label."""
    ax.plot([x, x + 0.5, x + 0.5, x], [y0, y0, y1, y1], color=GREY, lw=1.2, clip_on=False)
    ax.text(x + 1.0, (y0 + y1) / 2 if y_text is None else y_text, text, color=GREY,
            fontsize=11, va="center", ha="left")


def main():
    wh = m8.Warehouse()
    fig, ax = plt.subplots(figsize=(10, 6.4))
    wh.draw(ax, node_scale=0.55)
    x_br = 29.4
    # Four rack blocks, each four rack rows deep, stacked around the loop.
    for k, (y0, y1) in enumerate(((25.5, 30.0), (18.0, 22.5), (9.0, 13.5), (1.5, 6.0))):
        bracket(ax, x_br, y0, y1, "rack block, four rows deep" if k == 0 else "rack block")
    # The one-way loop, two lanes in opposite directions.
    ax.plot([x_br, x_br + 0.5, x_br + 0.5, x_br], [15.0, 15.0, 16.5, 16.5], color=PG["one_way"],
            lw=1.4, clip_on=False)
    ax.text(x_br + 1.0, 15.75, "one-way loop", color=PG["one_way"], fontsize=11, va="center")
    # A two-way cross lane between blocks.
    ax.annotate("two-way cross lane", xy=(27.2, 24.0), xytext=(x_br + 1.0, 24.0), color=GREY,
                fontsize=11, va="center", arrowprops=dict(arrowstyle="-", color=GREY, lw=1.0))
    ax.text(-2.4, 33.2, "docks along the left wall", color=GREY, fontsize=11, ha="left")
    ax.legend(handles=role_handles(("storage", "delivery", "receiving", "endpoint", "")),
              loc="upper center", bbox_to_anchor=(0.45, 0.0), ncol=5, frameon=False, fontsize=11)
    ax.set_xlim(-3, 38); ax.set_ylim(-1, 34.5)
    ax.set_aspect("equal"); ax.set_axis_off()
    fig.savefig(f"{OUT}/impl_warehouse.png"); plt.close(fig)


if __name__ == "__main__":
    main()
