"""
fig:reach ([A246]). The example of "Update from neighbours" on its own, so the paragraph needs no other
figure. A stretch of aisle with the three vertices of the example of fig:observation, a_2 (vertex 86),
v (87) and a_1 (88), and the vertex after a_1 (89). Three rows, the vertex features and the state after
layer 1 and after layer 2. A vertex is shaded when its embedding depends on a_2's vertex. That is the
reach of the network of eq:msgpass: one step further each layer, so after L = 2 layers it holds for
every vertex up to 2 steps from a_2, and not for the vertex 3 steps away. The shading is the distance
rule only (a vertex at distance d from a_2 is shaded after r layers iff d <= r), checked by the assert.
The reach was also checked on the real encoder, see the rounds paragraph of Appendix H.

Run from the workspace root, with thesis-progress/scripts/images on the path:
    PYTHONPATH=thesis-progress/scripts/images python3 thesis-progress/scripts/images/update_reach.py
"""
import matplotlib.pyplot as plt

from base import OUT, C, PG, aisle_node

X = {"a2": 0.0, "v": 1.0, "a1": 2.0, "w": 3.0}
ORDER = ["a2", "v", "a1", "w"]
LABEL = {"a2": r"$a_2$", "v": r"$v$", "a1": r"$a_1$"}
AGENTS = ("a2", "a1")
ROWS = [(0, "vertex features"), (1, "after layer 1"), (2, "after layer 2")]
HALO_F = C["store_f"]       # light blue, the colour of what the network holds
HALO_E = C["accent"]


def distance_from_a2(name):
    return ORDER.index(name)


def shaded(name, layers):
    return distance_from_a2(name) <= layers


def reach():
    # the rule of the figure, spelled out: one step per layer, nothing further
    assert [shaded(n, 0) for n in ORDER] == [True, False, False, False]
    assert [shaded(n, 1) for n in ORDER] == [True, True, False, False]
    assert [shaded(n, 2) for n in ORDER] == [True, True, True, False]

    fig, ax = plt.subplots(figsize=(5.6, 3.3))
    for k, title in ROWS:
        y = -1.25 * k
        ax.plot([X[n] for n in ORDER], [y] * 4, color=PG["edge"], lw=2.0, zorder=1)
        for n in ORDER:
            if shaded(n, k):
                ax.scatter(X[n], y, s=1050, c=HALO_F, edgecolors=HALO_E, linewidths=1.6, zorder=2)
            aisle_node(ax, (X[n], y), s=260, zorder=3)
        for n in AGENTS:
            ax.scatter(X[n], y, s=150, c=C["agent"], zorder=5, edgecolors="white", linewidths=1.2)
        for n, lab in LABEL.items():
            off = (0, 29)
            ax.annotate(lab, (X[n], y), textcoords="offset points", xytext=off, ha="center",
                        fontsize=12, color=C["agent"] if n in AGENTS else C["text"], zorder=8)
        ax.text(-0.75, y, title, ha="right", va="center", fontsize=11, color=PG["text"])
    ax.set_xlim(-2.6, 3.5)
    ax.set_ylim(-2.9, 0.75)
    ax.set_aspect("equal")
    ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(f"{OUT}/update_reach.png")
    plt.close(fig)


if __name__ == "__main__":
    reach()
