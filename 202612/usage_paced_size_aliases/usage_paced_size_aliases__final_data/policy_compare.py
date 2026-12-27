"""Replay one real launch trace through every routing rule proposed for sase-262.

Usage: python3 trace.py trace.json; python3 policy_compare.py trace.json [seeds]
"Recommended" is the report's rule. results.txt holds the 48-seed output.
All rules see the same delayed, whole-percent readings and the same sampled days.
Explicit-model sessions and custom aliases are fixed background load.
"""
import json,random,collections,sys,math,statistics as st
from multiprocessing import Pool
PREF=['claude','codex','agy','grok','muse']; TOP=['claude','codex','agy']; W=7.
# pp of the weekly allowance per turn. Claude/Codex/Agy top and Muse/Grok std are measured
# (burn / turns, 12-18..12-27); Sonnet, grok-4.7 and Muse top are assumptions.
COST={'claude':{'top':.11,'std':.045},'codex':{'top':.24,'std':.01},'agy':{'top':.42,'std':.25},'grok':{'top':.4,'std':.29},'muse':{'top':.4,'std':.22}}
STD={'xsmall':['claude','codex','agy','muse'],'small':PREF,'medium':PREF}
PHASE={'claude':0.,'codex':0.,'agy':4.6,'grok':4.8,'muse':1.}
NEED={'xlarge':-1e9,'large':-10,'medium':0,'small':10,'xsmall':20}
SIZES=('xsmall','small','medium','large','xlarge'); BIG=('large','xlarge'); DUR=.03
o_fl=lambda s:s.o.get('flag5')
class Sim:
    def __init__(s,days,pol,seed,opt):
        s.R=random.Random(seed); s.days=days; s.pol=pol; s.o=opt; s.q=random.Random(seed+9999)
        s.used=dict.fromkeys(PREF,0.); s.obs=dict.fromkeys(PREF,0.); s.start={p:-((W-PHASE[p])%W) for p in PREF}
        s.hist={p:collections.deque() for p in PREF}; s.rr=collections.Counter(); s.t=0.
        s.sw={p:[False,False] for p in PREF}; s.band=dict.fromkeys(PREF,0); s.bandt=dict.fromkeys(PREF,-9.); s.head=None; s.headt=-9.
        s.held={}; s.act=[]; v=opt.get('unc',0); s.C={p:{k:x*math.exp(s.q.gauss(0,v)) for k,x in d.items()} for p,d in COST.items()}
    T=lambda s,p:max(1e-6,s.start[p]+W-s.t)
    left=lambda s,p:100-s.obs[p]
    live=lambda s,p:s.used[p]<100
    def burn(s,p,d): return sum(x for u,x in s.hist[p] if u>s.t-d)/d
    def spare(s,p):
        v=s.left(p)-(5+95*s.T(p)/W)
        if s.o.get('inflight'): v-=sum(rem for q,_,_,rem in s.act if q==p)
        return v
    # ---- the rules ----
    def rot(s,a):
        if a=='xlarge': c=[(p,'top') for p in TOP if s.live(p)]; return c[0] if c else None
        c=[(p,'top' if a=='large' else 'std') for p in (TOP if a=='large' else STD[a]) if s.live(p)]
        if not c: return None
        s.rr[a]+=1; return c[s.rr[a]%len(c)]
    def greedy(s,a): return next(((p,'top') for p in TOP if s.live(p)),None) or s.rot(a)
    def cld(s,a):
        big=a in BIG; ok=lambda p:s.live(p) and s.left(p)>5; h=s.o.get('hyst',0)
        for p in TOP:
            if (s.o.get('noboost') and not big) or (s.o.get('final') and a=='xsmall'): break
            need=NEED[a]+s.o.get('shift',0)
            if h and s.held.get((a,p)): need-=h
            g=ok(p) and s.spare(p)>=need; s.held[(a,p)]=g
            if g: return (p,'top')
        if not big:
            c=[p for p in STD[a] if ok(p)]; g=[p for p in c if s.spare(p)>=-10]
            if o_fl(s):
                f=[p for p in ('grok','muse') if ok(p) and s.spare(p)>=NEED[a]]
                if f: return (max(f,key=s.spare),'top')
            if s.o.get('idlefirst'): g=[p for p in c if s.spare(p)>=0] or ([] if s.o.get('final') else g)
            if g:
                p=g[0]
                if p in('grok','muse'): p=max((x for x in g if x in('grok','muse')),key=s.spare)
                return (p,'std')
            if c: return (max(c,key=s.spare),'std')
        c=[(p,'top') for p in TOP if s.live(p)] if big else [(p,'std') for p in STD[a] if s.live(p)]
        return max(c,key=lambda x:s.spare(x[0])) if c else None
    def cdx(s,a):
        cl={}
        for p in PREF:
            lead=s.obs[p]-95*(1-s.T(p)/W); w=s.sw[p]
            w[0]=lead>=2 or (w[0] and lead>-1); w[1]=lead>=5 or (w[1] and lead>2)
            cl[p]=5 if not s.live(p) else 4 if s.left(p)<=5 else 2 if w[1] else 1 if (w[0] and a not in BIG) else 0
        c=[p for p in (TOP if a in BIG else STD[a]) if s.live(p)]
        if not c: return None
        m=min(cl[p] for p in c); g=[p for p in c if cl[p]==m]; p=g[0]
        if p in('grok','muse') and len(g)>1: s.rr['tie']+=1; p=g[s.rr['tie']%2]
        return (p,'top' if a in BIG else 'std')
    def grk(s,a):
        if a=='xsmall': return s.rot(a)
        def mode(p):
            if not s.live(p) or s.left(p)<=8: return 'shed'
            r=s.burn(p,1.)/(s.left(p)/s.T(p))
            return 'shed' if r>1 else 'absorb' if r<.85 and s.T(p)>2/24 else 'cruise'
        md={p:mode(p) for p in PREF}; ab=[p for p in PREF if md[p]=='absorb']; new=ab[0] if ab else None
        urgent=s.head and (not s.live(s.head) or s.left(s.head)<=8)
        keep=s.head and md[s.head]=='cruise' and not (new and PREF.index(new)<PREF.index(s.head))
        if new!=s.head and not keep and (urgent or s.t-s.headt>=2/24): s.head=new; s.headt=s.t
        for p in [s.head]+ab:
            if p and s.live(p): return (p,'top')
        return s.rot(a)
    def gem(s,a):
        for p in PREF:
            R=s.left(p); T=s.T(p); S=max(.01,R-5)/max(T,.25); d=R-100*T/W; b6=s.burn(p,.25); b24=s.burn(p,1.)
            six=b6 if b6*.25>=2 else 0; dn=max(b24,six)/S; up=(b6 if b6*.25>=2 or b6==0 else b24)/S
            if not s.live(p): n=5
            elif R<=5 or (R<=10 and T>2): n=4
            elif dn>1.3 or d<-15 or (R<=20 and T>1): n=3
            elif dn>.95 or d<-5: n=2
            elif (d>=5 or (T<=1 and R-5>=15)) and up<=.65: n=0
            else: n=1
            if n>s.band[p] or s.t-s.bandt[p]>=30/1440 or n==5:
                if n!=s.band[p]: s.bandt[p]=s.t
                s.band[p]=n
        B=s.band; c=[p for p in PREF if s.live(p)]
        if not c: return None
        ok=lambda k:[p for p in c if B[p]<=k]
        if a=='xlarge': return ((ok(3) or c)[0],'top')
        if a=='large':
            g=ok(2)
            if g and B[g[0]]==2 and ok(1): s.rr['bl']+=1; return (g[0] if s.rr['bl']%3==0 else ok(1)[0],'top')
            if g: return (g[0],'top')
            g=ok(3) or c; s.rr['l']+=1; return (g[s.rr['l']%len(g)],'top')
        if a=='medium':
            if ok(1): return (ok(1)[0],'top')
            return (min(c,key=lambda p:B[p]),'std')
        if a=='small':
            if ok(0): return (ok(0)[0],'top')
            if ok(1): return (ok(1)[0],'std')
        elif ok(1): return (ok(1)[0],'std')
        g=ok(3) or c; s.rr[a]+=1; return (g[s.rr[a]%len(g)],'std')
    def pick(s,a): return getattr(s,s.pol)(a)
    def run(s,weeks=6):
        o=s.o; mult=o.get('mult',1.); ev=[]; n=weeks*7
        for d in range(n):
            for row in s.R.choice(s.days):
                reps=int(mult)+(s.R.random()<mult-int(mult))
                for r in range(reps):
                    _,h,w,al,p,tier,k=row; L=d+h/24+s.R.random()*.01
                    ev.append((L,L+w/24,al,p,tier,min(k,12),math.exp(s.R.gauss(-.32,.8))))
        q=[(L if o.get('atlaunch') else S,0 if o.get('atlaunch') else 1,L,S,al,p,t_,k,z) for L,S,al,p,t_,k,z in ev]
        q.sort(key=lambda x:x[0]); starts=[]; out=collections.Counter(); lock=collections.Counter(); hits=collections.Counter(); last={}; sw=0; leftr=[]; i=0; step=1/288; tick=0
        import heapq
        early={p:s.q.random()*14 if o.get('early') else 1e9 for p in PREF}
        while s.t<n:
            s.t+=step; t=s.t; tick+=1
            for p in PREF:
                if t>=s.start[p]+W or t>early[p]:
                    if t>14 and p=='claude': leftr.append(100-s.used[p])
                    if t>early[p]: early[p]=t+7+s.q.random()*21
                    s.start[p]=t; s.used[p]=0.; s.obs[p]=0.
                    s.sw[p]=[False,False]
                if s.used[p]>=100 and t>7: lock[p]+=step
            na=[]
            for p,rate,end,rem in s.act:
                b=s.used[p]; s.used[p]=min(100.,b+rate*step)
                if s.used[p]>=100 and b<100 and t>7: hits[p]+=1
                if t<end: na.append((p,rate,end,max(0,rem-rate*step)))
            s.act=na
            if tick%3==0: # a new whole-percent reading every 15 minutes
                for p in PREF:
                    x=float(math.floor(s.used[p])); dl=x-s.obs[p]
                    if dl>0: s.hist[p].append((t,dl))
                    while s.hist[p] and s.hist[p][0][0]<t-1: s.hist[p].popleft()
                    s.obs[p]=x
            while i<len(q) and q[i][0]<=t:
                _,_,L,S,al,p,tier,k,z=q[i]; i+=1
                if al in SIZES:
                    r=s.pick(al)
                    if t>7:
                        out['n']+=1; out['n_'+al]+=1
                        if r is None: out['blocked']+=1; continue
                        tc=('top' if r[0] in TOP else 'oth') if r[1]=='top' else 'std'; out[tc]+=1; out[tc+'_'+al]+=1; out['spill']+=(al not in BIG and r[0]=='claude')
                        if al in BIG: out['bign']+=1; out['bigclaude']+=r[0]=='claude'
                        if al in last and last[al]!=r: sw+=1
                        last[al]=r
                    if r is None: continue
                else: r=(p,tier)
                heapq.heappush(starts,(max(S,t),i,r,al,k,z))
            while starts and starts[0][0]<=t:
                _,_,r,al,k,z=heapq.heappop(starts)
                if al in SIZES and s.used[r[0]]>=100:
                    if t>7: out['stale']+=1
                    r=s.pick(al)
                    if r is None: continue
                c=s.C[r[0]][r[1]]*o.get('cost',1.)*k*z; s.act.append((r[0],c/(k*DUR),t+k*DUR,c))
        wk=weeks-1
        return dict(oth=100*out['oth']/out['n'],top=100*out['top']/out['n'],med=100*out['top_medium']/out['n_medium'],bigc=100*out['bigclaude']/out['bign'],lockc=lock['claude']*24/wk,locka=(lock['codex']+lock['agy'])*24/wk,hits=sum(hits[p]>0 and hits[p] for p in TOP)/wk,sw=sw/(wk*7),left=st.mean(leftr) if leftr else 0,stale=out['stale']/wk)
F={'idlefirst':1,'final':1}
VAR=[('Rotation, no overrides','rot',{}),('Preferred until empty','greedy',{}),('grk: burn ratio, 2h dwell','grk',{}),('gem: five bands','gem',{}),('cdx: pace, same-size models','cdx',{}),('cld: pace, size gates','cld',{}),
 ('Recommended','cld',F),('  + 3-point return gap','cld',{**F,'hyst':3}),('  + count running agents','cld',{**F,'inflight':1}),('  decided when queued','cld',{**F,'atlaunch':1}),('  never borrow','cld',{**F,'noboost':1})]
SC=[('observed demand',{}),('1.5x demand',{'mult':1.5}),('2x demand',{'mult':2.}),('random early resets',{'early':1}),('observed demand, every cost constant uncertain (sigma 0.4)',{'unc':.4})]
def job(a): days,pol,seed,opt=a; return Sim(days,pol,seed,opt).run()
if __name__=='__main__':
    L=json.load(open(sys.argv[1])); N=int(sys.argv[2]) if len(sys.argv)>2 else 24
    dd=collections.defaultdict(list)
    for r in L: dd[r[0]].append(r)
    days=list(dd.values()); J=[(days,p,s,{**o,**x}) for _,x in SC for _,p,o in VAR for s in range(N)]
    with Pool(48) as P: R=P.map(job,J,chunksize=2)
    i=0
    for sc,_ in SC:
        print(f'\n## {sc}\n{"":32s}  top  other med-top big@claude  lockC h/wk  lockCx+Ag  hits/wk  switch/d  claude left  requeued/wk')
        for name,_,_ in VAR:
            r=R[i:i+N]; i+=N; m=lambda k:st.mean(x[k] for x in r); e=lambda k:st.stdev(x[k] for x in r)/N**.5
            print(f"{name:32s} {m('top'):4.0f} {m('oth'):5.0f} {m('med'):6.0f} {m('bigc'):8.0f}±{e('bigc'):.0f} {m('lockc'):8.1f}±{e('lockc'):.1f} {m('locka'):9.1f} {m('hits'):9.2f} {m('sw'):8.1f} {m('left'):9.0f} {m('stale'):9.1f}")
