import json,statistics as st,collections
files={'dec':'decentralised.jsonl','comm':'decentralised_comm.jsonl','cen':'centralised.jsonl','sec':'section.jsonl'}
tp={}
rows={}
for k,f in files.items():
    for l in open(f):
        r=json.loads(l); key=(r['agents'],r['frequency'],r['seed'])
        rows[(k,)+key]=r
        t=r['tp']
        if key in tp and (tp[key]['service_time'],tp[key]['makespan'])!=(t['service_time'],t['makespan']): print('TP MISMATCH',k,key,tp[key]['service_time'],t['service_time'])
        tp.setdefault(key,t)
print('tp keys',len(tp))
def fmt(v): return '-' if v is None else (f'{v:.1f}' if isinstance(v,float) else str(v))
for k in list(files)+['tp']:
    print('==',k)
    for a in (10,30,50):
        for fr in (0.2,0.5):
            rs=[(tp if k=='tp' else {kk[1:]:v for kk,v in rows.items() if kk[0]==k}).get((a,fr,s)) for s in range(5)]
            rs=[r for r in rs if r]
            if not rs: print(a,fr,'MISSING');continue
            def m(f): 
                v=[r.get(f) for r in rs]
                return None if any(x is None for x in v) else st.mean(v)
            print(a,fr,'n',len(rs),'fin',[r['finished'] for r in rs],'svc',fmt(m('service_time')),[round(r['service_time']) for r in rs],'wait',fmt(m('mean_wait_for_agent')),'tr',fmt(m('mean_travel_time')),'bl',fmt(m('mean_blocked_time')),'ov',fmt(m('mean_blocked_overridden_time')),'ch',fmt(m('mean_blocked_chosen_time')),'mk',fmt(m('makespan')),[r['makespan'] for r in rs], 'hor',rs[0].get('horizon'))
