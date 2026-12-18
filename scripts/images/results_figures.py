"""
Figures of the Results chapter that replace its tables ([A288]).

  results_served.png  served share of every test seed at 16 agents (replaces Table exp:served and
                      the old fleet16_seeds.png, which was drawn from checkpoint 3 of the policy
                      with messages under congestion-aware storage, the thesis uses checkpoint 2)
  results_change.png  how the served share changes when the storage rule changes, and when messages
                      are added, paired by seed, with 95 % intervals (replaces Tables
                      exp:storagechange and exp:controllerdiff)
  results_scale.png   served share at 8, 16, 32 and 64 agents of the 16-agent congestion-aware
                      policies, with 95 % intervals (no table before, Table app:scale:share holds
                      32 and 64 agents)

Run:  ~/.venvs/rl/bin/python thesis-progress/scripts/images/results_figures.py   (from the workspace root)
Out:  thesis-progress/scripts/Images/results_*.png, copy to thesis/Images/

Data. The 16-agent rows are those of x1.py (rq_alignment_2026-11-26/apply), the same ones that make
Table app:paired:16, so every interval is the one of that table. The 8, 32 and 64 agent rows are
those of scale_share.py. A seed locks when two agents on neighbouring vertices both stand still for
200 steps in a row, read from the lock replays as in fleet16_seeds.py. The script prints the numbers it
draws so they can be checked against the tables.
"""
import contextlib
import glob
import io
import json
import math
import os
import random
import statistics as st
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, ".."))
APPLY = os.path.join(HERE, "..", "..", "results", "L_results", "rq_alignment_2026-11-26", "apply")
sys.path.insert(0, APPLY)

from base import OUT, C, plt  # noqa: E402
from served_counts import recount  # noqa: E402

with contextlib.redirect_stdout(io.StringIO()):
    import x1  # noqa: E402  (loads the 16-agent test rows, with messages at checkpoint 2)

plt.rcParams.update({"font.size": 9})  # drawn near the printed width, so the type stays readable
SEEDS = list(range(200000, 200020))
T = x1.T
F_UP = 0.9
LOCK = 200
REPLAYS = Path.home() / "thesis_runs/locks_replay/rows"
ARMS = {"centralised": "centralised", "section": "section-based",
        "decentralised": "decentralised", "decentralised_comm": "with messages"}
COLOUR = {"centralised": C["accent"], "section": C["ep_e"],
          "decentralised": C["del_e"], "decentralised_comm": C["comm"]}
RULES = {"fixed": "fixed", "demand": "demand", "congestion": "congestion-aware"}
GREY = C["text"]


def style(ax):
    ax.grid(axis="y", color=C["edge"], alpha=0.3, lw=0.6)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)


def title(ax, text):
    ax.set_title(text, loc="left", fontsize=9, color=GREY)


def interval(values):
    m = st.fmean(values)
    h = T * st.stdev(values) / math.sqrt(len(values))
    return m, m - h, m + h


def paired(a, ra, b, rb):
    return [x1.test[a, ra][s]["served_share"] - x1.test[b, rb][s]["served_share"] for s in SEEDS]


def locked(arm, rule, seed):
    name = x1.LONG[arm][rule]
    replay = REPLAYS / f"16_{arm}_{name}_{seed}.jsonl"
    if not replay.exists():
        return False
    return json.loads(replay.read_text().splitlines()[0])["longest_pair_stand_still"] >= LOCK


# ----------------------------------------------------------------------- served share per seed
def served():
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 3.5), sharey=True)
    rng = random.Random(0)
    print("served share per seed: mean, seeds that keep up, seeds that lock")
    for ax, (rule, label) in zip(axes, RULES.items()):
        style(ax)
        ax.axhline(F_UP, color=C["node"], ls="--", lw=1)
        for x, arm in enumerate(ARMS):
            rows = [x1.test[arm, rule][s] for s in SEEDS]
            locks = [locked(arm, rule, s) for s in SEEDS]
            colour = COLOUR[arm]
            for r, lk in zip(rows, locks):
                dx = rng.uniform(-0.2, 0.2)
                if lk:
                    ax.plot(x + dx, r["served_share"], "x", color=colour, ms=5, mew=1.3)
                else:
                    ax.plot(x + dx, r["served_share"], "o", ms=4, mec=colour, mew=1.1,
                            mfc=colour if r["keeps_up"] else "white")
            mean = st.fmean(r["served_share"] for r in rows)
            keep = sum(bool(r["keeps_up"]) for r in rows)
            ax.plot([x - 0.3, x + 0.3], [mean, mean], color=GREY, lw=2)
            ax.text(x, 1.17, f"{keep}", ha="center", fontsize=9, color=GREY)
            print(f"  {rule:10s} {arm:20s} {mean:.3f}  keep {keep:2d}  lock {sum(locks)}")
        ax.set_xticks(range(len(ARMS)), [v.replace("section-based", "section-\nbased")
                                         .replace("with messages", "with\nmessages")
                                         for v in ARMS.values()], fontsize=6.5)
        ax.set_xlim(-0.6, len(ARMS) - 0.4)
        ax.set_ylim(0, 1.25)
        title(ax, label)
    axes[0].set_ylabel("share of the work served")
    handles = [plt.Line2D([], [], ls="", marker="o", mec=GREY, mfc=GREY, label="seed that keeps up"),
               plt.Line2D([], [], ls="", marker="o", mec=GREY, mfc="white", label="falls behind"),
               plt.Line2D([], [], ls="", marker="x", color=GREY, mew=1.5, label="locks"),
               plt.Line2D([], [], color=GREY, lw=2, label="mean"),
               plt.Line2D([], [], color=C["node"], ls="--", lw=1, label="keeping up (0.9)"),
               plt.Line2D([], [], ls="", label="number on top: seeds that keep up, of 20")]
    fig.legend(handles=handles, loc="upper center", ncol=3, frameon=False,
               bbox_to_anchor=(0.5, 1.13), fontsize=8)
    fig.tight_layout()
    return save(fig, "results_served.png")


# ----------------------------------------------------------------------- change per comparison
def forest(ax, labels, colours, diffs, name):
    ys = list(range(len(labels)))[::-1]
    style(ax)
    ax.grid(axis="x", color=C["edge"], alpha=0.3, lw=0.6)
    ax.grid(axis="y", visible=False)
    ax.axvline(0, color=GREY, lw=1)
    for y, lab, col, d in zip(ys, labels, colours, diffs):
        m, lo, hi = interval(d)
        sure = lo > 0 or hi < 0
        ax.plot([lo, hi], [y, y], color=col, lw=2)
        ax.plot(m, y, "o", ms=8, mec=col, mew=1.6, mfc=col if sure else "white", zorder=3)
        if hi < 0:
            ax.text(m, y + 0.3, f"{m:+.2f}", ha="center", va="bottom", fontsize=8, color=GREY)
        else:
            ax.text(hi + 0.012, y, f"{m:+.2f}", ha="left", va="center", fontsize=8, color=GREY)
        print(f"  {name:12s} {lab:18s} {m:+.3f} [{lo:+.3f}, {hi:+.3f}]  higher on {sum(v > 0 for v in d)}")
    ax.set_yticks(ys, labels, fontsize=8)
    ax.set_ylim(-0.6, len(labels) - 0.2)


def change():
    fig = plt.figure(figsize=(7.6, 2.7))
    w, h, y0 = 0.215, 0.6, 0.2
    a0 = fig.add_axes([0.135, y0, w, h])
    a1 = fig.add_axes([0.40, y0, w, h], sharey=a0, sharex=a0)
    a2 = fig.add_axes([0.765, y0, w, h], sharex=a0)
    axes = [a0, a1, a2]
    names = list(ARMS)
    print("change in served share: mean [95 % interval], seeds on which it is higher")
    forest(axes[0], [ARMS[a] for a in names], [COLOUR[a] for a in names],
           [paired(a, "demand", a, "fixed") for a in names], "demand-fixed")
    title(axes[0], "demand over fixed")
    forest(axes[1], [ARMS[a] for a in names], [COLOUR[a] for a in names],
           [paired(a, "congestion", a, "demand") for a in names], "cng-demand")
    title(axes[1], "congestion-aware over demand")
    rules = list(RULES)
    forest(axes[2], [RULES[r].replace("congestion-aware", "congestion-\naware") for r in rules], [COLOUR["decentralised_comm"]] * 3,
           [paired("decentralised_comm", r, "decentralised", r) for r in rules], "messages")
    title(axes[2], "messages added")
    plt.setp(a1.get_yticklabels(), visible=False)
    a1.tick_params(axis="y", length=0)
    for ax in axes:
        ax.set_xlim(-0.25, 0.55)
        ax.set_xlabel("change in served share", fontsize=8)
        ax.tick_params(axis="x", labelsize=8)
    handles = [plt.Line2D([], [], ls="", marker="o", mec=GREY, mfc=GREY, label="clearly different from zero"),
               plt.Line2D([], [], ls="", marker="o", mec=GREY, mfc="white", label="cannot be told from zero"),
               plt.Line2D([], [], color=GREY, lw=2, label="95% interval over 20 seeds")]
    fig.legend(handles=handles, loc="upper center", ncol=3, frameon=False,
               bbox_to_anchor=(0.5, 1.02), fontsize=8)
    return save(fig, "results_change.png")


# ----------------------------------------------------------------------- scale
def scale_rows():
    root = os.path.join(HERE, "..", "..", "results", "L_results", "scaling", "perf", "rows")
    data = {}
    for f in glob.glob(root + "/*.jsonl"):
        m, rest = os.path.basename(f)[:-6].split("_", 1)
        arm, seed = rest.rsplit("_", 1)
        r = json.loads(open(f).readline())
        data.setdefault((int(m), arm), {})[int(seed)] = (recount(r)["served_share"], recount(r)["keeps_up"])
    return data


def scale():
    data = scale_rows()
    sizes = (8, 16, 32, 64)
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    style(ax)
    ax.axhline(F_UP, color=C["node"], ls="--", lw=1)
    print("served share by fleet size: mean [95 % interval], seeds that keep up")
    for k, arm in enumerate(ARMS):
        pts = []
        for m in sizes:
            if m == 16:
                shares = [x1.test[arm, "congestion"][s]["served_share"] for s in SEEDS]
                keep = sum(bool(x1.test[arm, "congestion"][s]["keeps_up"]) for s in SEEDS)
            else:
                d = data[m, arm]
                shares = [v[0] for v in d.values()]
                keep = sum(bool(v[1]) for v in d.values())
                assert len(shares) == 20, (m, arm, len(shares))
            mean, lo, hi = interval(shares)
            pts.append((mean, lo, hi))
            print(f"  {m:3d} {arm:20s} {mean:.3f} [{lo:.3f}, {hi:.3f}]  keep {keep}")
        xs = [i + (k - 1.5) * 0.11 for i in range(len(sizes))]
        ax.errorbar(xs, [p[0] for p in pts], yerr=[[p[0] - p[1] for p in pts], [p[2] - p[0] for p in pts]],
                    marker="o", ms=6, capsize=3, lw=1.6, color=COLOUR[arm], label=ARMS[arm])
    ax.set_xticks(range(len(sizes)), [str(m) for m in sizes])
    ax.set_xlabel("agents (the policies were trained at 16)")
    ax.set_ylabel("share of the work served")
    ax.set_ylim(0, 1.1)
    ax.legend(frameon=False, fontsize=8, loc="lower left", ncol=2)
    fig.tight_layout()
    return save(fig, "results_scale.png")


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path)
    plt.close(fig)
    return path


if __name__ == "__main__":
    print(served())
    print(change())
    print(scale())
