"""Extract the session-launch trace that pacing_sim.py replays.

Reads ~/.sase/agent_artifact_index.sqlite read-only and writes /tmp/demand.json.
"""
import json,collections,sqlite3,os
c=sqlite3.connect(f"file:{os.path.expanduser('~')}/.sase/agent_artifact_index.sqlite?mode=ro",uri=True)
rows=c.execute("""select a.timestamp,a.llm_provider,a.model,a.agent_session,a.agent_name,
 (select alias from agent_artifact_model_aliases m where m.artifact_dir=a.artifact_dir order by position desc limit 1),a.artifact_dir
 from agent_artifacts a where a.timestamp>='20261218' and a.llm_provider is not null and imported_owner_machine is null order by a.timestamp""").fetchall()
S={};order=[]
for ts,p,m,s,n,al,d in rows:
    k=s or n or d
    if k not in S: S[k]=[ts,al,p,m,0]; order.append(k)
    S[k][4]+=1
    if al and not S[k][1]: S[k][1]=al
L=[S[k] for k in order]
print(len(L),'sessions'); print(collections.Counter((x[1]) for x in L))
import statistics as st
for a in ('xsmall','small','medium','large','xlarge',None): 
    v=[x[4] for x in L if x[1]==a]
    if v: print(a,'turns/session mean',round(st.mean(v),2),'max',max(v))
print(collections.Counter(x[0][:8] for x in L)); print(collections.Counter(int(x[0][8:10]) for x in L))
json.dump(L,open('/tmp/demand.json','w'))
