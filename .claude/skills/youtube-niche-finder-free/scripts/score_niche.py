#!/usr/bin/env python3
"""score_niche.py - score one niche from free data, with the gates that stop a false "validated".

    python3 score_niche.py niche.json            # one niche
    python3 score_niche.py a.json b.json c.json  # a ranked shortlist
    python3 score_niche.py niche.json --json

niche.json (paths are relative to the file):
{
  "niche": "animated ancient-engineering explainers",
  "format": "3D reconstruction + narration, 10-20 min",
  "language": "en",
  "profiles": "profiles.json",          # ON-TOPIC channels only, from channel_profile.py
  "money": "money.json",                # optional, from monetization_signals.py
  "trends": "trends.json",              # optional, from trends.py
  "trend_term": "ancient engineering",  # which term in trends.json speaks for this niche
  "channels_from_relevance_search": 4,  # how many profiled channels ALSO appear in a sort=relevance
                                        # search (discover.py --sort relevance); guards survivor bias
  "judgment": {                         # the agent's calls, each needs a reason in "notes"
    "advertiser_tier": "medium",        # high | medium | low  (see references/monetization.md)
    "production_difficulty": 4,         # 1-5 (see references/production-difficulty.md)
    "policy_risk": "low",               # low | medium | high (reused / inauthentic / kids)
    "notes": "why each call"
  }
}

Every score is shown with the formula behind it. The judgment inputs are labelled as judgment.
Nothing here is revenue: the money score is a SIGNAL score built from what is visible.
"""
import json, math, os, statistics, sys

def band(x):
    return "n/a" if x is None else ("🟢" if x >= 71 else "🟡" if x >= 50 else "🔴")

def clamp(x): return None if x is None else max(0, min(100, round(x)))

def rel(base, p): return p if os.path.isabs(p) else os.path.join(os.path.dirname(os.path.abspath(base)), p)

def score(path):
    cfg = json.load(open(path))
    profiles = json.load(open(rel(path, cfg["profiles"])))
    def opt(key, default):
        f = cfg.get(key) and rel(path, cfg[key])
        if f and os.path.exists(f): return json.load(open(f))
        if f: notes.append(f"{key} file missing: {cfg[key]} - scored without it")
        return default
    notes = []
    money = opt("money", [])
    trends = opt("trends", None)
    j = cfg.get("judgment", {})
    excluded = []

    like = {m.get("channel_id"): m.get("like_per_view_median") for m in money if isinstance(m, dict)}
    usable = []
    for p in profiles:
        lr = like.get(p.get("channel_id"))
        if lr is not None and lr < 0.002 and (p.get("median_views") or 0) > 50_000:
            excluded.append(f"{p.get('channel')}: {lr} likes/view, views look paid"); continue
        usable.append(p)
    n = len(usable)

    # Demand: median of channel medians on a log scale, 1K -> 0, 1M -> 100
    meds = [p["median_views"] for p in usable if p.get("median_views")]
    mm = statistics.median(meds) if meds else None
    demand = clamp((math.log10(mm) - 3) / 3 * 100) if mm else None
    # TubeLab's public Market Size formula, for comparison
    maxes = [p["max_views"] for p in usable if p.get("max_views")]
    market_size_tl = clamp(statistics.mean(maxes) / 1e6 * 100) if maxes else None

    # Breakout evidence: DISTINCT channels with a 3x outlier, and small channels growing
    d3 = [p for p in usable if p.get("outliers_3x", 0) >= 1]
    d2 = [p for p in usable if p.get("outliers_2x", 0) >= 1]
    small = [p for p in usable if p.get("small_growing")]
    breakout = clamp(len(d3) * 15 + len(small) * 20)

    # Openness: TubeLab's Unsaturated formula, channels >= 1K subs, reach outliers removed
    big = [p for p in usable if (p.get("subscribers") or 0) >= 1000 and p.get("reach_avg_views_per_sub") is not None]
    reaches = [p["reach_avg_views_per_sub"] for p in big]
    if reaches:
        cut = statistics.median(reaches) * 3
        kept = [r for r in reaches if r <= cut]
        for p in big:
            if p["reach_avg_views_per_sub"] > cut: excluded.append(f"{p.get('channel')}: reach {p['reach_avg_views_per_sub']} > 3x sample median, left out of Openness")
        openness_tl = clamp(statistics.mean(kept) / 1.1 * 100) if kept else None
        # same formula on MEDIAN views per sub: one viral video cannot inflate it
        mreach = [p["reach_median_views_per_sub"] for p in big if p.get("reach_median_views_per_sub") is not None]
        openness_med = clamp(statistics.mean(mreach) / 1.1 * 100) if mreach else None
        cand = [x for x in (openness_tl, openness_med) if x is not None]
        openness = min(cand) if cand else None
    else:
        openness = openness_tl = openness_med = None
    fading = [p for p in usable if p.get("fading")]
    rel_found = cfg.get("channels_from_relevance_search")
    if rel_found is None:
        notes.append("channels_from_relevance_search not given: if every channel came from view-sorted "
                     "searches, Breakout is biased upward (survivor bias)")
    giants = sum(1 for p in usable if (p.get("subscribers") or 0) >= 1_000_000)

    # Money signal: judgment tier + visible non-ad methods + mid-roll-length share
    tier = {"high": 70, "medium": 50, "low": 25}.get(j.get("advertiser_tier"))
    with_methods = sum(1 for m in money if isinstance(m, dict) and m.get("methods_seen"))
    read = sum(1 for m in money if isinstance(m, dict) and m.get("descriptions_read"))
    long_share = statistics.median([p["share_over_8min"] for p in usable if p.get("share_over_8min") is not None] or [0])
    money_score = None
    if tier is not None:
        money_score = clamp(tier + (20 * with_methods / read if read else 0) + (10 if long_share >= 0.6 else 0))

    diff = j.get("production_difficulty")
    ease = clamp((6 - diff) * 20) if diff else None

    tsig = None
    if trends and cfg.get("trend_term"):
        tsig = (trends.get("terms", {}).get(cfg["trend_term"]) or {}).get("signal")
    tmod = {"rising": 10, "declining": -10}.get(tsig, 0)

    parts = [(demand, .25), (breakout, .25), (openness, .20), (money_score, .20), (ease, .10)]
    have = [(s, w) for s, w in parts if s is not None]
    opp = clamp(sum(s * w for s, w in have) / sum(w for _, w in have) + tmod) if have else None

    # Gates, in order. A gate overrides the number.
    if n < 5:
        verdict = "INSUFFICIENT DATA"; why = f"only {n} on-topic channels profiled; need 5 to score, 8 to validate"
    elif j.get("policy_risk") == "high":
        verdict = "AVOID"; why = "policy risk judged high (reused / inauthentic / made-for-kids pattern)"
    elif len(d3) < 2:
        verdict = "UNPROVEN"; why = f"{len(d3)} channel(s) with a 3x outlier; one hit proves a topic, not a niche"
    elif tsig == "declining" and (openness or 0) < 40:
        verdict = "AVOID"; why = "interest declining and the channels in it are not reaching past their subscribers"
    elif (openness or 0) < 40 and not small:
        verdict = "CROWDED"; why = f"openness {openness}, no small channel breaking in"
    elif len(fading) * 2 > n:
        verdict = "AVOID"; why = f"{len(fading)} of {n} channels fading (newest 10 videos < half the 10 before): a spike wearing off"
    elif (n >= 8 and len(d3) >= 3 and len(small) >= 2 and (opp or 0) >= 60
          and (demand or 0) >= 50 and (openness or 0) >= 50 and (rel_found or 0) >= 3):
        verdict = "VALIDATED"; why = f"{len(d3)} distinct channels with 3x outliers, {len(small)} small channels growing"
    else:
        verdict = "PROMISING"; why = ("signal on several channels but a gate is not met: " +
               ", ".join(x for x, ok in [(f"channels {n}<8", n >= 8), (f"3x channels {len(d3)}<3", len(d3) >= 3),
                                         (f"small growing {len(small)}<2", len(small) >= 2),
                                         (f"opportunity {opp}<60", (opp or 0) >= 60),
                                         (f"demand {demand}<50", (demand or 0) >= 50),
                                         (f"openness {openness}<50", (openness or 0) >= 50),
                                         (f"channels from relevance search {rel_found}<3", (rel_found or 0) >= 3)] if not ok))
    return {"niche": cfg["niche"], "format": cfg.get("format"), "language": cfg.get("language"),
            "verdict": verdict, "why": why, "opportunity": opp,
            "scores": {"demand": demand, "breakout": breakout, "openness": openness,
                       "money_signal": money_score, "production_ease": ease},
            "evidence": {"channels_scored": n, "median_of_channel_medians": int(mm) if mm else None,
                         "channels_with_3x_outlier": [p.get("channel") for p in d3],
                         "channels_with_2x_outlier": len(d2),
                         "small_growing": [p.get("channel") for p in small],
                         "channels_over_1M_subs": giants,
                         "fading": [p.get("channel") for p in fading],
                         "openness_tubelab_formula": openness_tl, "openness_median_reach": openness_med,
                         "channels_from_relevance_search": rel_found,
                         "tubelab_market_size_formula": market_size_tl,
                         "channels_showing_non_ad_income": f"{with_methods}/{read}" if read else "not read",
                         "median_share_videos_8min_plus": long_share,
                         "trend": tsig or "not checked"},
            "judgment": j, "excluded": excluded, "notes": notes}

def show(r):
    s = r["scores"]
    print(f"\n  {r['niche']}  [{r['format'] or ''}]")
    print(f"    VERDICT {r['verdict']}  opportunity {r['opportunity']} {band(r['opportunity'])}  - {r['why']}")
    for k in ("demand", "breakout", "openness", "money_signal", "production_ease"):
        print(f"      {k:<16} {str(s[k]):>4} {band(s[k])}")
    e = r["evidence"]
    print(f"    channels {e['channels_scored']}, median of medians {e['median_of_channel_medians']}, "
          f"3x-outlier channels {len(e['channels_with_3x_outlier'])}, small growing {len(e['small_growing'])}, "
          f"1M+ channels {e['channels_over_1M_subs']}, fading {len(e['fading'])}, trend {e['trend']}")
    print(f"    openness: TubeLab formula {e['openness_tubelab_formula']}, median-reach {e['openness_median_reach']} (lower one used)")
    for x in r["excluded"]: print(f"    excluded: {x}")
    for x in r.get("notes", []): print(f"    note: {x}")

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; files = [x for x in a if x != "--json"]
    if not files: print(__doc__); sys.exit(1)
    res = sorted((score(f) for f in files), key=lambda r: -(r["opportunity"] or 0))
    order = ["VALIDATED", "PROMISING", "UNPROVEN", "CROWDED", "INSUFFICIENT DATA", "AVOID"]
    res.sort(key=lambda r: order.index(r["verdict"]))
    if as_json: print(json.dumps(res, indent=1, ensure_ascii=False)); return
    for r in res: show(r)
    print("\n  Bands: 🟢 71+  🟡 50-70  🔴 <50. Money is a visible-signal score, not revenue.\n")

if __name__ == "__main__":
    main()
