"""Token Passing at 16 agents, congestion-aware minus demand storage: blocked time per pick,
crowding and travel, paired by seed (rq_alignment T2). Run with python3."""
import json, statistics as st
T = 2.093024
d = {}
for l in open("/home/bjarkek/thesis_runs/tp_testseeds_2026-11-16/rows/load_sweep.jsonl"):
    r = json.loads(l); d.setdefault(r["storage_mode"], {})[r["seed"]] = r
seeds = sorted(d["demand"])
for f in ("mean_blocked_time", "mean_crowding", "mean_travel_time", "mean_service_time", "mean_order_completion"):
    x = [d["congestion"][s][f] - d["demand"][s][f] for s in seeds]
    m = st.mean(x); h = T * st.stdev(x) / len(x) ** .5
    print(f, f"{st.mean(d['demand'][s][f] for s in seeds):.3f} -> {st.mean(d['congestion'][s][f] for s in seeds):.3f}", f"{m:+.3f} [{m-h:+.3f}, {m+h:+.3f}]")
