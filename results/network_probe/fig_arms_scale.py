"""Second figure of the network probe: where the lost time goes by arm, and what a smaller view does by fleet size."""
import json, os, collections
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.expanduser("~/thesis_runs/network_probe_2026-12-21")
def load(f): return [json.loads(l) for l in open(f)]
def mean(rows, k): return float(np.mean([(r[k] or 0) for r in rows]))
rules = ["fixed", "demand", "congestion"]; rule_label = {"fixed": "fixed", "demand": "demand", "congestion": "congestion-aware"}
arms = [("decentralised", "dec"), ("with messages", "comm"), ("section-based", "section"), ("centralised", "centralised")]
plt.rcParams.update({"font.size": 9})
fig = plt.figure(figsize=(8.2, 7.4))
gs = fig.add_gridspec(2, 5, height_ratios=[1.15, 1], hspace=0.38)
ax = [fig.add_subplot(gs[0, :]), fig.add_subplot(gs[1, 0:3])]
# A: blocked steps per pick, overridden and chosen, at 16 agents
x = 0; ticks = []; labels = []
for rule in rules:
    for name, kind in arms:
        if kind == "dec":
            rows = [r for r in load(f"{D}/{rule}_split.jsonl") if r["mode"] == "baseline"]
        else:
            f = {"comm": "decentralised_comm", "section": "section", "centralised": "centralised"}[kind]
            rows = load(f"{D}/replay_{f}_{rule}.jsonl")
        o, c = mean(rows, "mean_blocked_overridden_time"), mean(rows, "mean_blocked_chosen_time")
        ax[0].bar(x, o, color="#c0392b", label="moves the rule overturned" if x == 0 else None)
        ax[0].bar(x, c, bottom=o, color="#f0b27a", label="waits the policy chose" if x == 0 else None)
        ticks.append(x); labels.append({"decentralised":"decen-\ntralised","with messages":"with\nmessages","section-based":"section-\nbased","centralised":"central-\nised"}[name])
        x += 1
    ax[0].text(x - 2.5, ax[0].get_ylim()[1] * 0.0 + 92, rule_label[rule] + " storage", ha="center", fontsize=9)
    x += 0.8
ax[0].set_xticks(ticks); ax[0].set_xticklabels(labels, rotation=0, ha="center", fontsize=7)
ax[0].set_ylabel("blocked steps per pick, 16 agents"); ax[0].set_title("Where the lost time goes (lower is better)", fontsize=10); ax[0].set_ylim(0, 100)
ax[0].legend(frameon=False, fontsize=8, loc="upper right", bbox_to_anchor=(1.0, 0.9))
# B: change of the served share when the view is cut to 2 steps, by fleet size
col = {"fixed": "#8c8c8c", "demand": "#d98c1f", "congestion": "#2b6cb0"}
for rule in rules:
    ys = []
    for m in (16, 32, 64):
        f = f"{D}/{rule}_ablate.jsonl" if m == 16 else f"{D}/scale/{rule}_{m}_cuts.jsonl"
        by = collections.defaultdict(dict)
        for r in load(f): by[r["mode"]][r["seed_index"]] = r["served_share"]
        common = [s for s in by["baseline"] if s in by["radius_2"]]
        ys.append(np.mean([by["radius_2"][s] - by["baseline"][s] for s in common]) if common else np.nan)
    ax[1].plot([16, 32, 64], ys, marker="o", color=col[rule])
    ax[1].text(70, ys[-1] + (0.012 if rule == "fixed" else 0), rule_label[rule] + " storage", fontsize=8, va="center", color="#333333")
ax[1].axhline(0, color="black", lw=0.6)
ax[1].set_xscale("log", base=2); ax[1].set_xticks([16, 32, 64]); ax[1].set_xticklabels(["16", "32", "64"])
ax[1].set_xlim(13, 260); ax[1].set_xlabel("agents (policies trained at 16)"); ax[1].set_ylabel("change in served share\n(above 0 = served more)"); ax[1].set_title("Cutting the view to 2 steps", fontsize=10)
for a in ax: a.spines[["top", "right"]].set_visible(False)
fig.text(0.66, 0.24, "How to read the lower panel.\nEach line is one storage rule.\nAbove 0 means the policy served more\nonce it could see less. Below 0 means\nit served less.", fontsize=9, color="#555555", va="center")
plt.savefig(os.path.join(HERE, "network_probe_arms_scale.png"), dpi=170, bbox_inches="tight")
