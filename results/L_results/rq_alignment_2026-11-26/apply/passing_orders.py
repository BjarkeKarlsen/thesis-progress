"""Order service time on the learned controllers' passing seeds, checkpoint 3 and 2 for with
messages under congestion-aware storage (X1). Run with ~/.venvs/rl/bin/python."""
import sys, os, json, statistics as st
sys.path.insert(0, "/home/bjarkek/Documents/thesis/thesis-progress/results/L_results/rq_alignment_2026-11-26/apply")
sys.argv = ["x"]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import x1
for (arm, rule), d in sorted(x1.test.items()):
    p = [r["mean_order_completion"] for r in d.values() if r["keeps_up"] and r["mean_order_completion"]]
    print(arm, rule, len(p), round(st.fmean(p)) if p else None)
