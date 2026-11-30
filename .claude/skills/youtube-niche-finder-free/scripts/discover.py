#!/usr/bin/env python3
"""discover.py - free candidate discovery from public YouTube search, via yt-dlp.

    python3 discover.py queries.txt -o candidates.json
    python3 discover.py --q "animated history" --q "3d animated mystery" --date month --sort views --n 40

One query per line in the file (# comments allowed). For each query it runs a public YouTube search
with the filters you give (no login, no API key, no TubeLab credits) and records every video:
id, title, channel, channel_id, views, duration. Then it groups by channel.

What it CANNOT know from a search listing: upload date, subscriber count, the channel's own
baseline. A big view count here says nothing yet. Run channel_profile.py on the channels before
judging anything. This step only builds the candidate list.
"""
import argparse, time, urllib.parse
from common import search_sp, ytdlp_json, dump

def run(queries, n, sort, date, duration, pause):
    sp = search_sp(sort=sort, date=date, duration=duration)
    videos, seen = [], set()
    for q in queries:
        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(q)
        if sp: url += "&sp=" + urllib.parse.quote(sp)
        d = ytdlp_json(url, ["--flat-playlist", "-I", f"1:{n}"])
        got = 0
        for e in (d or {}).get("entries", []) or []:
            vid = e.get("id")
            if not vid or e.get("_type") not in (None, "url") or len(vid) != 11: continue
            if vid in seen: continue
            seen.add(vid); got += 1
            videos.append({"query": q, "id": vid, "title": e.get("title"),
                           "channel": e.get("channel"), "channel_id": e.get("channel_id"),
                           "views": e.get("view_count"), "duration": e.get("duration"),
                           "url": f"https://www.youtube.com/watch?v={vid}"})
        print(f"  {got:3d} new videos  <- {q}")
        time.sleep(pause)
    chans = {}
    for v in videos:
        c = chans.setdefault(v["channel_id"], {"channel_id": v["channel_id"], "channel": v["channel"],
                                               "hits": 0, "queries": set(), "max_views": 0, "durations": []})
        c["hits"] += 1; c["queries"].add(v["query"])
        c["max_views"] = max(c["max_views"], v["views"] or 0)
        if v["duration"]: c["durations"].append(v["duration"])
    channels = []
    for c in chans.values():
        d = c.pop("durations")
        c["queries"] = sorted(c["queries"])
        c["median_duration_s"] = sorted(d)[len(d)//2] if d else None
        channels.append(c)
    channels.sort(key=lambda c: (-c["hits"], -c["max_views"]))
    return {"filters": {"sort": sort, "date": date, "duration": duration, "per_query": n, "sp": sp},
            "queries": queries, "videos": videos, "channels": channels}

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?")
    ap.add_argument("--q", action="append", default=[])
    ap.add_argument("--n", type=int, default=30, help="results per query (default 30)")
    ap.add_argument("--sort", choices=["relevance", "date", "views"], default="views")
    ap.add_argument("--date", choices=["week", "month", "year"], default="month")
    ap.add_argument("--duration", choices=["short", "medium", "long"])
    ap.add_argument("--pause", type=float, default=1.5)
    ap.add_argument("-o", "--out", default="candidates.json")
    a = ap.parse_args()
    qs = list(a.q)
    if a.file:
        qs += [l.strip() for l in open(a.file) if l.strip() and not l.startswith("#")]
    if not qs: ap.error("give a queries file or --q")
    r = run(qs, a.n, a.sort, a.date, a.duration, a.pause)
    dump(r, a.out)
    print(f"\n  {len(r['videos'])} videos, {len(r['channels'])} channels -> {a.out}")
    for c in r["channels"][:15]:
        print(f"    {c['hits']:2d} hits  max {c['max_views']:>11,}  {str(c['channel'])[:40]}")

if __name__ == "__main__":
    main()
