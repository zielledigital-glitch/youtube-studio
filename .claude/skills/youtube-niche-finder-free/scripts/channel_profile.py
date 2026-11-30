#!/usr/bin/env python3
"""channel_profile.py - one channel's own baseline, outliers and momentum. Free sources only.

    python3 channel_profile.py @handle                 # yt-dlp, public channel page
    python3 channel_profile.py UCxxxx --n 60 --dates   # + exact first/last upload dates (2 extra reads)
    python3 channel_profile.py --tubelab saved.json    # a saved TubeLab get_channel response (free tool)
    python3 channel_profile.py @a @b @c -o profiles.json

Every number printed is computed from the listing it read. Nothing is estimated here.

- baseline = MEDIAN views of the sampled long-form videos (the mean is dragged up by hits)
- outlier  = a video at >= 2x (and >= 3x) the median of its NEIGHBOURS (up to 5 either side),
             so old videos are not favoured just for having had longer to collect views
- momentum = median of the newest 10 videos / median of the 10 before them (needs 20+ videos)
- reach    = average views / subscribers (above 1 means YouTube shows it beyond its subscribers)
Videos under 14 days old (or the 3 newest when dates are unknown) are left out of outlier detection,
as candidates and as neighbours: they have not had time to collect views.
fading = momentum under 0.5: the newest 10 get under half the views of the 10 before. Not growth.
single_hit = CV above 1.5 with at most one 3x outlier: one video carries the channel. It is reported
and it does not count as growth.
"""
import argparse, datetime as dt, statistics, sys
from common import ytdlp_json, median, load, dump

def neighbour_ratio(views, i, k=5):
    lo, hi = max(0, i - k), min(len(views), i + k + 1)
    ref = [views[j] for j in range(lo, hi) if j != i and views[j]]
    m = median(ref)
    return (views[i] / m) if (m and views[i] is not None) else None

def stats(views, subs, durations):
    vs = [v for v in views if v is not None]
    out = {"videos_sampled": len(vs)}
    if not vs: return out
    med, avg = statistics.median(vs), statistics.mean(vs)
    out.update(median_views=int(med), average_views=int(avg),
               cv=round(statistics.pstdev(vs) / avg, 2) if avg else None,
               max_views=max(vs), subscribers=subs,
               reach_avg_views_per_sub=round(avg / subs, 2) if subs else None,
               reach_median_views_per_sub=round(med / subs, 2) if subs else None,
               median_duration_s=int(statistics.median(durations)) if durations else None,
               share_over_8min=round(sum(d >= 480 for d in durations) / len(durations), 2) if durations else None)
    if len(vs) >= 20:
        new, old = statistics.median(vs[:10]), statistics.median(vs[10:20])
        out["momentum_new10_vs_prev10"] = round(new / old, 2) if old else None
    return out

def too_fresh(v, i, skip_newest, min_age_days):
    d = v.get("published_estimate")
    if d:
        try: return (dt.date.today() - dt.date.fromisoformat(d)).days < min_age_days
        except ValueError: pass
    return i < skip_newest

def outliers(videos, skip_newest=3, min_age_days=14):
    """Fresh videos are left out as candidates AND as neighbours: a 3-day-old video with 200 views
    would otherwise make every older video look like a huge outlier."""
    keep = [v for i, v in enumerate(videos) if not too_fresh(v, i, skip_newest, min_age_days)]
    views = [v["views"] for v in keep]
    res = []
    for i, v in enumerate(keep):
        if v["views"] is None: continue
        r = neighbour_ratio(views, i)
        if r and r >= 2:
            res.append({**v, "neighbour_ratio": round(r, 2)})
    res.sort(key=lambda x: -x["neighbour_ratio"])
    return res

def upload_date(video_id):
    d = ytdlp_json(f"https://www.youtube.com/watch?v={video_id}", timeout=90)
    return d.get("upload_date") if d else None

def from_ytdlp(chan, n, dates, tab="videos"):
    url = chan if chan.startswith("http") else (
        f"https://www.youtube.com/{chan}/{tab}" if chan.startswith("@")
        else f"https://www.youtube.com/channel/{chan}/{tab}")
    d = ytdlp_json(url, ["--flat-playlist", "-I", f"1:{n}"])
    if not d: return None
    vids = [{"id": e.get("id"), "title": e.get("title"), "views": e.get("view_count"),
             "duration": e.get("duration"), "url": f"https://www.youtube.com/watch?v={e.get('id')}"}
            for e in d.get("entries") or [] if e.get("id")]
    subs = d.get("channel_follower_count")
    p = {"source": f"yt-dlp public channel page ({tab} tab)", "tab": tab, "channel": d.get("channel"),
         "channel_id": d.get("channel_id"), "handle": d.get("uploader_id"),
         "url": f"https://www.youtube.com/channel/{d.get('channel_id')}",
         **stats([v["views"] for v in vids], subs, [v["duration"] for v in vids if v["duration"]])}
    if dates and vids:
        p["newest_upload"] = upload_date(vids[0]["id"])
        all_ids = ytdlp_json(url, ["--flat-playlist"], timeout=300)
        ents = [e for e in (all_ids or {}).get("entries") or [] if e.get("id")]
        p["total_long_videos"] = len(ents) if ents else None
        if ents: p["first_upload"] = upload_date(ents[-1]["id"])
    p["outliers"] = outliers(vids)
    p["videos"] = vids
    return p

def from_tubelab(path):
    raw = load(path)
    it = raw.get("item", raw)
    st, sn = it.get("statistics", {}), it.get("snippet", {})
    vids = [{"id": v["id"], "title": v.get("title"), "views": v.get("viewCount"),
             "duration": v.get("duration"), "published_estimate": (v.get("publishedAtEstimate") or "")[:10],
             "tubelab_ratio": round((v.get("statistics") or {}).get("averageViewsRatio") or 0, 2),
             "url": f"https://www.youtube.com/watch?v={v['id']}"} for v in it.get("videos", [])]
    p = {"source": "TubeLab get_channel (free read)", "channel": sn.get("title"),
         "channel_id": it.get("id"), "handle": sn.get("handle"),
         "url": f"https://www.youtube.com/channel/{it.get('id')}",
         **stats([v["views"] for v in vids], st.get("subscriberCount"),
                 [v["duration"] for v in vids if v["duration"]]),
         "total_long_videos": st.get("videosCount"),
         "newest_upload": (st.get("lastPublishedAtEstimate") or "")[:10] or None,
         "tubelab_positive_outliers": st.get("positiveOutliersCount"),
         "tubelab_views_monthly_estimate": st.get("viewCountMonthlyEstimate")}
    # first upload is only knowable when the sample covers the whole channel
    if st.get("videosCount") and st.get("videosSampleCount") and st["videosCount"] <= st["videosSampleCount"]:
        p["first_upload"] = (st.get("oldestParsedPublishedAtEstimate") or "")[:10] or None
    p["outliers"] = outliers(vids)
    p["videos"] = vids
    return p

def age_months(p):
    f = p.get("first_upload")
    if not f: return None
    f = f.replace("-", "")
    try: d = dt.date(int(f[:4]), int(f[4:6]), int(f[6:8]))
    except ValueError: return None
    return round((dt.date.today() - d).days / 30.4, 1)

def flag(p, small_subs):
    p["age_months"] = age_months(p)
    o3 = [o for o in p["outliers"] if o["neighbour_ratio"] >= 3]
    p["outliers_2x"], p["outliers_3x"] = len(p["outliers"]), len(o3)
    young = p["age_months"] is not None and p["age_months"] <= 18
    few = (p.get("total_long_videos") or p.get("videos_sampled") or 999) <= 40
    small = (p.get("subscribers") or 0) <= small_subs
    # one hit carrying the channel (CV > 1.5 and a single 3x outlier) does not count as growth
    p["single_hit"] = bool((p.get("cv") or 0) > 1.5 and len(o3) <= 1)
    mom = p.get("momentum_new10_vs_prev10")
    # fading: the newest 10 videos get under half of the 10 before - a spike that is wearing off
    p["fading"] = bool(mom is not None and mom < 0.5)
    growing = not p["fading"] and ((mom or 0) >= 1.5 or (
        (p.get("reach_avg_views_per_sub") or 0) >= 1 and not p["single_hit"]))
    demand = (p.get("median_views") or 0) >= 1000   # niche-validator: young channels above 1K median views
    p["small_growing"] = bool(small and (young or few) and growing and demand)
    p["small_growing_why"] = {"small": small, "young_or_few_videos": young or few,
                              "growing_or_reach": growing, "median_1k_plus": demand, "fading": p["fading"],
                              "single_hit": p["single_hit"]}
    return p

def show(p):
    print(f"\n  {p.get('channel')}  {p.get('handle') or ''}  ({p['source']})")
    print(f"    subs {p.get('subscribers') or '?':>10}  median {p.get('median_views','?'):>10}  "
          f"reach {p.get('reach_avg_views_per_sub')}  cv {p.get('cv')}  momentum {p.get('momentum_new10_vs_prev10')}")
    print(f"    age {p.get('age_months')} mo  first {p.get('first_upload')}  newest {p.get('newest_upload')}  "
          f"long videos {p.get('total_long_videos') or p.get('videos_sampled')}  >=8min share {p.get('share_over_8min')}")
    print(f"    outliers 2x: {p['outliers_2x']}  3x: {p['outliers_3x']}  small & growing: {p['small_growing']}"
          + ("  [ONE HIT CARRIES IT]" if p.get("single_hit") else "")
          + ("  [FADING]" if p.get("fading") else ""))
    for o in p["outliers"][:3]:
        print(f"      {o['neighbour_ratio']:5.2f}x  {o['views']:>10,}  {str(o['title'])[:60]}")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("channels", nargs="*")
    ap.add_argument("--tubelab", action="append", default=[], help="saved TubeLab get_channel JSON")
    ap.add_argument("--n", type=int, default=60, help="newest long videos to sample (default 60)")
    ap.add_argument("--dates", action="store_true", help="fetch exact first/newest upload dates")
    ap.add_argument("--small-subs", type=int, default=100_000)
    ap.add_argument("--reflag", help="recompute outliers and flags on a saved profiles.json (no network)")
    ap.add_argument("--tab", choices=["videos", "shorts"], default="videos",
                    help="channel tab to sample: long-form (videos, default) or shorts; same math on both")
    ap.add_argument("-o", "--out")
    a = ap.parse_args()
    if a.reflag:
        profiles = []
        for p in load(a.reflag):
            v = p["videos"]
            p.update(stats([x["views"] for x in v], p.get("subscribers"), [x["duration"] for x in v if x.get("duration")]))
            p["outliers"] = outliers(v); profiles.append(flag(p, a.small_subs)); show(p)
        dump(profiles, a.out or a.reflag); return
    if not a.channels and not a.tubelab: ap.error("give channels or --tubelab files")
    profiles = []
    for c in a.channels:
        p = from_ytdlp(c, a.n, a.dates, a.tab)
        if p: profiles.append(flag(p, a.small_subs)); show(profiles[-1])
        else: print(f"  could not read {c}", file=sys.stderr)
    for t in a.tubelab:
        profiles.append(flag(from_tubelab(t), a.small_subs)); show(profiles[-1])
    if a.out: dump(profiles, a.out); print(f"\n  {len(profiles)} profiles -> {a.out}")

if __name__ == "__main__":
    main()
