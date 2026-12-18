"""
fig:windowreach (Method, Messages). How far a decentralised agent can know, without and with
messages, on the same small warehouse graph as fig:controllers-example (mini.py). Drawn at a
smaller scale than the trained runs, d_obs = 3 and L = 1, so the picture stays readable. [A258]
Purple is the field of view of a_1 (what it reads), blue the vertices its own embedding holds
something about (within L of a_1), orange the vertices the embedding of a_2 holds something about
(within L of a_2), which a_1 learns through the message. The orange vertices outside the purple
field of view are what the message adds beyond it. a_2 is drawn in both panels. Vertices outside the field of view and outside
the message are greyed out. Short panel titles ([A104]).
"""
import matplotlib.pyplot as plt
import networkx as nx

from base import OUT, C
from mini import mini_graph, draw_mini


def put_agent(ax, pos, node, label, dx=0, dy=0):
    """The agent mark of the viewer with its name inside it, so no label crosses a vertex. [A258]"""
    ax.scatter(*pos[node], s=330, c=C["agent"], zorder=5, edgecolors="white", linewidths=1.3)
    ax.text(pos[node][0], pos[node][1], label, color="white", fontsize=7, ha="center", va="center", zorder=6)

D_OBS, L = 3, 1
A1, A2 = "1_2", "1_5"      # a_2 stands D_OBS steps from a_1
DEC_F, DEC_E = "#eadcf2", C["comm"]


def _within(G, n, r):
    return set(nx.single_source_shortest_path_length(G, n, cutoff=r))


def _panel(ax, G, pos, messages):
    fov = _within(G, A1, D_OBS)
    own = _within(G, A1, L)
    draw_mini(ax, G, pos, dim=True)
    nx.draw_networkx_nodes(G, pos, nodelist=sorted(fov), node_color=DEC_F, edgecolors=DEC_E,
                           node_size=520, ax=ax, linewidths=1.4)
    nx.draw_networkx_nodes(G, pos, nodelist=sorted(own), node_color=C["store_f"],
                           edgecolors=C["store_e"], node_size=520, ax=ax, linewidths=1.6)
    put_agent(ax, pos, A1, r"$a_1$")
    if not messages:
        # a_2 stands in the same place, its message is not heard
        put_agent(ax, pos, A2, r"$a_2$")
    if messages:
        sent = _within(G, A2, L) - own
        beyond = sent - fov
        nx.draw_networkx_nodes(G, pos, nodelist=sorted(sent), node_color=C["del_f"],
                               edgecolors=C["del_e"], node_size=520, ax=ax, linewidths=1.6)
        put_agent(ax, pos, A2, r"$a_2$")
        ax.annotate("", xy=(pos[A1][0] + 0.18, pos[A1][1] + 0.34),
                    xytext=(pos[A2][0] - 0.18, pos[A2][1] + 0.34),
                    arrowprops=dict(arrowstyle="-|>", color=C["comm"], lw=2.0,
                                    connectionstyle="arc3,rad=0.35"))


def window_receptive():
    fig, axes = plt.subplots(2, 1, figsize=(4.6, 3.5))  # [A258] small, wrapped beside the text
    for ax, messages, title in zip(axes, (False, True), ("(a) Without messages", "(b) With messages")):
        G, pos = mini_graph(rows=3, cols=8, dx=1.1, dy=1.0)
        _panel(ax, G, pos, messages)
        ax.set_title(title, fontsize=9, color=C["text"])
        ax.set_xlim(-0.6, 8.3); ax.set_ylim(-2.6, 0.9)
        ax.set_aspect("equal"); ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(f"{OUT}/window_receptive.png"); plt.close(fig)


if __name__ == "__main__":
    window_receptive()
