#!/usr/bin/env python3
"""Edit map -> ffmpeg -vf: motivated zoom punches and screen shakes timed to the beat map.

Our own implementation of the "edit map" idea described in the reference skill (its zack_edit.py was
not provided). Not a recovered file.

edit_map.json:
{"w": 1080, "h": 1920,
 "punch": [{"t": 3.2, "dur": 0.4, "amount": 0.08, "hold": 0.6}],   # ease to 1+amount, hold, ease back
 "shake": [{"t": 10.0, "dur": 0.3, "amp": 0.01}]}                  # +-amp of frame size, decaying
Usage: edit_map.py edit_map.json --print-vf        (prints the filter string to fold into an encode)
       edit_map.py edit_map.json in.mp4 out.mp4    (applies it, audio copied)
Implementation: scale with eval=frame (zoom as a function of t), then crop back to WxH with a
per-frame offset (shake). Ease = smoothstep. A shake is a damped sine, never random (repeatable).
"""
import json, subprocess, sys

def smooth(x): return f"(({x})*({x})*(3-2*({x})))"

def zoom_expr(punches):
    parts = []
    for p in punches:
        t, d, a, hold = p["t"], p.get("dur", 0.4), p.get("amount", 0.08), p.get("hold", 0.5)
        up = f"clip((t-{t})/{d},0,1)"; down = f"clip((t-{t}-{d}-{hold})/{d},0,1)"
        parts.append(f"{a}*({smooth(up)}-{smooth(down)})")
    return "1+" + "+".join(parts) if parts else "1"

def shake_expr(shakes, axis):
    parts = []
    for s in shakes:
        t, d, amp = s["t"], s.get("dur", 0.3), s.get("amp", 0.01)
        f = 9 if axis == "x" else 7  # must stay well under fps/2 or it aliases into a static offset
        parts.append(f"between(t,{t},{t + d})*{amp}*sin(2*PI*{f}*(t-{t}))*(1-(t-{t})/{d})")
    return "+".join(parts) if parts else "0"

def vf(m):
    W, H = m["w"], m["h"]; z = zoom_expr(m.get("punch", []))
    sx, sy = shake_expr(m.get("shake", []), "x"), shake_expr(m.get("shake", []), "y")
    pad = 1 + 2 * max([s.get("amp", 0.01) for s in m.get("shake", [])] or [0])
    return (f"scale=w='trunc({W}*{pad}*({z})/2)*2':h='trunc({H}*{pad}*({z})/2)*2':eval=frame:flags=bicubic,"
            f"crop={W}:{H}:x='(iw-{W})/2+({sx})*{W}':y='(ih-{H})/2+({sy})*{H}'")

if __name__ == "__main__":
    m = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == "--print-vf": print(vf(m)); sys.exit()
    src, out = sys.argv[2], sys.argv[3]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf(m), "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                    "-pix_fmt", "yuv420p", "-c:a", "copy", out], check=True)
    print(out)
