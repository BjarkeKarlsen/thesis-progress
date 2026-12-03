"""Rows of tab:app:paired:16 (Appendix L): paired differences in served share at 16 agents over
the 20 test seeds, mean, 95 % t-interval and the seeds on which the first policy serves more.
With messages under congestion-aware storage at checkpoint_000002 (X1). Uses x1.py's rows.
Run: ~/.venvs/rl/bin/python thesis-progress/results/L_results/rq_alignment_2026-11-26/apply/paired_table.py
"""
import sys, os, io, contextlib, statistics as st, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import x1
S = range(200000, 200020)
N = {"centralised": "centralised", "section": "section-based", "decentralised": "decentralised",
     "decentralised_comm": "with messages"}
def cell(a, ra, b, rb):
    d = [x1.test[a, ra][s]["served_share"] - x1.test[b, rb][s]["served_share"] for s in S]
    m = st.fmean(d); h = x1.T * st.stdev(d) / math.sqrt(20)
    f = lambda v: f"${v:.3f}$" if v < 0 else f"{v:.3f}"
    return f"{f(m)} [{f(m-h)}, {f(m+h)}] ({sum(x > 0 for x in d)})"
print("% between controllers, same rule")
for a, b in [("centralised", "section"), ("centralised", "decentralised"), ("centralised", "decentralised_comm"),
             ("section", "decentralised"), ("section", "decentralised_comm"), ("decentralised_comm", "decentralised")]:
    print(f"    {N[a]} $-$ {N[b]} & " + " & ".join(cell(a, r, b, r) for r in ("fixed", "demand", "congestion")) + " \\\\")
print("% between rules, same controller: demand - fixed, congestion - demand")
for a in N:
    print(f"    {N[a]} & " + cell(a, "demand", a, "fixed") + " & " + cell(a, "congestion", a, "demand") + " \\\\")
