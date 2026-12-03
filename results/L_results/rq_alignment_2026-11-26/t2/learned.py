import sys,os,json,statistics as st
sys.path.insert(0,"/home/bjarkek/Documents/thesis/thesis-progress/scripts")
from pathlib import Path
from served_counts import rows, recount, SERVED
T=2.093024
LONG={"centralised":{"fixed":"fixed_long_part2","demand":"demand_long_part2","congestion":"congestion_long"},
 "section":{"fixed":"fixed_long_part2","demand":"demand_long_part2","congestion":"congestion_long_part2"},
 "decentralised":{"fixed":"fixed_long","demand":"demand_long","congestion":"congestion_long"},
 "decentralised_comm":{"fixed":"fixed_long","demand":"demand_long_part2","congestion":"congestion_long_part2"}}
E=os.path.expanduser("~/thesis_runs/evaluation/fleet_16")
def get(arm,rule):
    rs=rows(Path(E,arm,LONG[arm][rule],SERVED,"test.jsonl"),rule); assert len(rs)==20
    out={}
    for r in rs:
        c=recount(r); out[r["seed"]]=(c["served_share"],c["keeps_up"],r)
    return out
def ci(x):
    n=len(x); m=st.mean(x); h=T*st.stdev(x)/n**0.5; return m,m-h,m+h
for arm in LONG:
    d={k:get(arm,k) for k in ("fixed","demand","congestion")}
    seeds=sorted(d["demand"]); assert seeds==sorted(d["congestion"])==sorted(d["fixed"])
    print(arm, " ".join(f"{k} {st.mean(v[s][0] for s in seeds):.2f} ({sum(v[s][1] for s in seeds)})" for k,v in d.items()))
    diff=[d["congestion"][s][0]-d["demand"][s][0] for s in seeds]
    m,lo,hi=ci(diff); print(f"   cng-dem served share {m:+.3f} [{lo:+.3f},{hi:+.3f}] seeds higher {sum(x>0 for x in diff)}")
    for k in ("demand","congestion"):
        print(f"   {k}: blocked/pick {st.mean([d[k][s][2]['mean_blocked_time'] for s in seeds if d[k][s][2]['mean_blocked_time'] is not None]):.1f} travel {st.mean([d[k][s][2]['mean_travel_time'] for s in seeds if d[k][s][2]['mean_travel_time'] is not None]):.1f}")
    print("   seeds", seeds[0], seeds[-1])
print("---- blocked, crowding, travel contrasts cng-dem")
for arm in LONG:
    d={k:get(arm,k) for k in ("demand","congestion")}
    s=sorted(d["demand"])
    for f in ("mean_blocked_time","mean_crowding","mean_travel_time","mean_putaway_service_time"):
        x=[d["congestion"][k][2][f]-d["demand"][k][2][f] for k in s if d["congestion"][k][2][f] is not None and d["demand"][k][2][f] is not None]
        m=st.mean(x); h=T*st.stdev(x)/len(x)**.5
        print(arm,f,len(x),f"{st.mean([d['demand'][k][2][f] for k in s if d['demand'][k][2][f] is not None]):.3f} -> {st.mean([d['congestion'][k][2][f] for k in s if d['congestion'][k][2][f] is not None]):.3f} diff {m:+.3f} [{m-h:+.3f},{m+h:+.3f}]")
