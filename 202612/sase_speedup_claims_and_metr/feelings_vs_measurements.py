import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

out = sys.argv[1]
plt.rcParams["font.family"] = "DejaVu Sans"

TEXT = "#191919"
TEXT2 = "#666666"
GRID = "#e6e6e6"
BLUE = "#257de0"    # slot 1: measured
ORANGE = "#f47230"  # slot 2: believed

# (label, point, lo, hi, kind)  values = % change in task time with AI allowed; negative = faster
rows = [
    ("Developers' forecast, before", -24, None, None, "belief"),
    ("Developers' estimate, after", -20, None, None, "belief"),
    ("Measured (16 devs, 246 tasks)", 19, 2, 39, "measured"),
    ("Measured, returning devs", -18, -38, 9, "measured"),
    ("Measured, new recruits", -4, -15, 9, "measured"),
]
ys = [5.6, 4.6, 3.6, 1.6, 0.6]

fig, ax = plt.subplots(figsize=(8.6, 4.9), dpi=200)
fig.patch.set_facecolor("white")

ax.axvline(0, color=TEXT2, lw=1.2, zorder=1)
for x in (-40, -20, 20, 40):
    ax.axvline(x, color=GRID, lw=0.8, zorder=0)

for (label, p, lo, hi, kind), y in zip(rows, ys):
    if kind == "measured":
        ax.plot([lo, hi], [y, y], color=BLUE, lw=2, solid_capstyle="round", zorder=2)
        ax.plot([lo, lo], [y - 0.13, y + 0.13], color=BLUE, lw=2, zorder=2)
        ax.plot([hi, hi], [y - 0.13, y + 0.13], color=BLUE, lw=2, zorder=2)
        ax.plot(p, y, "o", ms=10, color=BLUE, mec="white", mew=2, zorder=3)
        txt = f"{p:+d}%  (95% CI {lo:+d} to {hi:+d})".replace("-", "−")
        ax.text(hi + 1.5, y, txt, va="center", ha="left", fontsize=9, color=TEXT)
    else:
        ax.plot(p, y, "D", ms=9, mfc="white", mec=ORANGE, mew=2.2, zorder=3)
        ax.text(p - 2.6, y, f"{p:+d}%".replace("-", "−"), va="center", ha="right", fontsize=9, color=TEXT)

ax.set_yticks(ys)
ax.set_yticklabels([r[0] for r in rows], fontsize=9.5, color=TEXT)
ax.set_ylim(0, 6.9)
ax.set_xlim(-45, 70)
ax.set_xticks([-40, -20, 0, 20, 40])
ax.set_xticklabels(["−40%", "−20%", "0", "+20%", "+40%"], fontsize=9, color=TEXT2)
ax.tick_params(axis="y", length=0)
ax.tick_params(axis="x", length=0)
for s in ax.spines.values():
    s.set_visible(False)

# group headers
ax.text(-44, 6.45, "EARLY-2025 STUDY  ·  Cursor + Claude 3.5/3.7 Sonnet",
        fontsize=8.5, color=TEXT2, fontweight="bold", va="center", bbox=dict(fc="white", ec="none", pad=1.5), zorder=4)
ax.text(-44, 2.45, "FEB-2026 FOLLOW-UP  ·  57 devs, 800+ tasks  ·  METR: \"only very weak evidence\"",
        fontsize=8.5, color=TEXT2, fontweight="bold", va="center", bbox=dict(fc="white", ec="none", pad=1.5), zorder=4)
ax.axhline(2.95, color=GRID, lw=1, xmin=0, xmax=1)

ax.text(-22.5, -0.75, "◀ faster with AI", ha="center", fontsize=9, color=TEXT2, transform=ax.transData, clip_on=False)
ax.text(30, -0.75, "slower with AI ▶", ha="center", fontsize=9, color=TEXT2, transform=ax.transData, clip_on=False)
ax.set_xlabel("Change in time to finish a task when AI is allowed", fontsize=9.5, color=TEXT, labelpad=22)

legend = [
    Line2D([0], [0], marker="D", ls="", ms=8, mfc="white", mec=ORANGE, mew=2, label="What developers believed"),
    Line2D([0], [0], marker="o", ls="-", lw=2, ms=8, color=BLUE, mec="white", mew=1.5, label="What METR measured (95% CI)"),
]
fig.legend(handles=legend, loc="upper left", bbox_to_anchor=(0.012, 0.935), ncol=2, frameon=False, fontsize=9)

fig.suptitle("Developers' sense of AI speedup has not matched METR's measurements",
             x=0.02, ha="left", fontsize=12.5, fontweight="bold", color=TEXT, y=0.995)
fig.text(0.02, 0.012,
         "Sources: METR 2025-07-10 (early-2025 RCT; now marked out of date) and METR 2026-02-24 uplift update. "
         "Both 2026 intervals cross zero.",
         fontsize=7.8, color=TEXT2, ha="left")
fig.tight_layout(rect=(0, 0.03, 1, 0.88))
fig.savefig(out, facecolor="white")
print("wrote", out)
