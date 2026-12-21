import json, os, collections, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
D=os.path.expanduser("~/thesis_runs/network_probe_2026-12-21")
names=["fixed","demand","congestion"]; label={"fixed":"fixed storage","demand":"demand storage","congestion":"congestion-aware storage"}
col={"fixed":"#8c8c8c","demand":"#d98c1f","congestion":"#2b6cb0"}
plt.rcParams.update({"font.size":9})
fig,axs=plt.subplots(2,2,figsize=(8.2,6.4))
ax=[axs[0,0],axs[0,1],axs[1,0]]
legax=axs[1,1]; legax.axis("off")
# A: served share when the view is cut
for n in names:
    rows=[json.loads(l) for l in open(f"{D}/{n}_ablate.jsonl")]
    by=collections.defaultdict(list)
    for r in rows: by[r["mode"]].append(r["served_share"])
    ys=[np.mean(by[f"radius_{k}"]) for k in (1,2,3)]
    ax[0].plot([1,2,3],ys,marker="o",color=col[n],label=label[n])
ax[0].set_xticks([1,2,3]); ax[0].set_xticklabels(["1","2","3 (full)"])
ax[0].set_xlabel("steps the agent may see"); ax[0].set_ylabel("served share, 4 test seeds"); ax[0].set_title("Cutting the view (higher is better)",fontsize=10)
handles,labels=ax[0].get_legend_handles_labels()
legax.legend(handles,labels,loc="center",frameon=False,fontsize=10,title="Storage rule (colour in every panel)",title_fontsize=10)
# B: gradient share by hop
w=0.26
for i,n in enumerate(names):
    rows=[json.loads(l) for l in open(f"{D}/{n}_influence.jsonl")]
    g=np.mean([r["gradient_share_by_hop"] for r in rows],axis=0)[:6]
    ax[1].bar(np.arange(6)+(i-1)*w,g,w,color=col[n])
ax[1].set_xticks(range(6)); ax[1].set_xlabel("steps from the agent"); ax[1].set_ylabel("share of what the choice reacts to"); ax[1].set_title("Which steps the choice reads",fontsize=10)
ax[1].text(4.5,0.02,"never read",ha="center",fontsize=9,color="#666666")
# C: waits by distance to goal
bins=["0 to 5","6 to 15","16 to 30","over 30"]
for n in names:
    rows=[json.loads(l) for l in open(f"{D}/{n}_influence.jsonl")]
    ys=[]
    for b in bins:
        tot=sum(r["waits_by_goal_steps"][b]["n"] for r in rows)
        wv=sum((r["waits_by_goal_steps"][b]["waits"] or 0)*r["waits_by_goal_steps"][b]["n"] for r in rows)
        ys.append(wv/tot if tot>50 else np.nan)
    ax[2].plot(range(4),ys,marker="o",color=col[n])
ax[2].set_xticks(range(4)); ax[2].set_xticklabels(bins); ax[2].set_xlabel("steps to the goal"); ax[2].set_ylabel("share of turns spent waiting"); ax[2].set_title("When it waits, by distance to the goal",fontsize=10)
for a in ax:
    a.spines[["top","right"]].set_visible(False)
plt.tight_layout()
for p in (f"{D}/network_probe.png","/home/bjarkek/Documents/thesis/thesis-progress/results/network_probe/network_probe.png"): plt.savefig(p,dpi=170,bbox_inches="tight")
