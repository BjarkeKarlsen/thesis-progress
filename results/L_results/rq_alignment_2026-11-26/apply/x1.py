"""Checks for applying rq_alignment (2026-11-26) with X1: with messages under congestion-aware
storage reported at checkpoint_000002 (the [A60]/[A111] choice at f_up 0.9).
Run: ~/.venvs/rl/bin/python thesis-progress/results/L_results/rq_alignment_2026-11-26/apply/x1.py
"""
import sys, os, json, statistics as st, math
sys.path.insert(0, "/home/bjarkek/Documents/thesis/thesis-progress/scripts")
from served_counts import recount
from scipy import stats
E = os.path.expanduser("~/thesis_runs/evaluation/fleet_16")
S = "evaluation_served_horizon10000_warmup5000"
LONG = {"centralised": {"fixed": "fixed_long_part2", "demand": "demand_long_part2", "congestion": "congestion_long"},
        "section": {"fixed": "fixed_long_part2", "demand": "demand_long_part2", "congestion": "congestion_long_part2"},
        "decentralised": {"fixed": "fixed_long", "demand": "demand_long", "congestion": "congestion_long"},
        "decentralised_comm": {"fixed": "fixed_long", "demand": "demand_long_part2", "congestion": "congestion_long_part2"}}
CK2 = ("decentralised_comm", "congestion")
def folder(arm, rule):
    f = S + ("_f09_checkpoint_000002" if (arm, rule) == CK2 else "")
    return os.path.join(E, arm, LONG[arm][rule], f)
def load(arm, rule, which):
    rs = [json.loads(l) for l in open(os.path.join(folder(arm, rule), which + ".jsonl"))]
    return rs
def chosen(arm, rule):
    return json.load(open(os.path.join(folder(arm, rule), "evaluation.json")))["chosen"]["checkpoint"]
T = stats.t.ppf(.975, 19)
def ci(d):
    m = st.fmean(d); h = T * st.stdev(d) / math.sqrt(len(d)); return f"{m:+.3f} [{m-h:+.3f}, {m+h:+.3f}] more {sum(x>0 for x in d)}"
test = {}
print("arm rule chosen | val share | test share (keep) | stalls")
gaps = []
for arm in LONG:
    for rule in LONG[arm]:
        ck = chosen(arm, rule)
        t = [r for r in load(arm, rule, "test") if r.get("role", "chosen") == "chosen" and r["storage_mode"] == rule]
        assert len(t) == 20
        test[arm, rule] = {r["seed"]: {**r, **recount(r)} for r in t}
        v = [r for r in load(arm, rule, "validation") if r["checkpoint"] == ck]
        vs = st.fmean(recount(r)["served_share"] for r in v)
        ts = st.fmean(r["served_share"] for r in test[arm, rule].values())
        ku = sum(r["keeps_up"] for r in test[arm, rule].values())
        stl = sum(r["longest_completion_gap"] > 200 for r in test[arm, rule].values())
        gaps.append(vs - ts)
        print(f"{arm:20s} {rule:10s} {ck} | {len(v)} seeds {vs:.2f} | {ts:.3f} ({ku}) | {stl}")
print("val-test gap range", round(min(gaps), 2), round(max(gaps), 2))
print("stalls total", sum(sum(r["longest_completion_gap"] > 200 for r in d.values()) for d in test.values()), "of", 20*len(test))
print("stalled runs that keep up", sum(r["keeps_up"] for d in test.values() for r in d.values() if r["longest_completion_gap"] > 200))
seeds = list(range(200000, 200020))
print("-- cng - demand, served share")
for arm in LONG:
    print(arm, ci([test[arm, "congestion"][s]["served_share"] - test[arm, "demand"][s]["served_share"] for s in seeds]))
print("-- crowding demand -> cng")
for arm in LONG:
    a = [test[arm, "demand"][s]["mean_crowding"] for s in seeds]; b = [test[arm, "congestion"][s]["mean_crowding"] for s in seeds]
    print(arm, f"{st.fmean(a):.3f} -> {st.fmean(b):.3f}", ci([y - x for x, y in zip(a, b)]))
print("-- paired under cng with ck2")
for a, b in [("centralised", "decentralised_comm"), ("section", "decentralised_comm"), ("decentralised_comm", "decentralised")]:
    print(a, "-", b, ci([test[a, "congestion"][s]["served_share"] - test[b, "congestion"][s]["served_share"] for s in seeds]))
print("-- with messages ck2 lock candidates (stand-still and hold >= 200, never replayed)")
print([s for s in seeds if test[CK2][s]["longest_stand_still"] >= 200 and test[CK2][s]["longest_two_agent_hold"] >= 200])
print("-- decentralised stall vs lock seeds, fixed")
print("stall", [s for s in seeds if test["decentralised", "fixed"][s]["longest_completion_gap"] > 200])
for arm in LONG:
    print(arm, "stalls per rule", [sum(test[arm, r][s]["longest_completion_gap"] > 200 for s in seeds) for r in ("fixed", "demand", "congestion")])
