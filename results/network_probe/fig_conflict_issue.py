"""Figure for the note conflict_resolution_issue_2026-12-21.md: the mechanism, the arithmetic, and the training logs."""
import glob, json, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.expanduser("~/thesis_runs/training/fleet_16")
plt.rcParams.update({"font.size": 9})
fig = plt.figure(figsize=(8.2, 7.2))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05], hspace=0.38, wspace=0.28)
ax = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, :])]

# A. the mechanism
a = ax[0]; a.set_xlim(0, 10); a.set_ylim(-0.8, 6); a.set_aspect("equal"); a.axis("off"); a.set_title("What happens at a clash", fontsize=11)
for x, name, col in [(1.6, "$a_1$", "#2b6cb0"), (8.4, "$a_2$", "#d98c1f")]:
    a.add_patch(Circle((x, 4.1), 0.55, fc=col, ec="none")); a.text(x, 4.1, name, color="white", ha="center", va="center", fontsize=12)
a.add_patch(Circle((5, 4.1), 0.55, fc="white", ec="black")); a.text(5, 4.1, "$v$", ha="center", va="center", fontsize=12)
for x0, x1 in [(2.25, 4.35), (7.75, 5.65)]:
    a.add_patch(FancyArrowPatch((x0, 4.1), (x1, 4.1), arrowstyle="-|>", mutation_scale=16, lw=1.6, color="black"))
a.text(5, 5.35, "both choose to move to $v$\nat the same time", ha="center", fontsize=9)
a.text(1.6, 2.7, "goes first\nmoves, +0.9", ha="center", va="center", fontsize=8.5, color="#2b6cb0")
a.text(8.4, 2.7, "ranked second\nstays, pays 0.7", ha="center", va="center", fontsize=8.5, color="#d98c1f")
a.text(5, 0.2, "The ranking is random, fixed for the run,\nand the agents are not told it.\nNeither sees what the other chose.", ha="center", va="center", fontsize=8.5, bbox=dict(fc="#f4f4f4", ec="none", pad=4))

# B. the arithmetic
b = ax[1]
p = np.linspace(0, 1, 200)
for pen, col in [(0.5, "#a99af0"), (2.0, "#4b2fb8")]:
    try_move = 0.9 * p - (0.2 + pen) * (1 - p)
    b.plot(p, try_move, color=col, label=f"try the move, penalty {pen}")
    be = (0.2 + pen - 0.2) / (0.9 + 0.2 + pen)  # solve 0.9p-(0.2+pen)(1-p) = -0.2
    b.plot([be], [-0.2], "o", color=col); b.text(be, -0.2 - 0.33, f"{be:.2f}", color="#333333", ha="center", fontsize=9)
b.axhline(-0.2, color="black", lw=1.2, ls="--"); b.text(0.99, -0.42, "wait, pays 0.2", fontsize=9, ha="right")
b.set_xlabel("chance the move is not overturned"); b.set_ylabel("expected reward of this step"); b.set_title("When is trying worth it?\n(dots: chance above which trying beats waiting)", fontsize=9)
b.legend(frameon=False, fontsize=8, loc="lower right"); b.set_ylim(-2.4, 1.0)

# C. the training logs
c = ax[2]
def smooth(v, k=7): return np.convolve(v, np.ones(k) / k, mode="valid")
for name, d, col in [("fixed", "decentralised/fixed", "#8c8c8c"), ("demand", "decentralised/demand", "#d98c1f"), ("congestion-aware", "decentralised/congestion", "#2b6cb0")]:
    r = [json.loads(l) for l in open(glob.glob(f"{T}/{d}/*_training_progress.jsonl")[0])]
    o = smooth([x["override_rate"] for x in r]); s = smooth([x["standing_still_fraction"] for x in r])
    it = np.arange(len(o)) + 4
    c.plot(it, o, color=col, label=f"{name} storage")
    c.plot(it, s, color=col, ls=":", lw=1.2)
c.set_xlabel("training iteration (500k steps in all)"); c.set_ylabel("share of agent steps"); c.set_title("Training logs of three runs", fontsize=10)
from matplotlib.lines import Line2D
h, l = c.get_legend_handles_labels()
h += [Line2D([0], [0], color="#333333", lw=1.8), Line2D([0], [0], color="#333333", lw=1.2, ls=":")]
l += ["solid: moves overturned", "dotted: standing still"]
c.legend(h, l, frameon=False, fontsize=7.5, loc="upper right"); c.set_ylim(0, 0.8)
for x in ax[1:]: x.spines[["top", "right"]].set_visible(False)
plt.savefig(os.path.join(HERE, "conflict_issue.png"), dpi=170, bbox_inches="tight")
