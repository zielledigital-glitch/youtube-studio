#!/usr/bin/env python3
"""Validate and summarise an artistic QA scorecard (studio/templates/art_qa.json).
Rules: every criterion scored 0-10 with non-empty evidence unless listed in not_applicable (with reason);
average over scored criteria; any critical defect = FAIL; PASS needs average >= 8.0 and no critical
defect. The verdict is internal and never replaces the person's approval.
Usage: art_qa.py scorecard.json   (exit 0 PASS, 1 FAIL, 2 incomplete)
"""
import json, sys
c = json.load(open(sys.argv[1], encoding="utf-8"))
na = {x.split(":")[0].strip() for x in c.get("not_applicable", [])}
missing, vals = [], {}
for k, v in c["scores"].items():
    if k in na: continue
    s = v.get("score")
    if s is None or not (0 <= s <= 10) or not str(v.get("evidence", "")).strip(): missing.append(k); continue
    vals[k] = s
if missing: print("INCOMPLETE: no score/evidence for", missing); sys.exit(2)
avg = sum(vals.values()) / len(vals)
low = sorted(vals.items(), key=lambda kv: kv[1])[:4]
crit = c.get("critical_defects", [])
verdict = "PASS" if avg >= 8.0 and not crit else "FAIL"
print(f"{verdict}: average {avg:.1f} over {len(vals)} criteria; weakest {low}; critical defects: {crit or 'none'}")
print("Internal verdict only: the person's artistic approval is separate.")
sys.exit(0 if verdict == "PASS" else 1)
