"""Served share on layout seeds against the other seeds, congestion-aware storage (2026-12-16).

    python3 -I locks_layout_table.py            prints the table and writes locks_layout_table.tex

A seed has the layout when a category has all its workstations on one-lane aisles (locks_layout.json,
cats_all_lane > 0, as in [A91] and locks_README.md step 2). Served share is the mean over the 20
test seeds of the row field served_share. 16 agents come from the long runs of fleet_16 (the same
checkpoints as the main results), 32 and 64 from the perf rows of the 16-agent policies (rows/).
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVAL = Path.home() / "thesis_runs/evaluation/fleet_16"
LONG = {"centralised": "congestion_long", "section": "congestion_long_part2",
        "decentralised": "congestion_long", "decentralised_comm": "congestion_long_part2"}
NAMES = [("centralised", "centralised"), ("section", "section-based"),
         ("decentralised", "decentralised"), ("decentralised_comm", "with messages")]
FLEETS = (16, 32, 64)

layout = json.load(open(HERE / "locks_layout.json"))
has = {m: {int(k.split("_")[1]) for k, v in layout.items()
           if k.startswith(f"{m}_") and v["cats_all_lane"] > 0} for m in FLEETS}


def shares(arm, m):
    out = {}
    if m == 16:
        p = EVAL / arm / LONG[arm] / "evaluation_served_horizon10000_warmup5000/test.jsonl"
        for line in open(p):
            d = json.loads(line)
            out[d["seed"]] = d["served_share"]
    else:
        for f in HERE.glob(f"rows/{m}_{arm}_[0-9]*.jsonl"):
            d = json.loads(open(f).readline())
            out[d["seed"]] = d["served_share"]
    return out


def mean(x):
    return sum(x) / len(x)


rows, tex = [], []
for arm, name in NAMES:
    cells = []
    for m in FLEETS:
        s = shares(arm, m)
        assert len(s) == 20, (arm, m, len(s))
        lay = [v for k, v in s.items() if k in has[m]]
        oth = [v for k, v in s.items() if k not in has[m]]
        cells.append((len(lay), mean(lay), len(oth), mean(oth)))
    rows.append((name, cells))
    tex.append(name + " & " + " & ".join(f"{c[1]:.2f} & {c[3]:.2f}" for c in cells) + r" \\")
    print(f"{name:16s}", "  ".join(f"{m}: {c[1]:.2f} ({c[0]}) vs {c[3]:.2f} ({c[2]})" for m, c in zip(FLEETS, cells)))
open(HERE / "locks_layout_table.tex", "w").write("\n".join(tex) + "\n")
