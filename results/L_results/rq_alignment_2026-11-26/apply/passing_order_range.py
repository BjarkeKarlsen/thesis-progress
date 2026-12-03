"""[A153] Range of mean order service time on passing seeds at 16 agents, for the Results
sentence "Their orders take ... steps, against ... under Token Passing" (5.Experiments.tex,
"Keeping up"). Learned controllers: the long runs of long_runs_16/tables.py, with messages under
congestion-aware storage at checkpoint_000002 (X1), keep-up recounted with served_counts.recount
(f_up 0.9, [A111]). One mean per controller and storage rule over its passing seeds.
Token Passing: tp_testseeds_2026-11-16 rows, same 20 test seeds, recounted the same way.
Run: ~/.venvs/rl/bin/python thesis-progress/results/L_results/rq_alignment_2026-11-26/apply/passing_order_range.py
"""
import sys, io, contextlib, json, statistics as st
sys.path.insert(0, "/home/bjarkek/Documents/thesis/thesis-progress/results/L_results/rq_alignment_2026-11-26/apply")
sys.path.insert(0, "/home/bjarkek/Documents/thesis/thesis-progress/scripts")
sys.argv = ["x"]
with contextlib.redirect_stdout(io.StringIO()):
    import x1
from served_counts import recount

def report(name, cells):
    means = {}
    for key, rs in sorted(cells.items()):
        p = [r["mean_order_completion"] for r in rs if r["keeps_up"] and r["mean_order_completion"]]
        print(name, key, f"passing {len(p)} of {len(rs)}", f"mean {st.fmean(p):.1f}" if p else "",
              f"seeds {min(p):.0f}..{max(p):.0f}" if p else "")
        if p:
            means[key] = st.fmean(p)
    print(name, "range of cell means", f"{min(means.values()):.1f} to {max(means.values()):.1f}")

report("learned", {k: list(v.values()) for k, v in x1.test.items()})
tp = {}
for l in open("/home/bjarkek/thesis_runs/tp_testseeds_2026-11-16/rows/load_sweep.jsonl"):
    r = json.loads(l)
    tp.setdefault(r["storage_mode"], []).append({**r, **recount(r)})
report("token_passing", tp)
