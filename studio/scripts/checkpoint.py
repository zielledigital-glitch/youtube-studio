#!/usr/bin/env python3
"""Episode checkpoints: the production pipeline as a state file that survives sessions.

Each episode lives in studio/episodes/<slug>/ with a state.json. Every stage has an owner agent,
required outputs and a status. A stage can only be marked done when its outputs exist and every
earlier stage is done (or explicitly skipped with a reason). The final stage, human_approval, can
only be recorded by the person: agents must never run `approve`.

Commands:
  new <slug> --concept <id> --format <short-9x16|short-16x9|long-16x9|long-9x16> [--lang en]
  status [<slug>]                 # one episode, or every episode
  start <slug> <stage>            # mark in_progress (checks earlier stages)
  done <slug> <stage> [--note ..] # verifies required outputs exist
  block <slug> <stage> --note ..  # record a blocker (tool, quota, missing fact)
  skip <slug> <stage> --note ..   # only for stages that do not apply (reason required)
  reopen <slug> <stage> --note .. # send a stage back; later stages go back to todo
  approve <slug> --i-am-the-human --note ..   # the person only; never an agent
  next [<slug>]                   # what to do next and who owns it
"""
import argparse, json, os, shutil, sys, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP_DIR = os.path.join(ROOT, "episodes")
TEMPLATE = os.path.join(ROOT, "templates", "episode")

# (stage, owner agent, required outputs relative to the episode folder)
STAGES = [
    ("research",            "niche-researcher",          ["00_research.md"]),
    ("concept",             "channel-strategist",        ["01_concept.md"]),
    ("script",              "screenwriter",              ["02_script.md", "narration.txt"]),
    ("fact_check",          "historical-researcher",     ["03_factcheck.md"]),
    ("storyboard",          "storyboard-artist",         ["04_storyboard.yaml"]),
    ("visual_direction",    "creative-director",         ["05_visual_direction.md"]),
    ("characters",          "character-designer",        ["06_characters.md"]),
    ("environments",        "environment-designer",      ["07_environments.md"]),
    ("animation",           "animation-director",        ["08_animation.md"]),
    ("narration",           "voice-director",            ["09_narration.md"]),
    ("audio",               "sound-designer",            ["10_audio.md"]),
    ("edit",                "video-editor",              ["11_edit.md"]),
    ("thumbnail",           "thumbnail-designer",        ["12_thumbnail.md"]),
    ("title",               "youtube-growth-strategist", ["13_packaging.md"]),
    ("monetization_review", "monetization-specialist",   ["14_monetization.md"]),
    ("qa",                  "quality-assurance",         ["15_qa.md"]),
    ("human_approval",      "the person (never an agent)", ["16_approval.md"]),
]
NAMES = [s[0] for s in STAGES]
FORMATS = {"short-9x16": (1080, 1920), "short-16x9": (1920, 1080), "long-16x9": (1920, 1080), "long-9x16": (1080, 1920)}

def now(): return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def path(slug, *p): return os.path.join(EP_DIR, slug, *p)

def load(slug):
    f = path(slug, "state.json")
    if not os.path.exists(f): sys.exit(f"no episode '{slug}' (looked for {f})")
    return json.load(open(f, encoding="utf-8"))

def save(st):
    st["updated"] = now()
    json.dump(st, open(path(st["slug"], "state.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

def log(st, msg): st["log"].append(f"{now()} {msg}")

def check_order(st, stage):
    i = NAMES.index(stage)
    pending = [n for n in NAMES[:i] if st["stages"][n]["status"] not in ("done", "skipped")]
    if pending: sys.exit(f"cannot work on '{stage}': earlier stages not done: {', '.join(pending)}")

def cmd_new(a):
    if a.format not in FORMATS: sys.exit(f"format must be one of {list(FORMATS)}")
    d = path(a.slug)
    if os.path.exists(d): sys.exit(f"{d} exists")
    shutil.copytree(TEMPLATE, d)
    w, h = FORMATS[a.format]
    st = {"slug": a.slug, "concept": a.concept, "format": a.format, "width": w, "height": h, "lang": a.lang,
          "official_episode": False, "created": now(), "updated": now(), "log": [],
          "stages": {n: {"status": "todo", "owner": o, "outputs": outs, "notes": []} for n, o, outs in STAGES}}
    log(st, f"created from template, format {a.format} {w}x{h}, concept {a.concept}")
    save(st); print(f"created {d}")

def show(st):
    print(f"\n{st['slug']}  concept={st['concept']}  format={st['format']}  lang={st['lang']}  updated={st['updated']}")
    for n in NAMES:
        s = st["stages"][n]; mark = {"todo": " ", "in_progress": ">", "done": "x", "blocked": "!", "skipped": "-"}[s["status"]]
        last = s["notes"][-1] if s["notes"] else ""
        print(f"  [{mark}] {n:20s} {s['owner']:28s} {last[:70]}")

def cmd_status(a):
    slugs = [a.slug] if a.slug else sorted(x for x in os.listdir(EP_DIR) if os.path.isfile(path(x, "state.json")))
    if not slugs: print("no episodes yet"); return
    for s in slugs: show(load(s))

def cmd_start(a):
    st = load(a.slug); check_order(st, a.stage)
    if a.stage == "human_approval": sys.exit("human_approval is recorded with `approve` by the person")
    st["stages"][a.stage]["status"] = "in_progress"; log(st, f"start {a.stage}"); save(st); print("ok")

def cmd_done(a):
    st = load(a.slug); check_order(st, a.stage)
    if a.stage == "human_approval": sys.exit("only `approve` (the person) closes human_approval")
    missing = [o for o in st["stages"][a.stage]["outputs"] if not os.path.exists(path(a.slug, o))]
    if missing: sys.exit(f"missing outputs for {a.stage}: {missing}")
    def untouched(o):
        f, t = path(a.slug, o), os.path.join(TEMPLATE, o)
        body = open(f, encoding="utf-8").read().strip()
        return not body or (os.path.exists(t) and body == open(t, encoding="utf-8").read().strip())
    blank = [o for o in st["stages"][a.stage]["outputs"] if untouched(o)]
    if blank: sys.exit(f"outputs still empty or identical to the template: {blank}")
    s = st["stages"][a.stage]; s["status"] = "done"
    if a.note: s["notes"].append(a.note)
    log(st, f"done {a.stage}"); save(st); print("ok")

def cmd_note(a, status):
    st = load(a.slug)
    if status == "skipped" and a.stage in ("script", "storyboard", "edit", "monetization_review", "qa", "human_approval"):
        sys.exit(f"'{a.stage}' cannot be skipped")
    s = st["stages"][a.stage]; s["status"] = status; s["notes"].append(a.note)
    log(st, f"{status} {a.stage}: {a.note}"); save(st); print("ok")

def cmd_reopen(a):
    st = load(a.slug); i = NAMES.index(a.stage)
    for n in NAMES[i:]:
        if st["stages"][n]["status"] != "todo": st["stages"][n]["status"] = "todo"
    st["stages"][a.stage]["notes"].append(f"reopened: {a.note}"); log(st, f"reopen {a.stage}: {a.note}"); save(st); print("ok")

def cmd_approve(a):
    if not a.i_am_the_human: sys.exit("approval is the person's decision: pass --i-am-the-human (agents must never do this)")
    st = load(a.slug); check_order(st, "human_approval")
    with open(path(a.slug, "16_approval.md"), "w", encoding="utf-8") as f:
        f.write(f"# Human approval\n\n- date: {now()}\n- note: {a.note}\n\nApproval covers this cut only. Publishing is a separate, manual step.\n")
    st["stages"]["human_approval"]["status"] = "done"; st["stages"]["human_approval"]["notes"].append(a.note)
    log(st, "approved by the person"); save(st); print("approved")

def cmd_next(a):
    slugs = [a.slug] if a.slug else sorted(x for x in os.listdir(EP_DIR) if os.path.isfile(path(x, "state.json")))
    for slug in slugs:
        st = load(slug)
        for n in NAMES:
            s = st["stages"][n]
            if s["status"] in ("todo", "in_progress", "blocked"):
                print(f"{slug}: next '{n}' ({s['status']}) -> owner {s['owner']}; outputs {s['outputs']}")
                break
        else: print(f"{slug}: all stages closed")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("new"); p.add_argument("slug"); p.add_argument("--concept", required=True)
    p.add_argument("--format", required=True); p.add_argument("--lang", default="en")
    p = sp.add_parser("status"); p.add_argument("slug", nargs="?")
    p = sp.add_parser("next"); p.add_argument("slug", nargs="?")
    for c in ("start", "done"):
        p = sp.add_parser(c); p.add_argument("slug"); p.add_argument("stage", choices=NAMES); p.add_argument("--note")
    for c in ("block", "skip", "reopen"):
        p = sp.add_parser(c); p.add_argument("slug"); p.add_argument("stage", choices=NAMES); p.add_argument("--note", required=True)
    p = sp.add_parser("approve"); p.add_argument("slug"); p.add_argument("--note", required=True)
    p.add_argument("--i-am-the-human", action="store_true")
    a = ap.parse_args()
    {"new": cmd_new, "status": cmd_status, "start": cmd_start, "done": cmd_done, "next": cmd_next,
     "block": lambda a: cmd_note(a, "blocked"), "skip": lambda a: cmd_note(a, "skipped"),
     "reopen": cmd_reopen, "approve": cmd_approve}[a.cmd](a)

if __name__ == "__main__": main()
