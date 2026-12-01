#!/usr/bin/env python3
"""Production manifest: the resumable source of truth for one episode's assets, blocks and edit.

Our own implementation of the manifest idea in the reference skill (zack/manifest.json there).
Lives at studio/episodes/<slug>/manifest.json next to state.json (state = stages; manifest = assets).

Commands:
  init <ep_dir> --style <style-id>
  asset <ep_dir> <id> --kind character|prop|environment|state --source <file or url> --license CC0|own|... [--parent <id>] [--engine blender|...]
  block <ep_dir> <id> --t0 0 --t1 10 [--engine blender] [--status planned|rendering|done|failed] [--file shots/b01.mp4] [--assets a,b]
  attempt <ep_dir> <block> --result ok|failed --note "..."      # retry ladder: refuses after 8 failures
  beats <ep_dir> <words.json> <kw1,kw2,...>                      # beat map: first time each keyword is spoken
  check <ep_dir>                                                 # every block done, every block asset known
"""
import argparse, json, os, re, sys, datetime as dt

MAX_ATTEMPTS = 8
def now(): return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def path(d): return os.path.join(d, "manifest.json")
def load(d):
    if not os.path.exists(path(d)): sys.exit(f"no manifest in {d}; run init")
    return json.load(open(path(d), encoding="utf-8"))
def save(d, m): m["updated"] = now(); json.dump(m, open(path(d), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("init"); p.add_argument("dir"); p.add_argument("--style", required=True)
    p = sp.add_parser("asset"); p.add_argument("dir"); p.add_argument("id"); p.add_argument("--kind", required=True)
    p.add_argument("--source", required=True); p.add_argument("--license", required=True); p.add_argument("--parent"); p.add_argument("--engine")
    p = sp.add_parser("block"); p.add_argument("dir"); p.add_argument("id"); p.add_argument("--t0", type=float); p.add_argument("--t1", type=float)
    p.add_argument("--engine"); p.add_argument("--status"); p.add_argument("--file"); p.add_argument("--assets")
    p = sp.add_parser("attempt"); p.add_argument("dir"); p.add_argument("block"); p.add_argument("--result", required=True, choices=["ok", "failed"]); p.add_argument("--note", default="")
    p = sp.add_parser("beats"); p.add_argument("dir"); p.add_argument("words"); p.add_argument("keywords")
    p = sp.add_parser("check"); p.add_argument("dir")
    a = ap.parse_args()
    if a.cmd == "init":
        if os.path.exists(path(a.dir)): sys.exit("manifest exists")
        save(a.dir, {"style": a.style, "created": now(), "assets": {}, "blocks": {}, "beats": {}, "narration": None, "edit_map": None}); print("ok"); return
    m = load(a.dir)
    if a.cmd == "asset":
        if a.parent and a.parent not in m["assets"]: sys.exit(f"parent {a.parent} unknown (states derive from a base asset)")
        m["assets"][a.id] = {"kind": a.kind, "source": a.source, "license": a.license, "parent": a.parent, "engine": a.engine, "added": now()}
    elif a.cmd == "block":
        b = m["blocks"].setdefault(a.id, {"status": "planned", "attempts": []})
        for k in ("t0", "t1", "engine", "status", "file"):
            if getattr(a, k) is not None: b[k] = getattr(a, k)
        if a.assets:
            ids = [x.strip() for x in a.assets.split(",") if x.strip()]
            unknown = [x for x in ids if x not in m["assets"]]
            if unknown: sys.exit(f"block uses unregistered assets {unknown}: make their sheets first (consistency gate)")
            b["assets"] = ids
    elif a.cmd == "attempt":
        b = m["blocks"].get(a.block) or sys.exit("unknown block")
        fails = sum(1 for x in b["attempts"] if x["result"] == "failed")
        if fails >= MAX_ATTEMPTS: sys.exit(f"{a.block}: {fails} failed attempts; stop and surface it to the person")
        b["attempts"].append({"at": now(), "result": a.result, "note": a.note})
        b["status"] = "done" if a.result == "ok" else "failed"
    elif a.cmd == "beats":
        words = json.load(open(a.words, encoding="utf-8")); norm = lambda w: re.sub(r"[^\w]", "", w.lower())
        for kw in [k.strip() for k in a.keywords.split(",") if k.strip()]:
            hit = next((w for w in words if norm(w["w"]) == norm(kw)), None)
            m["beats"][kw] = hit["s"] if hit else None
        missing = [k for k, v in m["beats"].items() if v is None]
        if missing: print("WARN keywords not found in narration:", missing)
    elif a.cmd == "check":
        bad = [k for k, b in m["blocks"].items() if b.get("status") != "done"]
        gaps = []; blocks = sorted((b.get("t0", 0), b.get("t1", 0), k) for k, b in m["blocks"].items())
        for (s0, e0, k0), (s1, e1, k1) in zip(blocks, blocks[1:]):
            if s1 > e0 + 1e-6: gaps.append(f"{k0}->{k1} gap {s1 - e0:.2f}s")
        print("blocks not done:", bad or "none"); print("timeline gaps:", gaps or "none")
        sys.exit(1 if bad or gaps else 0)
    save(a.dir, m); print("ok")

if __name__ == "__main__": main()
