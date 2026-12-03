import json,sys,statistics as st
T=2.093024
def rule(r):
    return {"fixed":"fix","demand":"dem","congestion":"cng"}[r["storage_mode"]]
def ci(x):
    n=len(x); m=st.mean(x); s=st.stdev(x); h=T*s/n**0.5; return m,m-h,m+h
for m,path in [(8,"tp_testseeds8_2026-11-17/rows/load_sweep.jsonl"),(16,"tp_testseeds_2026-11-16/rows/load_sweep.jsonl"),(32,"tp_testseeds3264_2026-11-25/fleet_32/load_sweep.jsonl"),(64,"tp_testseeds3264_2026-11-25/fleet_64/load_sweep.jsonl")]:
    d={}
    for l in open("/home/bjarkek/thesis_runs/"+path):
        r=json.loads(l); d.setdefault(rule(r),{})[r["seed"]]=r
    seeds=sorted(d["fix"]); assert sorted(d["dem"])==seeds==sorted(d["cng"])
    keep={k:sum(d[k][s]["keeps_up"] for s in seeds) for k in d}
    z={k:[d[k][s]["mean_order_completion"] for s in seeds] for k in d}
    rate=d["fix"][seeds[0]]["arrival_rate"]
    print(f"== {m} agents, rate {rate}, n={len(seeds)}, keep-up {keep}, mean zeta fix {st.mean(z['fix']):.1f} dem {st.mean(z['dem']):.1f} cng {st.mean(z['cng']):.1f}")
    for k in ["dem","cng"]:
        g=[100*(f-x)/f for f,x in zip(z["fix"],z[k])]
        mm,lo,hi=ci(g); print(f"  gain {k} vs fix: {mm:.1f}% [{lo:.1f},{hi:.1f}] faster {sum(v>0 for v in g)}")
    # cng minus dem
    a=[100*(dd-c)/f for f,dd,c in zip(z["fix"],z["dem"],z["cng"])]
    b=[100*(dd-c)/dd for dd,c in zip(z["dem"],z["cng"])]
    ab=[dd-c for dd,c in zip(z["dem"],z["cng"])]
    for nm,v in [("rel fix",a),("rel dem",b)]:
        mm,lo,hi=ci(v); print(f"  cng faster than dem, {nm}: {mm:.2f}% [{lo:.2f},{hi:.2f}] seeds cng faster {sum(x>0 for x in v)}")
    mm,lo,hi=ci(ab); print(f"  steps: {mm:.1f} [{lo:.1f},{hi:.1f}]")
    for k in ["dem","cng"]:
        bl=st.mean(d[k][s]["mean_blocked_time"] for s in seeds); tr=st.mean(d[k][s]["mean_travel_time"] for s in seeds); w=st.mean(d[k][s]["mean_wait_for_agent"] for s in seeds); pa=st.mean(d[k][s]["mean_putaway_service_time"] for s in seeds)
        print(f"  {k}: pick blocked {bl:.2f} travel {tr:.1f} wait {w:.1f} putaway {pa:.1f}")
