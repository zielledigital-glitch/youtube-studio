#!/usr/bin/env python3
"""Tests for the studio scripts. Run: python3 studio/tests/test_studio.py (exit 0 = all PASS).
No network, no GPU, no models: checkpoint rules, storyboard gates, caption alignment, SFX, assembly.
"""
import json, os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(os.path.dirname(HERE), "scripts")
FX = os.path.join(HERE, "2026-11-30", "fixtures")
results = []
def check(name, ok, detail=""):
    results.append(ok); print(f"  {'PASS' if ok else 'FAIL'}  {name}  {detail}")
def run(*args, cwd=None):
    p = subprocess.run([sys.executable, *args], capture_output=True, text=True, cwd=cwd); return p.returncode, p.stdout + p.stderr

# storyboard validator
rc, out = run(os.path.join(S, "validate_storyboard.py"), os.path.join(FX, "storyboard_ok.yaml"))
check("valid board passes", rc == 0, out.strip().splitlines()[-1])
rc, out = run(os.path.join(S, "validate_storyboard.py"), os.path.join(FX, "storyboard_slides.yaml"))
check("slideshow board fails", rc == 1 and "slideshow risk" in out and "first shot must be the hook" in out)

# checkpoint: run against a temp copy of the studio tree so real episodes are untouched
tmp = tempfile.mkdtemp(); root = os.path.join(tmp, "studio")
shutil.copytree(os.path.dirname(HERE), root, ignore=shutil.ignore_patterns("tests", "episodes", "library"))
os.makedirs(os.path.join(root, "episodes"))
cp = os.path.join(root, "scripts", "checkpoint.py")
rc, _ = run(cp, "new", "t1", "--concept", "test", "--format", "short-9x16"); check("new episode", rc == 0)
rc, out = run(cp, "done", "t1", "script"); check("cannot skip ahead", rc == 1 and "earlier stages" in out)
rc, out = run(cp, "done", "t1", "research"); check("template file is not 'done'", rc == 1 and "template" in out)
open(os.path.join(root, "episodes", "t1", "00_research.md"), "a").write("\nFACT: test line\n")
rc, _ = run(cp, "done", "t1", "research"); check("edited file can be 'done'", rc == 0)
rc, out = run(cp, "skip", "t1", "script", "--note", "x"); check("script cannot be skipped", rc == 1)
rc, out = run(cp, "approve", "t1", "--note", "x"); check("approve needs the human flag", rc == 1 and "person" in out)
st = json.load(open(os.path.join(root, "episodes", "t1", "state.json")))
check("state.json records progress", st["stages"]["research"]["status"] == "done" and st["width"] == 1080)
check("credit guard in template", json.load(open(os.path.join(root, "episodes", "t1", ".hyperframes", "credit-limit.json")))["credits"] == 0)

# captions: script wording wins over ASR, times interpolate
sys.path.insert(0, S); import captions
words = [{"w": "Toda", "s": 0.0, "e": 0.2}, {"w": "noite", "s": 0.2, "e": 0.5}, {"w": "112°C", "s": 0.6, "e": 1.4}, {"w": "hoje", "s": 1.6, "e": 1.9}]
t = captions.align("Toda noite cento e doze degraus hoje".split(), words)
check("caption alignment keeps script words and monotonic times", all(t[i][0] <= t[i + 1][0] for i in range(len(t) - 1)) and t[-1][0] == 1.6)

# sfx + assemble (ffmpeg only)
d = tempfile.mkdtemp()
rc, _ = run(os.path.join(S, "sfx_synth.py"), "whoosh", os.path.join(d, "w.wav"), "--dur", "1.0"); check("sfx synth", rc == 0)
subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=640x360:r=30:d=2", "-pix_fmt", "yuv420p", os.path.join(d, "a.mp4")], check=True)
open(os.path.join(d, "e.yaml"), "w").write("aspect: '9:16'\nout: o.mp4\nclips:\n - {file: a.mp4, in: 0, out: 1.5}\n - {file: a.mp4, in: 0, out: 1.5, transition: fade, anchor_x: 0.9}\nsfx:\n - {file: w.wav, at: 0.2}\n")
rc, out = run(os.path.join(S, "assemble.py"), os.path.join(d, "e.yaml"))
probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", os.path.join(d, "o.mp4")], capture_output=True, text=True).stdout.strip()
check("assemble 9:16 with crossfade", rc == 0 and probe == "1080,1920", probe)
shutil.rmtree(tmp); shutil.rmtree(d)
print(f"{sum(results)}/{len(results)} PASS"); sys.exit(0 if all(results) else 1)
