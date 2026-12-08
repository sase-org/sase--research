import json, urllib.request, statistics as S, datetime as dt
UA = {"User-Agent": "holiday-seasonality-research/0.1 (generic research script)"}
arts = ["Python_(programming_language)", "Git", "Rust_(programming_language)", "JavaScript", "Kubernetes", "Docker_(software)", "Large_language_model", "SQL"]
def get(a, s, e):
    from urllib.parse import quote; a = quote(a, safe="_"); u = f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia.org/all-access/user/{a}/daily/{s}/{e}"
    import time; time.sleep(1.5)
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
        return {i["timestamp"][:8]: i["views"] for i in json.load(r)["items"]}
def period(d):
    if d.month == 12 and 6 <= d.day <= 12: return "A Dec 6-12"
    if d.month == 12 and 13 <= d.day <= 19: return "B Dec 13-19"
    if d.month == 12 and 20 <= d.day <= 23: return "C Dec 20-23"
    if d.month == 12 and 24 <= d.day <= 26: return "D Dec 24-26"
    if d.month == 12 and 27 <= d.day <= 30: return "E Dec 27-30"
    if (d.month, d.day) in ((12, 31), (1, 1)): return "F Dec 31-Jan 1"
    if d.month == 1 and 2 <= d.day <= 10: return "G Jan 2-10"
    if d.month == 1 and 11 <= d.day <= 31: return "H Jan 11-31"
agg = {}
for y in (2022, 2023, 2024, 2025):
    for a in arts:
        try:
            v = get(a, f"{y}1110", f"{y+1}0131")
        except Exception as e:
            print("skip", a, y, e); continue
        days = {dt.date(int(k[:4]), int(k[4:6]), int(k[6:])): n for k, n in v.items()}
        base = {}
        for d, n in days.items():
            early = (d.month == 11 and not 22 <= d.day <= 29) or (d.month == 12 and d.day <= 5)
            late = d.month == 1 and d.day >= 12
            if early or late: base.setdefault(d.weekday(), []).append(n)
        bm = {w: S.mean(x) for w, x in base.items()}
        for d, n in days.items():
            p = period(d)
            if p:
                wk = "wkday" if d.weekday() < 5 else "wkend"
                agg.setdefault(p + " all", []).append(n / bm[d.weekday()])
                agg.setdefault(p + " " + wk, []).append(n / bm[d.weekday()])
for k in sorted(agg):
    print(f"{k:22s} {S.mean(agg[k]):.2f}  (n={len(agg[k])})")
