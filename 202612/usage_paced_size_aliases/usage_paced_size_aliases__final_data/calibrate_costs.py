"""Estimate weekly-allowance points per turn, per provider.

First run: sase stats usage -j -r 30d > stats30.json (in the current directory).
"""
import json,sqlite3,os,collections,datetime as dt
d=json.load(open('stats30.json'))
key={'agy':'gemini-weekly','claude':'weekly','codex':'codex:primary','grok':'included_weekly','muse':'weekly'}
P={p['provider']:{w['key']:w for w in p['windows']} for p in d['data']['providers']}
c=sqlite3.connect(f"file:{os.path.expanduser('~')}/.sase/agent_artifact_index.sqlite?mode=ro",uri=True)
turns=[(r[0],r[1],r[2]) for r in c.execute("select timestamp,llm_provider,model from agent_artifacts where timestamp>='20261218' and llm_provider is not null")]
top=lambda m:m in('opus','gpt-6.3-astra','gpt-6-astra','grok-4.7','claude-fable-5') or 'neon' in (m or '') or 'carbon' in (m or '')
for p,k in key.items():
    w=P[p][k]; first=w['range_stats']
    bins=[b for b in w['bins'] if b['sample_count']]
    X=[];Y=[]
    for b in bins:
        a=dt.datetime.fromtimestamp(b['start_ts']).strftime('%Y%m%d%H%M%S'); z=dt.datetime.fromtimestamp(b['end_ts']).strftime('%Y%m%d%H%M%S')
        t=[top(m) for ts,pp,m in turns if pp==p and a<=ts<z]
        X.append((sum(t),len(t)-sum(t))); Y.append(b['burned_percent'])
    A=sum(x*x for x,_ in X);B=sum(x*y for x,y in X);C=sum(y*y for _,y in X);U=sum(x*v for (x,_),v in zip(X,Y));V=sum(y*v for (_,y),v in zip(X,Y)); D=A*C-B*B
    sol=((C*U-B*V)/D,(A*V-B*U)/D) if D>1e-9 else (U/max(A,1),None)
    print(p,'burned %.0fpp'%sum(Y),'turns top/std',sum(x for x,_ in X),sum(y for _,y in X),'pooled pp/turn %.3f'%(sum(Y)/max(1,sum(x+y for x,y in X))),'regression top/std',[None if s is None else round(s,3) for s in sol],'cycles',[(c_['reset_kind'],round(c_['peak_used_percent']),round((c_['actual_reset_ts'] or 0)-(c_['expected_reset_ts'] or 0))/3600//1) for c_ in w['cycles']])
