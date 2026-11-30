#!/usr/bin/env python3
"""trends.py - Google Trends interest on YouTube search, free, via pytrends (pip install pytrends).

    python3 trends.py "animated history" "3d animation" --geo US --time "today 12-m" -o trends.json

Up to 5 terms per call; Trends scales them against each other (0-100 = relative, NOT search volume).
For each term it reports: the last-4-weeks mean vs the first-4-weeks mean of the window (direction),
the slope sign, and the rising related queries (new demand to explore).

Trends numbers are RELATIVE INDEXES. Never present them as counts of searches or views.
pytrends is unofficial: Google may answer 429. The script retries once, then says so and exits 2.
"""
import argparse, json, sys, time

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("terms", nargs="+")
    ap.add_argument("--geo", default="", help="'' = worldwide, or US, BR, GB...")
    ap.add_argument("--time", default="today 12-m")
    ap.add_argument("--web", action="store_true", help="web search instead of YouTube search")
    ap.add_argument("-o", "--out")
    a = ap.parse_args()
    if len(a.terms) > 5: ap.error("Trends compares at most 5 terms per call")
    try:
        from pytrends.request import TrendReq
    except ImportError:
        print("pytrends missing: pip install pytrends", file=sys.stderr); sys.exit(2)
    gprop = "" if a.web else "youtube"
    for attempt in (1, 2):
        try:
            p = TrendReq(hl="en-US", tz=0)
            p.build_payload(a.terms, timeframe=a.time, geo=a.geo, gprop=gprop)
            df = p.interest_over_time()
            rel = p.related_queries()
            break
        except Exception as e:
            if attempt == 2:
                print(f"Google Trends refused ({type(e).__name__}: {e}). Use trends.google.com by hand "
                      f"or web search; do NOT guess a direction.", file=sys.stderr); sys.exit(2)
            time.sleep(20)
    out = {"source": "Google Trends via pytrends", "gprop": gprop or "web", "geo": a.geo or "worldwide",
           "timeframe": a.time, "note": "relative index 0-100, not volume", "terms": {}}
    for t in a.terms:
        if df is None or df.empty or t not in df:
            out["terms"][t] = {"signal": "no data"}; continue
        s = [int(x) for x in df[t].tolist()]
        head, tail = s[:4], s[-5:-1] or s[-4:]   # drop the partial last week
        h, tl = sum(head) / len(head), sum(tail) / len(tail)
        n = len(s); xm = (n - 1) / 2; ym = sum(s) / n
        slope = sum((i - xm) * (y - ym) for i, y in enumerate(s)) / (sum((i - xm) ** 2 for i in range(n)) or 1)
        if max(s) == 0: sig = "no data"
        elif tl >= h * 1.3 and slope > 0: sig = "rising"
        elif tl <= h * 0.7 and slope < 0: sig = "declining"
        else: sig = "flat"
        r = (rel or {}).get(t) or {}
        rising = r.get("rising")
        out["terms"][t] = {"signal": sig, "first4_mean": round(h, 1), "last4_mean": round(tl, 1),
                           "peak": max(s), "mean": round(ym, 1), "slope_per_week": round(slope, 3),
                           "rising_queries": rising.head(10).to_dict("records") if rising is not None else []}
    for t, v in out["terms"].items():
        print(f"  {t:<30} {v['signal']:<9} first4 {v.get('first4_mean')}  last4 {v.get('last4_mean')}  "
              f"mean {v.get('mean')}")
        for q in v.get("rising_queries", [])[:5]:
            print(f"      rising: {q['query']} ({q['value']})")
    if a.out:
        json.dump(out, open(a.out, "w"), indent=1, ensure_ascii=False); print(f"  -> {a.out}")

if __name__ == "__main__":
    main()
