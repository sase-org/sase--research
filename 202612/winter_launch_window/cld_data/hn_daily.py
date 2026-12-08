"""Collect per-day HN activity metrics from the public Algolia HN API.

Day boundaries are US Eastern Standard Time (UTC-5), i.e. 05:00 UTC.
Metrics per day:
  stories   - all story submissions
  s100      - stories that ended with >= 100 points
  s300      - stories that ended with >= 300 points
  comments  - all comments
  top30_med - median points among the day's 30 highest-scoring stories
  top30_sum - sum of points of the day's 30 highest-scoring stories
"""
import datetime as dt
import json
import statistics
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://hn.algolia.com/api/v1/"


def q(endpoint, **params):
    url = BASE + endpoint + "?" + urllib.parse.urlencode(params)
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            time.sleep(2 + attempt * 3)
    raise RuntimeError(url)


def day_metrics(day):
    start = int(dt.datetime(day.year, day.month, day.day, 5, tzinfo=dt.timezone.utc).timestamp())
    end = start + 86400
    rng = f"created_at_i>={start},created_at_i<{end}"
    out = {"date": day.isoformat(), "dow": day.strftime("%a")}
    out["stories"] = q("search_by_date", tags="story", hitsPerPage=0, numericFilters=rng)["nbHits"]
    out["s100"] = q("search_by_date", tags="story", hitsPerPage=0, numericFilters=rng + ",points>=100")["nbHits"]
    out["s300"] = q("search_by_date", tags="story", hitsPerPage=0, numericFilters=rng + ",points>=300")["nbHits"]
    out["comments"] = q("search_by_date", tags="comment", hitsPerPage=0, numericFilters=rng)["nbHits"]
    top = q("search", tags="story", hitsPerPage=30, numericFilters=rng + ",points>=1")["hits"]
    pts = sorted((h.get("points") or 0 for h in top), reverse=True)
    out["top30_med"] = statistics.median(pts) if pts else 0
    out["top30_sum"] = sum(pts)
    return out


def main():
    start = dt.date.fromisoformat(sys.argv[1])
    end = dt.date.fromisoformat(sys.argv[2])
    outpath = sys.argv[3]
    rows = []
    d = start
    while d <= end:
        rows.append(day_metrics(d))
        time.sleep(0.15)
        d += dt.timedelta(days=1)
    with open(outpath, "w") as f:
        json.dump(rows, f, indent=1)
    print(outpath, len(rows))


if __name__ == "__main__":
    main()
