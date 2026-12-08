import json, statistics as S, datetime as dt
import os
D = os.path.dirname(os.path.abspath(__file__)) + "/"
load = lambda n: json.load(open(D + n + ".json"))
seasons = {y: load(f"s{y}") for y in (2022, 2023, 2024, 2025)}
base26 = load("b2026a") + load("b2026b") + load("b2026c")
M = ("stories", "s100", "comments", "top30_sum", "top30_med")

def dow_baseline(rows):
    # weekday-matched baseline from Nov10-Dec5 and Jan12-31 excluding Thanksgiving week (Nov22-29)
    def ok(d):
        early = (d.month == 11 and d.day >= 10 and not 22 <= d.day <= 29) or (d.month == 12 and d.day <= 5)
        late = d.month == 1 and d.day >= 12
        return early or late
    b = {}
    for r in rows:
        d = dt.date.fromisoformat(r["date"])
        if ok(d):
            b.setdefault(d.weekday(), []).append(r)
    return {w: {k: S.mean(r[k] for r in v) for k in M} for w, v in b.items()}

def period(d):
    md = (d.month, d.day)
    if d.month == 12 and 6 <= d.day <= 12: return "A Dec 6-12"
    if d.month == 12 and 13 <= d.day <= 19: return "B Dec 13-19"
    if d.month == 12 and 20 <= d.day <= 23: return "C Dec 20-23"
    if d.month == 12 and 24 <= d.day <= 26: return "D Dec 24-26"
    if d.month == 12 and 27 <= d.day <= 30: return "E Dec 27-30"
    if md in ((12, 31), (1, 1)): return "F Dec 31-Jan 1"
    if d.month == 1 and 2 <= d.day <= 10: return "G Jan 2-10"
    if d.month == 1 and 11 <= d.day <= 31: return "H Jan 11-31"
    return None

agg = {}
for y, rows in seasons.items():
    bl = dow_baseline(rows)
    for r in rows:
        d = dt.date.fromisoformat(r["date"])
        p = period(d)
        if not p: continue
        b = bl[d.weekday()]
        wk = "wkday" if d.weekday() < 5 else "wkend"
        for key in (p + " all", p + " " + wk):
            a = agg.setdefault(key, {k: [] for k in ("stories", "comments", "top30_sum", "top30_med", "hit", "hitb")})
            a["stories"].append(r["stories"] / b["stories"])
            a["comments"].append(r["comments"] / b["comments"])
            a["top30_sum"].append(r["top30_sum"] / b["top30_sum"])
            a["top30_med"].append(r["top30_med"] / b["top30_med"])
            a["hit"].append(r["s100"] / r["stories"])
            a["hitb"].append(b["s100"] / b["stories"])
print("period (weekday-matched ratios, 4 seasons) | n | submissions | comments | top30 pts | top30 median | P(>=100pts) vs matched baseline")
for k in sorted(agg):
    a = agg[k]
    hit = S.mean(a["hit"]); hitb = S.mean(a["hitb"])
    print(f"{k:22s} | {len(a['stories']):2d} | {S.mean(a['stories']):.2f} | {S.mean(a['comments']):.2f} | {S.mean(a['top30_sum']):.2f} | {S.mean(a['top30_med']):.2f} | {100*hit:.1f}% vs {100*hitb:.1f}% (x{hit/hitb:.2f})")

print("\n== 2026 day-of-week (Feb 1 - Dec 7, excl. Nov 23-29)")
by = {}
for r in base26:
    d = dt.date.fromisoformat(r["date"])
    if d.month == 11 and 23 <= d.day <= 29: continue
    by.setdefault(d.weekday(), []).append(r)
allm = {k: S.mean(r[k] for v in by.values() for r in v) for k in M}
for w in range(7):
    v = by[w]
    m = {k: S.mean(r[k] for r in v) for k in M}
    hit = S.mean(r["s100"] / r["stories"] for r in v)
    print(f"{dt.date(2026,11,2+w).strftime('%a')} n={len(v)} subs={m['stories']:.0f} ({m['stories']/allm['stories']:.2f}) comments={m['comments']:.0f} ({m['comments']/allm['comments']:.2f}) top30sum={m['top30_sum']:.0f} ({m['top30_sum']/allm['top30_sum']:.2f}) top30med={m['top30_med']:.0f} P100={100*hit:.1f}%")

print("\n== 2026 monthly means")
mm = {}
for r in base26:
    mm.setdefault(r["date"][:7], []).append(r)
for k in sorted(mm):
    v = mm[k]
    print(k, {x: round(S.mean(r[x] for r in v)) for x in ("stories", "s100", "comments", "top30_sum")})

print("\n== Thanksgiving 2026 week")
for r in base26:
    if "2026-11-19" <= r["date"] <= "2026-12-07":
        print(r)
