import json, urllib.request, urllib.parse, datetime as dt, time, statistics as S
from zoneinfo import ZoneInfo
ET = ZoneInfo("America/New_York")
def q(ep, **p):
    for a in range(5):
        try:
            with urllib.request.urlopen("https://hn.algolia.com/api/v1/"+ep+"?"+urllib.parse.urlencode(p), timeout=30) as r: return json.load(r)
        except Exception: time.sleep(3+3*a)
    raise RuntimeError(p)
stories = []
d = dt.date(2026, 1, 12)
while d < dt.date(2026, 11, 22):
    t0 = int(dt.datetime(d.year, d.month, d.day, tzinfo=dt.timezone.utc).timestamp())
    for h0 in range(0, 24, 6):
        a, b = t0 + h0*3600, t0 + (h0+6)*3600
        r = q("search_by_date", tags="story", hitsPerPage=1000, numericFilters=f"created_at_i>={a},created_at_i<{b}", attributesToRetrieve="created_at_i,points", attributesToHighlight="")
        stories += [(x["created_at_i"], x.get("points") or 0) for x in r["hits"]]
        time.sleep(0.1)
    d += dt.timedelta(days=4)
# raw sample not kept (about 80k rows)
by = {}
for t, p in stories:
    e = dt.datetime.fromtimestamp(t, ET)
    by.setdefault(e.hour, []).append(p)
print("sample stories:", len(stories))
print("ET hour | subs share | P(>=100) | P(>=300) | n")
tot = len(stories)
for h in range(24):
    v = by[h]
    print(f"{h:02d} | {100*len(v)/tot:4.1f}% | {100*sum(p>=100 for p in v)/len(v):4.1f}% | {100*sum(p>=300 for p in v)/len(v):4.1f}% | {len(v)}")
