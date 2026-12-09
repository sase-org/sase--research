import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
out=sys.argv[1]
INK="#191919"; INK2="#666666"; GRID="#e6e6e6"
COL={"sase":"#257de0","bob-cli":"#f47230"}
N={"sase":671,"bob-cli":1559}
rows=[  # (label, sase count, bob-cli count)
 ("Put a design choice\nto Bryan (plans)",194,474),
 ("Memory edits offered",95,720),
 ("…aimed at the\ndecisions web",26,207),
 ("New decision records\nadded",8,111),
]
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"text.color":INK,"xtick.color":INK2,"ytick.color":INK})
fig,ax=plt.subplots(figsize=(8.6,4.6))
h=0.36
for i,(lab,s,b) in enumerate(rows):
    y=len(rows)-1-i
    vs=100*s/N["sase"]; vb=100*b/N["bob-cli"]
    ax.barh(y+h/2+0.01,vs,height=h,color=COL["sase"],edgecolor="white",linewidth=1.5)
    ax.barh(y-h/2-0.01,vb,height=h,color=COL["bob-cli"],edgecolor="white",linewidth=1.5)
    ax.text(vs+0.6,y+h/2+0.01,f"{vs:.1f}",va="center",fontsize=9.5,color=INK)
    ax.text(vb+0.6,y-h/2-0.01,f"{vb:.1f}",va="center",fontsize=9.5,color=INK)
    ax.text(53,y,f"{vb/vs:.1f}×",va="center",ha="right",fontsize=12,fontweight="bold",color=INK)
ax.set_yticks(range(len(rows)),[r[0] for r in reversed(rows)],fontsize=10)
ax.set_xlim(0,53); ax.set_xlabel("per 100 plans",color=INK2,fontsize=9)
ax.grid(axis="x",color=GRID,lw=0.8); ax.set_axisbelow(True)
for s in ("top","right","left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#bdbdbd"); ax.tick_params(length=0)
ax.text(53,len(rows)-0.45,"bob-cli ÷ sase",ha="right",fontsize=8.5,color=INK2)
ax.legend(handles=[Patch(color=COL["sase"],label=f"sase ({N['sase']} plans)"),Patch(color=COL["bob-cli"],label=f"bob-cli ({N['bob-cli']:,} plans)")],loc="lower right",bbox_to_anchor=(0.9,0.02),frameon=False,fontsize=9.5)
fig.suptitle("Equally design-heavy plans, but bob-cli plans write memory 3× as often",x=0.02,ha="left",fontsize=13,fontweight="bold",color=INK,y=0.97)
fig.text(0.02,0.885,"Plans in each plans sidecar's 202610–202612 folders (Oct 1 – Dec 9, 2026). Memory edits = selectors named by plan memory decisions.",fontsize=8,color=INK2)
fig.subplots_adjust(left=0.22,right=0.97,top=0.83,bottom=0.12)
fig.savefig(out+".png",dpi=150,facecolor="white"); fig.savefig(out+".svg",facecolor="white")
