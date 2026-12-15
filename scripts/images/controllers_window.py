"""
fig:controllers-example. The same small graph under each controller's window
(controllers_example.py), with the three agents of congestion_mini.py. A panel fades the agents
its controller does not decide for. The crowding feature delta is no longer drawn here ([A106]),
since it is only met later, in "What a decentralised agent sees". Short panel titles ([A104]).
"""
import matplotlib.pyplot as plt
import networkx as nx

plt.rcParams["hatch.linewidth"] = 0.7

from base import OUT, C
from mini import mini_graph
from controllers_example import _panel, _region, XLIM, YLIM, EGO
from mini import draw_mini
import matplotlib.patches as mp
import networkx as nx

AGENTS = {"0_0": r"$a_1$", "1_2": r"$a_2$", EGO: r"$a_3$", "0_3": r"$a_4$"}
ZONE_1 = lambda n: int(n.split("_")[1]) < 2
READ = {
    "centralised": set(AGENTS),
    "section": {a for a in AGENTS if ZONE_1(a)},
    "decentralised": {EGO},
}


def _agents(ax, G, pos, read):
    for n, lab in AGENTS.items():
        on = n in read
        ax.scatter(*pos[n], s=230, c=C["agent"], zorder=6, alpha=1.0 if on else 0.3,
                   edgecolors="white", linewidths=1.2)
        ax.annotate(lab, pos[n], textcoords="offset points", xytext=(0, 15), ha="center",
                    fontsize=11, color=C["agent"], alpha=1.0 if on else 0.35, zorder=7)


def _section(ax, G, pos):
    """[A230] Panel (b): the controller of the left zone, drawn like (c). The two zones are two
    boxes side by side, the left one blue (read) and the right one pale orange (not read). The
    strip past the zone edge (one field of view wide, d_obs = 1 here) is drawn on top, as a
    hatched continuation of the blue box. It starts where the blue box ends, in the white gap
    between the zones, and runs over the first column of the right zone."""
    col = lambda n: int(n.split("_")[1])
    left = [n for n in G if col(n) < 2]
    right = [n for n in G if col(n) >= 2]
    strip = [n for n in G if col(n) == 2]
    read = left + strip
    blue = _region(ax, left, pos, C["store_f"], C["store_e"])
    _region(ax, right, pos, C["del_f"], C["del_e"])
    blue_box = ax.patches[-2]
    pad = 0.05  # the rounded box is drawn this much beyond its stored size
    x0 = blue_box.get_x() + blue_box.get_width() + pad
    xs = [pos[n][0] for n in strip]
    ax.add_patch(mp.Rectangle((x0, blue_box.get_y() - pad), max(xs) + 0.45 - x0,
                              blue_box.get_height() + 2 * pad,
                              fc="none", ec=C["store_e"], hatch="//", lw=1.4, zorder=1))
    draw_mini(ax, G, pos, dim=True)
    draw_mini(ax, G.subgraph(read), pos)


def controllers_window():
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.4))
    for ax, mode in zip(axes, ("centralised", "section", "decentralised")):
        G, pos = mini_graph(rows=3, cols=4, dx=1.1, dy=1.0)
        if mode == "section":
            _section(ax, G, pos)
        else:
            _panel(ax, G, pos, mode, agent=False)
        _agents(ax, G, pos, READ[mode])
        ax.set_xlim(*XLIM); ax.set_ylim(*YLIM)
        ax.set_aspect("equal"); ax.set_axis_off()
    axes[0].set_title("(a) Centralised", fontsize=11, color=C["text"])
    axes[1].set_title("(b) Section-based", fontsize=11, color=C["text"])
    axes[2].set_title("(c) Decentralised", fontsize=11, color=C["text"])
    fig.tight_layout()
    fig.savefig(f"{OUT}/controllers_window.png"); plt.close(fig)


if __name__ == "__main__":
    controllers_window()
