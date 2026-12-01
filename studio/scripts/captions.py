#!/usr/bin/env python3
"""Build styled captions from the SCRIPT text + word timings from faster-whisper.

The script is the source of truth for wording (ASR mishears names, numbers and non-English);
whisper only supplies timing. Words are aligned with difflib; unmatched script words inherit
interpolated times from their neighbours.
Usage: captions.py script.txt words.json out.ass --aspect 16:9|9:16 [--max-words 4] [--offset 0.3]
words.json: [{"w": "...", "s": 0.0, "e": 0.2}, ...] (from studio/scripts/transcribe.py)
"""
import argparse, json, re, difflib

def norm(w): return re.sub(r"[^\w]", "", w.lower())

def align(script_words, asr):
    a = [norm(w) for w in script_words]; b = [norm(x["w"]) for x in asr]
    times = [None] * len(a)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            times[blk.a + k] = (asr[blk.b + k]["s"], asr[blk.b + k]["e"])
    # Interpolate gaps between known anchors.
    known = [i for i, t in enumerate(times) if t]
    if not known: raise SystemExit("no words aligned; check language/model")
    for i in range(len(times)):
        if times[i]: continue
        prev = max([k for k in known if k < i], default=None); nxt = min([k for k in known if k > i], default=None)
        s = times[prev][1] if prev is not None else 0.0
        e = times[nxt][0] if nxt is not None else s + 0.4
        span = [j for j in range(len(times)) if (prev is None or j > prev) and (nxt is None or j < nxt)]
        step = (e - s) / max(len(span), 1); j = span.index(i)
        times[i] = (s + j * step, s + (j + 1) * step)
    return times

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script"); ap.add_argument("words"); ap.add_argument("out")
    ap.add_argument("--aspect", default="16:9"); ap.add_argument("--max-words", type=int, default=4)
    ap.add_argument("--offset", type=float, default=0.0, help="seconds the narration starts after 0 in the edit")
    a = ap.parse_args()
    sw = open(a.script, encoding="utf-8").read().split()
    times = [(s0 + a.offset, e0 + a.offset) for s0, e0 in align(sw, json.load(open(a.words, encoding="utf-8")))]
    W, H = (1920, 1080) if a.aspect == "16:9" else (1080, 1920)
    size, marg = (64, 90) if a.aspect == "16:9" else (78, 520)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,DejaVu Sans,{size},&H00F2E6C9,&H0059A2FF,&H00101418,&H64000000,1,0,0,0,100,100,0,0,1,4,2,2,80,80,{marg},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []; i = 0
    while i < len(sw):
        grp = list(range(i, min(i + a.max_words, len(sw))))
        # break after sentence punctuation so a caption never straddles two sentences
        for k, j in enumerate(grp):
            if re.search(r"[.!?]$", sw[j]): grp = grp[:k + 1]; break
        s, e = times[grp[0]][0], times[grp[-1]][1] + 0.12
        # active word highlighted in the secondary colour (karaoke-style \k timing, centiseconds)
        txt = "".join(f"{{\\k{max(1, round((times[j][1] - times[j][0]) * 100))}}}{sw[j]} " for j in grp).strip()
        lines.append([s, e, txt])
        i = grp[-1] + 1
    for k in range(len(lines) - 1):  # never overlap the next caption
        lines[k][1] = min(lines[k][1], lines[k + 1][0])
    lines = [f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{txt}" for s, e, txt in lines]
    open(a.out, "w", encoding="utf-8").write(head + "\n".join(lines) + "\n")
    print(f"{len(lines)} caption events -> {a.out}")

if __name__ == "__main__": main()
