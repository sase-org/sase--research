"""Build the replay trace: one row per real agent session on athena, 2026-12-19..26.

Reads ~/.sase/agent_artifact_index.sqlite read-only. Writes <argv1>.
Row: [day, launch hour, wait hours before the run started, alias or null, provider, tier, turns]
"""
import json,sqlite3,os,sys,datetime as dt,collections
c=sqlite3.connect(f"file:{os.path.expanduser('~')}/.sase/agent_artifact_index.sqlite?mode=ro",uri=True)
q="""select a.timestamp,a.llm_provider,a.model,a.agent_session,a.agent_name,
 (select alias from agent_artifact_model_aliases m where m.artifact_dir=a.artifact_dir order by position desc limit 1),
 a.artifact_dir,json_extract(record_json,'$.agent_meta.run_started_at')
 from agent_artifacts a where a.timestamp>='20261218' and a.llm_provider is not null order by a.timestamp"""
top=lambda m:m in('opus','gpt-6.3-astra','gpt-6-astra','grok-4.7','claude-fable-5') or 'neon' in (m or '') or 'carbon' in (m or '')
S=collections.OrderedDict()
for ts,p,m,s,n,al,d,rs in c.execute(q):
    k=s or n or d
    if k not in S:
        t0=dt.datetime.strptime(ts,'%Y%m%d%H%M%S').astimezone(); w=0.
        if rs:
            t1=dt.datetime.fromisoformat(rs); t1=t1 if t1.tzinfo else t1.astimezone()
            w=max(0,(t1-t0).total_seconds()/3600)
        S[k]=[ts[:8],int(ts[8:10])+int(ts[10:12])/60,round(w,3),al,p,'top' if top(m) else 'std',0]
    S[k][6]+=1
    if al and not S[k][3]: S[k][3]=al
L=[v for v in S.values() if v[0] not in('20261218','20261227')]
json.dump(L,open(sys.argv[1],'w')); print(len(L),'sessions',collections.Counter(v[3] for v in L))
