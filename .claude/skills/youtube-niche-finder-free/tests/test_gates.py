#!/usr/bin/env python3
"""Gate tests on SYNTHETIC profiles (made-up channels, used only to exercise the rules).
    python3 test_gates.py"""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
SCORE = os.path.join(HERE, "..", "scripts", "score_niche.py")

def ch(name, subs, med, o3=0, sg=False, mom=1.0, cv=1.0):
    return {"channel": name, "channel_id": name, "subscribers": subs, "median_views": med,
            "max_views": med * 5, "reach_avg_views_per_sub": med * 1.3 / subs,
            "reach_median_views_per_sub": med / subs, "outliers_3x": o3, "outliers_2x": o3,
            "small_growing": sg, "fading": mom < 0.5, "momentum_new10_vs_prev10": mom,
            "share_over_8min": 0.8, "cv": cv}

CASES = {
  "INSUFFICIENT DATA": [ch(f"c{i}", 50_000, 40_000, 1, True) for i in range(4)],
  "UNPROVEN": [ch("viral", 5_000, 3_000, 1, False, cv=3)] + [ch(f"c{i}", 80_000, 20_000) for i in range(7)],
  "CROWDED": [ch(f"big{i}", 3_000_000, 400_000, 1) for i in range(8)],
  "AVOID": [ch(f"f{i}", 40_000, 30_000, 1, False, mom=0.3) for i in range(6)] + [ch(f"c{i}", 40_000, 30_000, 1, True) for i in range(3)],
  "VALIDATED": [ch(f"s{i}", 30_000, 60_000, 2, True, mom=1.6) for i in range(5)] + [ch(f"e{i}", 400_000, 150_000, 1) for i in range(4)],
}
fails = 0
with tempfile.TemporaryDirectory() as d:
    for want, profs in CASES.items():
        json.dump(profs, open(os.path.join(d, "p.json"), "w"))
        cfg = {"niche": want, "profiles": "p.json", "channels_from_relevance_search": 4,
               "judgment": {"advertiser_tier": "medium", "production_difficulty": 2, "policy_risk": "low"}}
        json.dump(cfg, open(os.path.join(d, "n.json"), "w"))
        got = json.loads(subprocess.run([sys.executable, SCORE, os.path.join(d, "n.json"), "--json"],
                                        capture_output=True, text=True).stdout)[0]
        ok = got["verdict"] == want; fails += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  want {want:<17} got {got['verdict']:<17} {got['why']}")
sys.exit(1 if fails else 0)
