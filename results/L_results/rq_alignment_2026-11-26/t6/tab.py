import json,statistics as st
files=[('Token Passing',None),('decentralised','decentralised.jsonl'),('with messages','decentralised_comm.jsonl'),('centralised','centralised.jsonl'),('section-based','section.jsonl')]
rows={}
for name,f in files[1:]:
    for l in open(f):
        r=json.loads(l); rows[(name,r['agents'],r['frequency'],r['seed'])]=r
        rows[('Token Passing',r['agents'],r['frequency'],r['seed'])]=r['tp']
pub={(0.2,10):(2532,38.54),(0.2,30):(2546,38.71),(0.2,50):(2540,40.03),(0.5,10):(1309,132.79),(0.5,30):(1069,43.97),(0.5,50):(1083,43.66)}
out=[]
for a in (10,30,50):
  for fr in (0.2,0.5):
    every={0.2:5,0.5:2}[fr]
    out.append(r'\midrule'+'\n'+rf'\multicolumn{{9}}{{l}}{{\emph{{{a} agents, one task every {every} steps}}}}\\')
    for name,_ in files:
        rs=[rows[(name,a,fr,s)] for s in range(5)]
        fin=sum(r['finished']==500 for r in rs)
        svc=[r['service_time'] for r in rs]
        m=lambda k: st.mean(r[k] for r in rs) if all(r.get(k) is not None for r in rs) else None
        ov=m('mean_blocked_overridden_time')
        mk=[r['makespan'] for r in rs if r['makespan'] is not None]
        mks=f'{st.mean(mk):.0f}' if fin==5 else f'{min(mk)} to {max(mk)}\\textsuperscript{{b}}'
        sv=f'{st.mean(svc):.1f}'+('\\textsuperscript{a}' if fin<5 else '')
        out.append(f"{name} & {fin} & {sv} & {min(svc):.0f} to {max(svc):.0f} & {m('mean_wait_for_agent'):.1f} & {m('mean_travel_time'):.1f} & {m('mean_blocked_time'):.1f} & {'$\\cdot$' if ov is None else f'{ov:.1f}'} & {mks} \\\\")
print('\n'.join(out))
print('% pub')
for a in (10,30,50):
  print(a, [pub[(fr,a)] for fr in (0.2,0.5)])
