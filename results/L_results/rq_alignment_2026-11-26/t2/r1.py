import sys,os,statistics as st
sys.path.insert(0,"/home/bjarkek/Documents/thesis/thesis-progress/scripts")
from pathlib import Path
from served_counts import rows, recount, SERVED, SERVED_R1
T=2.093024
E=os.path.expanduser("~/thesis_runs/evaluation/fleet_16")
for arm in ("centralised","section","decentralised","decentralised_comm"):
    a={r["seed"]:recount(r) for r in rows(Path(E,arm,"fixed",SERVED,"test.jsonl"),"fixed")}
    b={r["seed"]:recount(r) for r in rows(Path(E,arm,"fixed",SERVED_R1,"test.jsonl"),"congestion")}
    s=sorted(a); assert s==sorted(b)
    if any(a[x] is None or b[x] is None for x in s): print(arm,"no counts"); continue
    d=[b[x]["served_share"]-a[x]["served_share"] for x in s]
    m=st.mean(d); h=T*st.stdev(d)/len(d)**.5
    print(f"{arm}: fixed {st.mean(a[x]['served_share'] for x in s):.2f} ({sum(a[x]['keeps_up'] for x in s)}) cng {st.mean(b[x]['served_share'] for x in s):.2f} ({sum(b[x]['keeps_up'] for x in s)}) diff {m:+.3f} [{m-h:+.3f},{m+h:+.3f}] higher {sum(v>0 for v in d)}")
