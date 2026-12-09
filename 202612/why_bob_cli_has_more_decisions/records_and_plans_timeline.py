import json, sys, datetime as dt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Patch
data=json.load(open(sys.argv[1])); out=sys.argv[2]
INK="#191919"; INK2="#666666"; GRID="#e6e6e6"
COL={"sase":"#257de0","bob-cli":"#f47230"}
LAUNCH={"sase":dt.date(2026,8,24),"bob-cli":dt.date(2026,9,30)}
# plans per month, counted by the plans sidecar's YYYYMM directory (robust to backfill commits)
PLANS={"sase":[953,807,431,209,31],"bob-cli":[109,112,668,733,158]}
MONTHS=[dt.date(2026,m,1) for m in (8,9,10,11,12)]
start=dt.date(2026,8,1); end=dt.date(2026,12,9)
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"text.color":INK,"axes.labelcolor":INK2,"xtick.color":INK2,"ytick.color":INK2})
fig,(a1,a2)=plt.subplots(2,1,figsize=(8.6,6.6),sharex=True,gridspec_kw={"height_ratios":[1.35,1],"hspace":0.3})
for name in ["sase","bob-cli"]:
    recs=sorted(dt.date.fromisoformat(s) for s in data[name]["records"])
    xs=[start]; ys=[0]; n=0
    for r in recs: n+=1; xs.append(r); ys.append(n)
    xs.append(end); ys.append(n)
    a1.step(xs,ys,where="post",color=COL[name],lw=2)
    a1.plot([end],[n],"o",ms=7,color=COL[name],mec="white",mew=2,zorder=5)
    a1.annotate(f"{name}  {n}",(end,n),xytext=(9,0),textcoords="offset points",va="center",fontsize=10.5,fontweight="bold",color=INK)
    a1.plot([LAUNCH[name]],[0],marker="^",ms=9,color=COL[name],mec="white",mew=1.5,clip_on=False,zorder=6)
a1.annotate("Oct 1 – Dec 9:  sase +8   ·   bob-cli +111",(dt.date(2026,9,3),100),fontsize=10,color=INK)
a1.set_title("Decision records in each web (cumulative)",loc="left",fontsize=11.5,fontweight="bold",color=INK,pad=8)
# monthly grouped bars, positioned inside each month on the shared date axis
w=dt.timedelta(days=11)
for i,m in enumerate(MONTHS):
    ww=dt.timedelta(days=4.4) if m.month==12 else w
    mid=m+(ww if m.month==12 else dt.timedelta(days=15))
    for j,name in enumerate(["sase","bob-cli"]):
        x=mid-ww if j==0 else mid
        a2.bar(x,PLANS[name][i],width=ww,align="edge",color=COL[name],edgecolor="white",linewidth=1.5)
a2.text(dt.date(2026,11,30),560,"Dec 1–9\n(partial)",fontsize=8.5,color=INK2,va="top")
a2.legend(handles=[Patch(color=COL["sase"],label="sase"),Patch(color=COL["bob-cli"],label="bob-cli")],loc="upper center",bbox_to_anchor=(0.55,1.0),frameon=False,ncol=2,fontsize=9.5,handlelength=1.2)
a2.set_title("Plans written per month",loc="left",fontsize=11.5,fontweight="bold",color=INK,pad=8)
for a in (a1,a2):
    a.grid(axis="y",color=GRID,lw=0.8); a.set_axisbelow(True)
    for s in ("top","right","left"): a.spines[s].set_visible(False)
    a.spines["bottom"].set_color("#bdbdbd"); a.tick_params(length=0)
a1.set_ylim(0,125); a2.set_ylim(0,1000); a1.set_xlim(start,end+dt.timedelta(days=1))
a2.xaxis.set_major_locator(mdates.MonthLocator()); a2.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
for lab in a2.get_xticklabels(): lab.set_horizontalalignment("left")
fig.suptitle("bob-cli kept minting decision records after sase's web went quiet",x=0.075,ha="left",fontsize=13,fontweight="bold",color=INK,y=0.985)
fig.text(0.075,0.935,"2026-08-01 to 2026-12-09  ·  ▲ = web launched (sase Aug 24, bob-cli Sep 30)  ·  plans counted by plans-sidecar month folder",fontsize=8,color=INK2)
fig.subplots_adjust(left=0.075,right=0.86,top=0.87,bottom=0.07)
fig.savefig(out+".png",dpi=150,facecolor="white"); fig.savefig(out+".svg",facecolor="white")
