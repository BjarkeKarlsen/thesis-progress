import sys, statistics, math
sys.path.insert(0, "/home/bjarkek/Documents/thesis/thesis-progress/scripts")
from served_counts import rows, recount
from pathlib import Path
from scipy import stats
B="/home/bjarkek/thesis_runs/evaluation/fleet_16/"
def get(p):
    out={}
    for r in rows(Path(p),"congestion"):
        c=recount(r); out[r["seed"]]=(c["served_share"], all(s is None or s>=0.9 for s in (c["served_share_picks"],c["served_share_putaways"])))
    return out
c2=get(B+"decentralised_comm/congestion_long_part2/evaluation_served_horizon10000_warmup5000_f09_checkpoint_000002/test.jsonl")
c3=get(B+"decentralised_comm/congestion_long_part2/evaluation_served_horizon10000_warmup5000/test.jsonl")
d=get(B+"decentralised/congestion_long/evaluation_served_horizon10000_warmup5000/test.jsonl")
cen=get(B+"centralised/congestion_long/evaluation_served_horizon10000_warmup5000/test.jsonl")
sec=get(B+"section/congestion_long_part2/evaluation_served_horizon10000_warmup5000/test.jsonl")
for n,x in [("c2",c2),("c3",c3)]:
    print(n,len(x),round(statistics.fmean(v[0] for v in x.values()),3),sum(v[1] for v in x.values()))
def ci(x,y):
    dd=[x[s][0]-y[s][0] for s in sorted(x)]; m=statistics.fmean(dd); h=stats.t.ppf(.975,19)*statistics.stdev(dd)/math.sqrt(20)
    return f"{m:+.3f} [{m-h:+.3f}, {m+h:+.3f}] better {sum(v>0 for v in dd)}"
print("c2-dec",ci(c2,d)); print("cen-c2",ci(cen,c2)); print("sec-c2",ci(sec,c2))
import json
print(json.loads(open(B+"decentralised_comm/congestion_long_part2/evaluation_served_horizon10000_warmup5000/evaluation.json").read()).get("chosen_checkpoint","?") if False else "")
