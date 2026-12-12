"""Draw the report's figures from footprint_data.json.

uv run --with matplotlib python figures.py
"""
import glob
import json
from datetime import date, timedelta
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, Patch

HERE = Path(__file__).parent
D = json.loads((HERE / "footprint_data.json").read_text())
for f in glob.glob("/usr/share/fonts/opentype/inter/Inter-*.otf"):
    font_manager.fontManager.addfont(f)
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
ATH, APO = "#257de0", "#f47230"  # machines
YOU, AGT, NONE = "#6a4ce2", "#00b894", "#dedede"  # who used it
plt.rcParams.update({
    "font.family": "Inter" if any(f.name == "Inter" for f in font_manager.fontManager.ttflist) else "DejaVu Sans", "font.size": 11, "text.color": INK,
    "xtick.color": INK2, "ytick.color": INK, "axes.edgecolor": AXIS,
    "xtick.major.size": 0, "ytick.major.size": 0, "svg.fonttype": "path",
})


def clean(ax, keep=("bottom",)):
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(s in keep)


def head(fig, title, sub, y=0.965, dy=0.06):
    fig.text(0.02, y, title, fontsize=15, fontweight="bold", va="top")
    fig.text(0.02, y - dy, sub, fontsize=10, color=INK2, va="top")


def save(fig, name):
    for ext in ("png", "svg"):
        fig.savefig(HERE / f"{name}.{ext}", dpi=170, facecolor="white")
    plt.close(fig)


def tiles():
    items = [
        ("Features you use", "239", "of 3,755 in the catalog (6%)"),
        ("Your TUI actions", "~500", "a day, both machines together"),
        ("Top 10 actions", "78%", "of everything you do in the TUI"),
        ("Plan reviews", "24", "a day, against 4 questions"),
        ("Agent commands", "283", "for every one under your name"),
    ]
    fig = plt.figure(figsize=(11.6, 2.05))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 11.6), ylim=(0, 2.05))
    ax.axis("off")
    w, gap = 2.16, 0.12
    for i, (lab, val, note) in enumerate(items):
        x = 0.16 + i * (w + gap)
        ax.add_patch(FancyBboxPatch((x, 0.14), w, 1.77, boxstyle="round,pad=0,rounding_size=0.1",
                                    fc="white", ec="#dcdcdc", lw=1))
        ax.text(x + 0.17, 1.62, lab, fontsize=10.5, color=INK2, va="center")
        ax.text(x + 0.17, 1.02, val, fontsize=32, fontweight="semibold", va="center")
        ax.text(x + 0.17, 0.42, note, fontsize=8.7, color=INK2, va="center")
    save(fig, "fig0_tiles")


def daily():
    fig, axes = plt.subplots(2, 1, figsize=(10, 5.6), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.07, right=0.98, top=0.80, bottom=0.08, hspace=0.30)
    start, end = date(2026, 10, 28), date(2026, 12, 11)
    days = [start + timedelta(i) for i in range((end - start).days + 1)]
    for ax, m, c in zip(axes, ("athena", "apollo"), (ATH, APO)):
        s = D["daily_tui_actions"][m]
        v = [s.get(d.isoformat(), 0) for d in days]
        ax.bar(days, v, width=0.74, color=c)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color=GRID, lw=0.8)
        clean(ax)
        ax.set_yticks([0, 400, 800, 1200], ["0", "400", "800", "1,200"], color=INK2, fontsize=9.5)
        ax.set_title(m, loc="left", fontsize=12, fontweight="semibold", pad=6)
        wk = lambda a, b: sum(x for d, x in zip(days, v) if a <= d <= b) / ((b - a).days + 1)
        for a, b in ((date(2026, 11, 7), date(2026, 11, 13)), (date(2026, 12, 5), date(2026, 12, 11))):
            top = max(x for d, x in zip(days, v) if a <= d <= b)
            y = top + 70
            ax.plot([a, b], [y, y], color=INK2, lw=1.2, solid_capstyle="butt")
            ax.text(a + (b - a) / 2, y + 40, f"{wk(a, b):,.0f} a day", ha="center", fontsize=10.5,
                    fontweight="semibold")
    axes[0].set_ylim(0, 1450)
    axes[0].set_xlim(mdates.date2num(start) - 0.7, mdates.date2num(end) + 0.7)
    axes[1].xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.SA))
    axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%b %-d"))
    axes[1].tick_params(axis="x", labelsize=9.5)
    head(fig, "athena's November burst has faded; last week apollo was busier",
         "Your named TUI actions per day, Oct 28 – Dec 11. Grey lines mark 7-day averages.")
    save(fig, "fig1_daily")


def top():
    names = {
        "tui:leader.jump_to_next_unread_done_agent": "Jump to the next finished agent   , j",
        "tui:app.expand_or_layout": "Expand an entry   l",
        "tui:leader.mark_all_unread_done_agents_read": "Mark all finished agents read   , u",
        "tui:app.collapse_all_panel_folds": "Fold or unfold every panel   _",
        "tui:app.start_agent_from_patch": "Start an agent   space",
        "tui:app.act_on_agent": "Act on an agent (gate, Patch)   enter",
        "tui:app.toggle_mark": "Mark an entry   m",
        "tui:app.hooks_or_collapse": "Collapse an entry   h",
        "tui:app.hooks_or_collapse_all": "Collapse groups   H",
        "tui:leader.update_everything": "Update everything   , E",
    }
    rows = sorted(((sum(D["actions"][k].values()), D["actions"][k], n) for k, n in names.items()),
                  key=lambda r: r[0])
    fig, ax = plt.subplots(figsize=(10, 5.2))
    fig.subplots_adjust(left=0.335, right=0.96, top=0.80, bottom=0.04)
    for y, (tot, v, n) in enumerate(rows):
        ax.barh(y, v["athena"], height=0.56, color=ATH)
        ax.barh(y, v["apollo"], left=v["athena"], height=0.56, color=APO, edgecolor="white", lw=0)
        ax.plot([v["athena"]] * 2, [y - 0.29, y + 0.29], color="white", lw=2)
        ax.text(tot + 30, y, f"{tot:,}", va="center", fontsize=10.5)
        label, key = n.rsplit("   ", 1)
        ax.text(-330, y, label, ha="right", va="center", fontsize=11)
        ax.text(-165, y, key, ha="center", va="center", fontsize=9, color=INK2,
                bbox=dict(boxstyle="round,pad=0.28", fc="#f4f4f4", ec="#d6d6d6", lw=0.8))
    ax.set_yticks([])
    ax.set_xticks([])
    ax.set_xlim(0, 2950)
    clean(ax, ())
    ax.axvline(0, color=AXIS, lw=1)
    ax.legend(handles=[Patch(color=ATH, label="athena"), Patch(color=APO, label="apollo")],
              loc="lower right", frameon=False, fontsize=10.5)
    head(fig, "Ten actions make up 78% of what you do in the TUI",
         "Your uses on both machines, Oct 27 – Dec 12, with the default key. Navigation keys are never counted.")
    save(fig, "fig2_top_actions")


def who():
    order = ["TUI views & dialogs", "TUI actions", "Macros", "CLI commands", "CLI options", "Skills"]
    fig, ax = plt.subplots(figsize=(10, 4.5))
    fig.subplots_adjust(left=0.235, right=0.97, top=0.71, bottom=0.04)
    for i, k in enumerate(order):
        y = len(order) - 1 - i
        s = D["surfaces"][k]
        left = 0
        for key, c, ink in (("you", YOU, "white"), ("agents_or_automation_only", AGT, "#0b0b0b"), ("nobody", NONE, INK2)):
            p = 100 * s[key] / s["total"]
            if not p:
                continue
            ax.barh(y, p, left=left, height=0.58, color=c, edgecolor="white", lw=2)
            if p >= 4:
                ax.text(left + p / 2, y, f"{s[key]:,}", ha="center", va="center", fontsize=10.5, color=ink)
            left += p
        ax.text(-1.5, y + 0.13, k, ha="right", va="center", fontsize=11)
        ax.text(-1.5, y - 0.22, f"{s['total']:,} in catalog", ha="right", va="center", fontsize=8.7, color=INK2)
    ax.set_yticks([])
    ax.set_xticks([])
    ax.set_xlim(0, 100.5)
    clean(ax, ())
    ax.legend(handles=[Patch(color=YOU, label="You (agents may too)"),
                       Patch(color=AGT, label="Only agents or automation"),
                       Patch(color=NONE, label="Nobody")],
              loc="lower left", bbox_to_anchor=(-0.01, 1.0), ncol=3, frameon=False, fontsize=10.5,
              handlelength=1.1, columnspacing=1.8, borderaxespad=0.2)
    head(fig, "You live in the TUI; your agents live in the CLI",
         "Share of each surface's features used at least once on either machine, with feature counts.", dy=0.075)
    save(fig, "fig3_who_uses_what")


def lean():
    names = {
        "tui:app.open_artifact_files": "Open an agent's artifact files",
        "view:modal.input_collection": "Fill in a prompt's inputs",
        "view:modal.prompts": "Browse saved prompts",
        "tui:app.start_agent_from_patch": "Start an agent",
        "tui:app.kill_agent": "Kill or dismiss an agent",
        "view:modal.user_question": "Answer an agent's question",
        "view:modal.plan_approval": "Review a plan",
        "tui:app.copy_tab_content": "Copy from a tab",
    }
    a = sum(D["daily_tui_actions"]["athena"].values())
    b = sum(D["daily_tui_actions"]["apollo"].values())
    base = 100 * b / (a + b)
    rows = []
    for k, n in names.items():
        v = D["actions"][k]
        rows.append((100 * v["apollo"] / sum(v.values()), n, sum(v.values())))
    rows.sort()
    fig, ax = plt.subplots(figsize=(10, 5.5))
    fig.subplots_adjust(left=0.30, right=0.94, top=0.79, bottom=0.07)
    for y, (p, n, tot) in enumerate(rows):
        c = APO if p > base + 3 else ATH if p < base - 3 else "#8a8a8a"
        ax.plot([base, p], [y, y], color=c, lw=2.4, solid_capstyle="round", zorder=2)
        ax.plot([p], [y], "o", ms=11, color=c, mec="white", mew=2, zorder=3)
        right = p >= base
        ax.text(p + (2.2 if right else -2.2), y, f"{p:.0f}%", va="center", ha="left" if right else "right",
                fontsize=10.5, fontweight="semibold")
        ax.text(-2, y + 0.17, n, ha="right", va="center", fontsize=11)
        ax.text(-2, y - 0.25, f"{tot:,} uses", ha="right", va="center", fontsize=8.7, color=INK2)
    ax.axvline(base, color=INK2, lw=1.5, dashes=(5, 3), zorder=1)
    ax.text(base, len(rows) - 0.35, f"apollo's share of all your actions: {base:.0f}%", ha="center",
            va="bottom", fontsize=9.5, color=INK2)
    ax.set_yticks([])
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.6, len(rows) - 0.3)
    ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"], fontsize=9.5)
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    clean(ax)
    fig.legend(handles=[Line2D([], [], marker="o", ls="", ms=9, color=ATH, label="Leans athena"),
                        Line2D([], [], marker="o", ls="", ms=9, color="#8a8a8a", label="Even"),
                        Line2D([], [], marker="o", ls="", ms=9, color=APO, label="Leans apollo")],
               loc="upper left", bbox_to_anchor=(0.012, 0.895), ncol=3, frameon=False, fontsize=10.5,
               handletextpad=0.2, columnspacing=1.6)
    head(fig, "You lean on athena to approve work and on apollo to read results",
         "Share of each action's uses that happened on apollo, Oct 27 – Dec 12.", dy=0.05)
    save(fig, "fig4_machine_lean")


for fn in (tiles, daily, top, who, lean):
    fn()
