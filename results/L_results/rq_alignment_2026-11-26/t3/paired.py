import sys, os, statistics, math
sys.path.insert(0, "/home/bjarkek/Documents/thesis/thesis-progress/scripts/images")
sys.path.insert(0, "/home/bjarkek/Documents/thesis/thesis-progress/scripts")
import matplotlib; matplotlib.use("Agg")
import fleet16_seeds as F
from scipy import stats
from pathlib import Path
from served_counts import rows, recount, SERVED
def byseed(arm, rule):
    for name in F.LONG:
        p = os.path.join(F.SOURCE, arm, name.format(rule=rule), SERVED, "test.jsonl")
        if os.path.exists(p):
            found = rows(Path(p), rule)
            if len(found)==20:
                return {r["seed"]: recount(r)["served_share"] for r in found}, p
def ci(d):
    n=len(d); m=statistics.fmean(d); s=statistics.stdev(d); t=stats.t.ppf(0.975,n-1); h=t*s/math.sqrt(n)
    return m, m-h, m+h, sum(x>0 for x in d), sum(x<0 for x in d)
arms=["centralised","section","decentralised","decentralised_comm"]
rules=["fixed","demand","congestion"]
D={}
for a in arms:
    for r in rules:
        D[a,r],p=byseed(a,r); print(a,r,round(statistics.fmean(D[a,r].values()),3),p)
def pr(lbl,x,y):
    assert set(x)==set(y)
    d=[x[s]-y[s] for s in sorted(x)]
    m,lo,hi,b,w=ci(d); print(f"{lbl:45s} {m:+.3f} [{lo:+.3f}, {hi:+.3f}]  better {b} worse {w}")
for r in rules:
    print("--",r)
    for a,b in [("centralised","section"),("centralised","decentralised"),("centralised","decentralised_comm"),("section","decentralised"),("section","decentralised_comm"),("decentralised_comm","decentralised")]:
        pr(f"{a} - {b}",D[a,r],D[b,r])
print("-- demand - fixed")
for a in arms: pr(a,D[a,"demand"],D[a,"fixed"])
print("-- cng - demand")
for a in arms: pr(a,D[a,"congestion"],D[a,"demand"])
print("-- keep-up counts")
for a in arms:
    print(a, [sum(u for _,u,_ in F.seeds(a,r)) for r in rules], [round(statistics.fmean(s for s,_,_ in F.seeds(a,r)),2) for r in rules], "locks", [sum(l for *_,l in F.seeds(a,r)) for r in rules])
