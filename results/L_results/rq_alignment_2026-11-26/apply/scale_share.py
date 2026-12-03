"""Served share at 8, 32 and 64 agents of the 16-agent congestion-aware policies (test of scale),
recounted with served_counts.recount, mean with 95 % t-interval, keep-up count, and paired
differences of the centralised controller against each other (rq_alignment T1, tab:app:scale:share).
Run: ~/.venvs/rl/bin/python thesis-progress/results/L_results/rq_alignment_2026-11-26/apply/scale_share.py
"""
import sys, json, glob, os, statistics as st, math
sys.path.insert(0, "/home/bjarkek/Documents/thesis/thesis-progress/scripts")
from served_counts import recount
from scipy import stats
R = "/home/bjarkek/Documents/thesis/thesis-progress/results/L_results/scaling/perf/rows"
T = stats.t.ppf(.975, 19)
D = {}
for f in glob.glob(R + "/*.jsonl"):
    m, rest = os.path.basename(f)[:-6].split("_", 1); arm, s = rest.rsplit("_", 1)
    r = json.loads(open(f).readline()); c = recount(r)
    D.setdefault((int(m), arm), {})[int(s)] = (c["served_share"], c["keeps_up"], r["checkpoint"], r["storage_mode"], r["arrival_rate"])
def ci(x):
    mm = st.fmean(x); h = T * st.stdev(x) / math.sqrt(len(x)); return mm, mm - h, mm + h
for (m, arm), d in sorted(D.items()):
    sh = [v[0] for v in d.values()]
    print(m, arm, len(d), "share %.3f [%.3f, %.3f]" % ci(sh), "keep", sum(v[1] for v in d.values()),
          sorted(set(v[2] for v in d.values())), sorted(set(v[3] for v in d.values())), sorted(set(v[4] for v in d.values())))
for m in (8, 32, 64):
    for b in ("section", "decentralised", "decentralised_comm"):
        if (m, b) in D and (m, "centralised") in D:
            s = sorted(D[m, "centralised"]); x = [D[m, "centralised"][k][0] - D[m, b][k][0] for k in s]
            print(m, "centralised -", b, "%.3f [%.3f, %.3f]" % ci(x), "more", sum(v > 0 for v in x))
for m in (32, 64):
    s = sorted(D[m, "section"]); x = [D[m, "decentralised"][k][0] - D[m, "section"][k][0] for k in s]
    print(m, "decentralised - section", "%.3f [%.3f, %.3f]" % ci(x))
