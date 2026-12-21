import json, numpy as np, os, collections
D=os.path.dirname(os.path.abspath(__file__))
names=["fixed","demand","congestion"]
order=["baseline","no_other_agents","no_crowding_signal","no_goal","no_vertex_kind","radius_1","radius_2","radius_3","radius_4"]
print("served share at 4000 steps, mean of 4 test seeds (and number of seeds that keep up, f_up)")
for n in names:
    rows=[json.loads(l) for l in open(f"{D}/{n}_ablate.jsonl")]
    by=collections.defaultdict(list)
    for r in rows: by[r["mode"]].append(r)
    base=np.mean([r["served_share"] for r in by["baseline"]])
    print("\n",n,"baseline",round(base,3))
    for m in order:
        v=[r["served_share"] for r in sorted(by[m],key=lambda r:r["seed_index"])]
        b=[r["served_share"] for r in sorted(by["baseline"],key=lambda r:r["seed_index"])]
        print(f"  {m:20s} mean {np.mean(v):.3f}  change {np.mean(v)-base:+.3f}  per seed {np.round(v,3).tolist()}  longest stand still {np.mean([r['longest_stand_still'] for r in by[m]]):.0f}  identical to baseline: {v==b}")
