#!/usr/bin/env python3
"""monetization_signals.py - what a channel visibly earns from, read from public video descriptions.

    python3 monetization_signals.py profiles.json --top 5 -o money.json
    python3 monetization_signals.py --videos ID1 ID2 ID3

Reads the descriptions of each channel's top videos (by views) and its newest ones, with yt-dlp in
metadata-only mode, and looks for: sponsor reads, affiliate links, Patreon / memberships,
merch / own products, courses, newsletters. It records the link or phrase that matched so a human
can check it.

What this does NOT give you: ad revenue, RPM or whether AdSense is on. Those are not public.
Do not write a dollar figure from this output. "No signal" means nothing was found in the
descriptions read, not that the channel earns nothing.
"""
import argparse, re, sys, time
from common import ytdlp_json, load, dump

PATTERNS = {
    "sponsor": r"(sponsor(ed)? by|thanks to .{1,40} for sponsoring|this video is sponsored|use (code|my code)|promo code|%off|% off)",
    "affiliate": r"(amzn\.to|amazon\.[a-z.]+/(dp|gp)|affiliate|commission|geni\.us|bit\.ly/[\w-]+.*(gear|kit))",
    "patreon_membership": r"(patreon\.com|ko-fi\.com|buymeacoffee|/join\b|channel member|youtube\.com/channel/[\w-]+/join)",
    "merch_product": r"(merch|shop\.|store\.|teespring|spreadshirt|fourthwall|our (book|poster|calendar|game|app))",
    "course": r"(course|masterclass|skillshare|udemy|teachable)",
    "newsletter": r"(newsletter|substack\.com|beehiiv|sign up for|mailing list)",
}

def scan(text):
    hits = {}
    for k, pat in PATTERNS.items():
        m = re.search(pat, text or "", re.I)
        if m:
            s = max(0, m.start() - 40)
            hits[k] = (text[s:m.end() + 60]).replace("\n", " ").strip()
    return hits

def read(vid):
    d = ytdlp_json(f"https://www.youtube.com/watch?v={vid}", timeout=90)
    if not d: return None
    return {"id": vid, "title": d.get("title"), "upload_date": d.get("upload_date"),
            "views": d.get("view_count"), "likes": d.get("like_count"),
            "comments": d.get("comment_count"), "duration": d.get("duration"),
            "language": d.get("language"), "categories": d.get("categories"),
            "signals": scan(d.get("description") or "")}

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("profiles", nargs="?")
    ap.add_argument("--videos", nargs="*", default=[])
    ap.add_argument("--top", type=int, default=3, help="top videos by views per channel (default 3)")
    ap.add_argument("--newest", type=int, default=2, help="newest videos per channel (default 2)")
    ap.add_argument("-o", "--out")
    a = ap.parse_args()
    report = []
    if a.videos:
        for v in a.videos:
            r = read(v); print(r); report.append(r)
    if a.profiles:
        for p in load(a.profiles):
            vids = p.get("videos", [])
            pick = sorted(vids, key=lambda v: -(v.get("views") or 0))[:a.top] + vids[:a.newest]
            ids = list(dict.fromkeys(v["id"] for v in pick))
            reads = [r for r in (read(i) for i in ids) if r]
            found = {}
            for r in reads:
                for k in r["signals"]: found[k] = found.get(k, 0) + 1
            like_rate = [r["likes"] / r["views"] for r in reads if r.get("likes") and r.get("views")]
            rec = {"channel": p.get("channel"), "channel_id": p.get("channel_id"),
                   "descriptions_read": len(reads), "methods_seen": found,
                   "like_per_view_median": round(sorted(like_rate)[len(like_rate)//2], 4) if like_rate else None,
                   "reads": reads}
            report.append(rec)
            print(f"  {str(p.get('channel'))[:35]:<35} read {len(reads)}  methods {found or 'none seen'}  "
                  f"likes/view {rec['like_per_view_median']}")
            time.sleep(1)
    if a.out: dump(report, a.out); print(f"  -> {a.out}")

if __name__ == "__main__":
    main()
