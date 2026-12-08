import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = sys.argv[1]
periods = ["Dec 6–12", "Dec 13–19", "Dec 20–23", "Dec 24–26", "Dec 27–30", "Dec 31–\nJan 1", "Jan 2–10", "Jan 11–31"]
odds = [0.97, 1.01, 1.05, 1.22, 1.16, 1.15, 1.02, 0.99]
pts = [0.99, 0.99, 0.95, 0.87, 0.95, 0.93, 1.02, 1.00]
wiki = [0.94, 0.89, 0.81, 0.70, 0.77, 0.63, 0.90, 1.03]
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
TXT, TXT2, GRID = "#191919", "#666666", "#e6e6e6"

fig, ax = plt.subplots(figsize=(10, 5.6), dpi=150)
fig.patch.set_facecolor("white")
x = list(range(len(periods)))
ax.axvspan(2.5, 5.5, color="#f3f3f3", zorder=0, lw=0)
ax.text(4, 1.265, "Holiday trough", ha="center", va="top", color=TXT2, fontsize=10)
ax.axhline(1.0, color="#9c9c9c", lw=1, zorder=1)
series = [
    (odds, BLUE, "o", "HN: chance a story reaches 100 points"),
    (pts, ORANGE, "s", "HN: points on a typical top-30 story"),
    (wiki, AQUA, "D", "Developer reference reading (Wikipedia)"),
]
for ys, c, m, lab in series:
    ax.plot(x, ys, color=c, lw=2, marker=m, ms=8, markeredgecolor="white", markeredgewidth=2, label=lab, zorder=3)
# selective direct labels at the trough and the endpoint
ax.annotate("+22%", (3, 1.22), xytext=(0, 9), textcoords="offset points", ha="center", color=TXT, fontsize=10)
ax.annotate("−13%", (3, 0.87), xytext=(0, -17), textcoords="offset points", ha="center", color=TXT, fontsize=10)
ax.annotate("−37%", (5, 0.63), xytext=(0, -17), textcoords="offset points", ha="center", color=TXT, fontsize=10)
ax.set_xticks(x, periods, color=TXT, fontsize=9.5)
ax.set_ylim(0.55, 1.28)
ax.set_ylabel("Ratio to the same weekday in a normal week", color=TXT2, fontsize=10)
ax.set_yticks([0.6,0.7,0.8,0.9,1.0,1.1,1.2], ["0.6","0.7","0.8","0.9","1.0 normal","1.1","1.2"])
ax.tick_params(axis="y", colors=TXT2, labelsize=9)
ax.tick_params(axis="x", length=0)
ax.grid(axis="y", color=GRID, lw=0.8, zorder=0)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#bbbbbb")
leg = ax.legend(loc="lower left", frameon=False, fontsize=9.5, labelcolor=TXT)
fig.suptitle("Over the holidays, HN gets easier to reach while every audience shrinks", x=0.06, ha="left", fontsize=13, color=TXT, fontweight="bold")
ax.set_title("Weekday-matched averages over four holiday seasons (2022–23 through 2025–26); HN Algolia API and Wikimedia pageviews",
             loc="left", fontsize=9, color=TXT2, pad=10)
fig.tight_layout(rect=(0, 0, 1, 0.97))
fig.savefig(out, facecolor="white")
print(out)
