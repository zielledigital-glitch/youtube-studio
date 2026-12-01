#!/usr/bin/env python3
"""Assemble rendered shots + narration + SFX/music + captions into a delivery MP4 with ffmpeg.

Edit list (YAML):
  aspect: 16:9 | 9:16
  fps: 30
  out: path/master.mp4
  clips:                       # played in order; each conformed to the canvas (scale+crop, fps)
    - {file: shot1.mp4, in: 0, out: 4.0}
    - {file: shot2.mp4, in: 1.0, out: 3.5, transition: fade}   # fade = 0.4 s crossfade into this clip
    - {file: wide.mp4, in: 0, out: 3, anchor_x: 0.8}           # reframe: 0 = keep left edge, 1 = right edge
  narration: {file: narr.wav, at: 0.5, gain_db: 0}
  sfx:   [{file: whoosh.wav, at: 3.9, gain_db: -6}]
  music: {file: drone.wav, gain_db: -18, duck: true}           # duck = sidechain under narration
  edit_map: edit_map.json                                      # zoom punches + shakes (edit_map.py), before captions
  captions: captions.ass                                       # burned in (optional)
Loudness is normalised to -14 LUFS integrated, -1 dBTP (YouTube reference level).
Usage: assemble.py edit.yaml [--dry-run]
"""
import argparse, os, subprocess, sys
import yaml

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("edit"); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    base = os.path.dirname(os.path.abspath(a.edit))
    e = yaml.safe_load(open(a.edit, encoding="utf-8"))
    P = lambda f: f if os.path.isabs(f) else os.path.join(base, f)
    W, H = (1920, 1080) if e.get("aspect", "16:9") == "16:9" else (1080, 1920)
    fps = e.get("fps", 30); XF = 0.4
    inputs, fv, fa = [], [], []
    # video chain
    t_total = 0.0; prev = None
    for i, c in enumerate(e["clips"]):
        inputs += ["-i", P(c["file"])]
        d = c["out"] - c.get("in", 0)
        fv.append(f"[{i}:v]trim={c.get('in', 0)}:{c['out']},setpts=PTS-STARTPTS,"
                  f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})*{c.get('anchor_x', 0.5)}:(ih-{H})*{c.get('anchor_y', 0.5)},fps={fps},format=yuv420p,setsar=1[v{i}]")
        if prev is None: prev, t_total = f"v{i}", d; continue
        if c.get("transition") == "fade":
            fv.append(f"[{prev}][v{i}]xfade=transition=fade:duration={XF}:offset={t_total - XF:.3f}[x{i}]"); t_total += d - XF
        else:
            fv.append(f"[{prev}][v{i}]concat=n=2:v=1:a=0[x{i}]"); t_total += d
        prev = f"x{i}"
    vlast = prev
    if e.get("edit_map"):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import edit_map, json as _j
        m = _j.load(open(P(e["edit_map"]))); m["w"], m["h"] = W, H
        fv.append(f"[{vlast}]{edit_map.vf(m)}[vem]"); vlast = "vem"
    if e.get("captions"):
        cap = P(e["captions"]).replace("\\", "/").replace(":", "\\:")
        fv.append(f"[{vlast}]ass='{cap}'[vout]"); vlast = "vout"
    # audio chain
    n = len(e["clips"]); mix = []
    def add_audio(item, label):
        nonlocal n
        inputs.extend(["-i", P(item["file"])])
        ms = int(round(item.get("at", 0) * 1000))
        fa.append(f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={item.get('gain_db', 0)}dB,"
                  f"adelay={ms}|{ms},apad=whole_dur={t_total:.3f}[{label}]")
        n += 1; return label
    narr = add_audio(e["narration"], "narr") if e.get("narration") else None
    for k, s in enumerate(e.get("sfx", [])): mix.append(add_audio(s, f"sfx{k}"))
    if e.get("music"):
        m = add_audio(e["music"], "mus")
        if narr and e["music"].get("duck"):
            fa.append(f"[{narr}]asplit=2[narr_a][narr_sc]")
            fa.append(f"[{m}][narr_sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[musd]")
            mix.append("musd"); narr = "narr_a"
        else: mix.append(m)
    if narr: mix.append(narr)
    if not mix: sys.exit("no audio")
    fa.append("".join(f"[{x}]" for x in mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,"
              f"atrim=0:{t_total:.3f},loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[aout]")
    out = P(e["out"])
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fv + fa),
           "-map", f"[{vlast}]", "-map", "[aout]", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(fps), "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", "-t", f"{t_total:.3f}", out]
    if a.dry_run: print(" ".join(cmd)); return
    subprocess.run(cmd, check=True)
    print(f"{out}  {W}x{H}  {t_total:.2f}s")

if __name__ == "__main__": main()
