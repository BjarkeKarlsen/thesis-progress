import json, numpy as np, glob, os
D=os.path.dirname(os.path.abspath(__file__))
names=["fixed","demand","congestion"]
rows={n:[json.loads(l) for l in open(f"{D}/{n}_influence.jsonl")] for n in names}
def mean(n,f): return np.mean([f(r) for r in rows[n]],axis=0)
print("served (3000 steps)", {n:round(mean(n,lambda r:r['served_share']),2) for n in names})
print("\nINPUT TAKEN AWAY: share of choices whose likeliest move changes / mean shift of move probabilities (TV)")
modes=list(rows["fixed"][0]["inputs"])
for m in modes:
    print(f"{m:20s}", "  ".join(f"{n}: {mean(n,lambda r:r['inputs'][m]['top_move_changes']):.3f}/{mean(n,lambda r:r['inputs'][m]['probability_moved_tv']):.3f}" for n in names))
print("\nGRADIENT SHARE BY HOP (0..6)")
for n in names: print(n, np.round(mean(n,lambda r:r['gradient_share_by_hop']),3))
print("\nGRADIENT SHARE BY FEATURE")
for f in rows["fixed"][0]["gradient_share_by_feature"]:
    print(f"{f:15s}", "  ".join(f"{n}: {mean(n,lambda r:r['gradient_share_by_feature'][f]):.3f}" for n in names))
print("\nWAIT share, mean p(wait)")
for n in names: print(n, round(mean(n,lambda r:r['wait_share']),3), round(mean(n,lambda r:r['mean_p_wait']),3))
def pooled(n,key):
    out={}
    for b in rows[n][0][key]:
        tot=sum(r[key][b]['n'] for r in rows[n])
        w=sum((r[key][b]['waits'] or 0)*r[key][b]['n'] for r in rows[n])
        out[b]=(tot, round(w/tot,3) if tot else None)
    return out
for key in ["waits_by_others_within_1","waits_by_others_within_2","waits_by_goal_steps","waits_alone_and_free"]:
    print("\n",key)
    for n in names: print("  ",n,pooled(n,key))
