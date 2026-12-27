"""Exploratory replay of routing policies; run extract_demand.py first.

Usage: python3 pacing_sim.py {a|b|c|d|e}
a = observed demand, b = 2x demand, c = random early resets,
d = 2x cost per turn, e = half demand. COST holds the calibrated assumptions.
"""
# Policy replay: bootstraps real days of session launches, splits work into sessions with lagged burn.
import json,random,collections,datetime as D,sys,statistics as st
L=json.load(open('/tmp/demand.json'))
days=collections.defaultdict(list)
for ts,al,p,m,n in L:
    d=ts[:8]
    if d in('20261218','20261227'): continue
    al={'xxlarge':'xlarge','xxl':'xlarge',None:None}.get(al,al)
    if al is None: continue
    h=int(ts[8:10])+int(ts[10:12])/60
    days[d].append((h/24,al,min(n,12)))
D_=[sorted(v) for v in days.values()]
# pp of one weekly allowance per turn (calibrated: burn/turns 12-18..12-27); std = everyday model, top = frontier
COST={'claude':{'top':.11,'std':.045},'codex':{'top':.23,'std':.01},'agy':{'top':.45,'std':.75},'grok':{'std':.27},'muse':{'std':.20}}
PREF=['claude','codex','agy','grok','muse']; TIE={'grok','muse'}
STD={'xsmall':['claude','codex','agy','muse'],'small':PREF,'medium':PREF}
TOP=['claude','codex','agy']
RES=5.; W=7.
PHASE={'claude':0,'codex':.0,'agy':4.6,'grok':4.8,'muse':1.}
def run(policy,seed,mult=1.,weeks=5,early=False,ccost=1.):
    R=random.Random(seed); used={p:0. for p in PREF}; start={p:-R.random()*0-((W-PHASE[p])%W) for p in PREF}
    obs=dict(used); hist={p:collections.deque() for p in PREF}; q=[] # pending burn
    out=collections.Counter(); lock={p:0. for p in PREF}; fl=0; last={}; rr=collections.Counter(); left=[]
    n=int(weeks*7); step=1/288; ev=[]
    for d in range(n):
        for f,a,k in R.choice(D_):
            for r in range(max(1,round(mult)) if mult>=1 else 1):
                if mult<1 and R.random()>mult: continue
                ev.append((d+f+R.random()*.01,a,k))
    ev.sort(); i=0; t=0.; act=[]
    nxt_early={p:R.random()*14 if early else 1e9 for p in PREF}
    def slack(p):
        T=max(0,start[p]+W-t); return (100-obs[p])-(RES+(100-RES)*T/W)
    def out_(p): return obs[p]>=100-RES
    def lasts(p):
        T=start[p]+W-t; b=sum(x for u,x in hist[p]); return (100-obs[p])-b*T>0
    def pick(a):
        big=a in('large','xlarge')
        live=lambda p:used[p]<100
        if policy=='rotation':
            if a=='xlarge': c=[(p,'top') for p in TOP if live(p)]; return c[0] if c else None
            c=[(p,'top' if big else 'std') for p in (TOP if big else STD[a]) if live(p)]
            if not c: return None
            rr[a]+=1; return c[rr[a]%len(c)]
        if policy=='greedy':
            for p in TOP:
                if live(p): return (p,'top')
            for p in STD.get(a,[]):
                if live(p): return (p,'std')
            return None
        if policy=='forecast':
            if False: pass
            ok=lambda p:live(p) and not out_(p) and lasts(p)
            for p in TOP:
                if ok(p): return (p,'top')
            for p in STD.get(a,[]):
                if ok(p): return (p,'std')
        else:
            if policy=='fcst+gates':
                g_={'xlarge':-1e9,'large':-10,'medium':0,'small':10,'xsmall':20}[a]
                def proj(p):
                    T=start[p]+W-t; b=sum(x for u,x in hist[p]); return (100-obs[p])-b*T-RES
                for p in TOP:
                    if live(p) and not out_(p) and proj(p)>=g_: return (p,'top')
                c=[p for p in STD.get(a,[]) if live(p) and not out_(p)]
                g=[p for p in c if proj(p)>=-10]
                if g: return (g[0],'std')
                if c: return (max(c,key=slack),'std')
                c=[(p,'top') for p in TOP if live(p)] if big else [(p,'std') for p in STD[a] if live(p)]
                return max(c,key=lambda x:slack(x[0])) if c else None
            need={'xlarge':-1e9,'large':-10,'medium':0,'small':10,'xsmall':20}[a]
            if policy=='pace-nogates': need=0
            for p in TOP:
                if policy=='pace-noboost' and not big: break
                if live(p) and not out_(p) and slack(p)>=need-LEAD: return (p,'top')
            c=[p for p in STD.get(a,[]) if live(p) and not out_(p)]
            g=[p for p in c if slack(p)>=-10-LEAD]
            if g:
                p=g[0]
                if p in TIE: p=max((x for x in g if x in TIE),key=slack)
                return (p,'std')
            if c: return (max(c,key=slack),'std')
        c=[(p,'top') for p in TOP if live(p)] if big else [(p,'std') for p in STD[a] if live(p)]
        return max(c,key=lambda x:slack(x[0])) if c else None
    while t<n:
        t+=step
        for p in PREF:
            if t>=start[p]+W or t>nxt_early[p]:
                if t>14: left.append((p,100-min(100,used[p])))
                if t>nxt_early[p]: nxt_early[p]=t+10+R.random()*20
                start[p]=t; used[p]=0.
            if used[p]>=100 and t>7: lock[p]+=step
        na=[]
        for (p,rate,end) in act:
            used[p]=min(100.,used[p]+rate*step); 
            if t<end: na.append((p,rate,end))
        act=na
        for p in PREF:
            dlt=used[p]-obs[p]
            if dlt>0: hist[p].append((t,dlt))
            while hist[p] and hist[p][0][0]<t-1: hist[p].popleft()
            obs[p]=used[p]
        while i<len(ev) and ev[i][0]<=t:
            _,a,k=ev[i]; i+=1; r=pick(a)
            if t<7: 
                if r: act.append((r[0],COST[r[0]][r[1]]*ccost*k/(k*.04),t+k*.04))
                continue
            out['n']+=1
            if r is None: out['blocked']+=1; continue
            out[r[1]]+=1; out[('big' if a in('large','xlarge') else 'bulk',)+r]+=1
            if a in('large','xlarge'): out['bign']+=1; out['bigclaude']+=r[0]=='claude'
            if a in last and last[a]!=r: fl+=1
            last[a]=r
            act.append((r[0],COST[r[0]][r[1]]*ccost*k/(k*.04),t+k*.04))
    return out,lock,fl/(n-7),left
def report(tag,**kw):
    print('\n##',tag); global LEAD
    for pol,LEAD in (('rotation',0),('greedy',0),('forecast',0),('fcst+gates',0),('pace-nogates',0),('pace-noboost',0),('pace',0)):
        N=collections.Counter(); K=collections.Counter(); F=[]; U=collections.defaultdict(list); S=8
        for s in range(S):
            o,l,f,left=run(pol,s,**kw); N+=o; K.update(l); F.append(f)
            for p,x in left: U[p].append(x)
        n=N['n']; wk=(kw.get('weeks',5)*7-7)*S
        print(f"{pol:13s}lead{LEAD:2d} top-model {100*N['top']/n:4.0f}%  big->claude {100*N['bigclaude']/max(1,N['bign']):4.0f}%  hours locked/wk claude {K['claude']/wk*168:5.1f} codex {K['codex']/wk*168:5.1f} agy {K['agy']/wk*168:5.1f}  switches/day {st.mean(F):5.1f}  left@reset "+' '.join(f"{p}:{st.mean(U[p]):.0f}" for p in PREF if U[p]))
if __name__=='__main__':
    m=sys.argv[1]
    if m=='a': report('observed demand')
    if m=='b': report('2x demand',mult=2)
    if m=='c': report('observed demand, random early resets',early=True)
    if m=='d': report('observed demand, costs 2x',ccost=2.)
    if m=='e': report('half demand',mult=.5)
