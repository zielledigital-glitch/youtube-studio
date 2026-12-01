#!/usr/bin/env python3
"""Validate a storyboard (04_storyboard.yaml) before any render spend.

Errors block the stage. Warnings go to the cinematographer / retention-analyst.
The anti-slideshow rules are the point: a shot with no camera move AND no in-frame action is a
slide. Too many slides in a row, or in total, fails the board.

Usage: validate_storyboard.py <path/to/04_storyboard.yaml> [--state <episode>/state.json]
Exit code 0 = pass (warnings allowed), 1 = errors.
"""
import argparse, json, os, sys
import yaml

ENGINES = {"hyperframes", "remotion", "blender", "i2v", "t2v", "still_move"}
BEATS = {"hook", "loop", "escalation", "turn", "payoff", "outro"}
TRANSITIONS = {"cut", "match_cut", "whip", "dissolve", "dip_black", "smash_cut", "none"}
STATIC_MOVES = {"", "static", "none", "locked", "locked-off", "hold"}
# (min shot s, max shot s, max static share, hook must start by s)
RULES = {"short": (0.6, 6.0, 0.15, 0.0), "long": (1.0, 12.0, 0.25, 0.0)}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("board"); ap.add_argument("--state")
    a = ap.parse_args()
    b = yaml.safe_load(open(a.board, encoding="utf-8"))
    err, warn = [], []
    fmt = b.get("format", "")
    kind = "short" if fmt.startswith("short") else "long" if fmt.startswith("long") else None
    if not kind: err.append(f"format '{fmt}' must start with short- or long-")
    state = a.state or os.path.join(os.path.dirname(os.path.abspath(a.board)), "state.json")
    if os.path.exists(state):
        sf = json.load(open(state, encoding="utf-8")).get("format")
        if sf and sf != fmt: err.append(f"format {fmt} differs from state.json {sf}")
    shots = b.get("shots") or []
    if not shots: err.append("no shots")
    mn, mx, static_max, _ = RULES.get(kind, RULES["long"])
    total, static, run, ids = 0.0, 0, 0, set()
    for i, s in enumerate(shots):
        sid = s.get("id", f"#{i}")
        if sid in ids: err.append(f"{sid}: duplicate id")
        ids.add(sid)
        d = float(s.get("dur") or 0); total += d
        if d <= 0: err.append(f"{sid}: dur must be > 0")
        elif d < mn: warn.append(f"{sid}: {d}s is under {mn}s; reads as a flash")
        elif d > mx: warn.append(f"{sid}: {d}s is over {mx}s for {kind}; split it or add a camera beat")
        if s.get("engine") not in ENGINES: err.append(f"{sid}: engine '{s.get('engine')}' not in {sorted(ENGINES)}")
        if s.get("beat") not in BEATS: err.append(f"{sid}: beat '{s.get('beat')}' not in {sorted(BEATS)}")
        if s.get("transition_out", "cut") not in TRANSITIONS: err.append(f"{sid}: transition_out not in {sorted(TRANSITIONS)}")
        if not (s.get("visual") or "").strip(): err.append(f"{sid}: empty visual")
        if s.get("engine") in ("i2v", "t2v", "still_move") and not (s.get("prompt") or "").strip():
            err.append(f"{sid}: engine {s.get('engine')} needs a prompt")
        cam = s.get("camera") or {}
        moving_cam = str(cam.get("move", "")).strip().lower() not in STATIC_MOVES
        acting = bool((s.get("action") or "").strip())
        if not (moving_cam or acting):
            static += 1; run += 1
            if run >= 2: warn.append(f"{sid}: second static shot in a row (no camera move, no action)")
        else: run = 0
        if not cam.get("size"): warn.append(f"{sid}: no shot size")
        if not (s.get("lighting") or "").strip(): warn.append(f"{sid}: no lighting note")
    if shots and shots[0].get("beat") != "hook": err.append("first shot must be the hook")
    if shots and static / len(shots) > static_max:
        err.append(f"slideshow risk: {static}/{len(shots)} shots have neither camera move nor action (max {static_max:.0%})")
    if b.get("duration") and abs(float(b["duration"]) - total) > 0.5:
        err.append(f"duration {b['duration']} differs from sum of shots {total:.1f}")
    if kind == "short" and total > 180: err.append(f"{total:.0f}s is over the 3-minute Shorts limit")
    if kind == "long" and total < 60: warn.append(f"long format only {total:.0f}s")
    for w in warn: print("WARN ", w)
    for e in err: print("ERROR", e)
    print(f"{'FAIL' if err else 'PASS'}: {len(shots)} shots, {total:.1f}s, static {static}/{len(shots)}")
    sys.exit(1 if err else 0)

if __name__ == "__main__": main()
