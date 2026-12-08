"""fig:passing (sec:method:model, "How information passes"), proposed 2026-12-08.

A row of five aisle positions. Agent a_2 stands on the first, agent a_1 on the third, so the
vertex v between them is empty. Each vertex holds one number, how much of the presence of
another agent it has heard of. The toy rule of the text, new = own + mean of the neighbours,
spreads the number from the vertex of a_2 one step per round. The real rule is learned.
Run from the workspace root: ~/.venvs/rl/bin/python thesis-progress/scripts/images/passing_rounds.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from base import OUT, PG, aisle_node, plt  # noqa: E402

N = 5
START = [1.0, 0.0, 0.0, 0.0, 0.0]  # another agent, a_2, stands on the first vertex


def one_round(x):
    new = []
    for i, own in enumerate(x):
        nb = [x[j] for j in (i - 1, i + 1) if 0 <= j < len(x)]
        new.append(own + sum(nb) / len(nb))
    return new


rounds = [START]
for _ in range(2):
    rounds.append(one_round(rounds[-1]))
TITLES = ["start", "after round 1", "after round 2"]

fig, axes = plt.subplots(3, 1, figsize=(6.4, 4.6))
for ax, title, x in zip(axes, TITLES, rounds):
    for i in range(N - 1):
        ax.plot([i, i + 1], [0, 0], color=PG["edge"], lw=2.2, zorder=1)
    for i, val in enumerate(x):
        aisle_node(ax, (i, 0), s=330, zorder=3)
        ax.text(i, 0.42, f"{val:g}", fontsize=13, color=PG["text"], ha="center", va="bottom", zorder=5)
    for i in (0, 2):
        ax.scatter(i, 0, s=170, c=PG["to_pickup"], zorder=4)
    ax.text(-0.75, 0, title, fontsize=12, color=PG["transit"], ha="right", va="center")
    ax.set_xlim(-2.6, N - 0.4)
    ax.set_ylim(-0.75, 1.05)
    ax.axis("off")
# names under the last row
low = axes[-1]
low.set_ylim(-1.05, 1.05)
for i, name in ((0, "$a_2$"), (1, "$v$"), (2, "$a_1$")):
    low.text(i, -0.5, name, fontsize=13, color=PG["transit"], ha="center", va="top")

out = os.path.join(OUT, "passing_rounds.png")
fig.savefig(out)
print(out)
