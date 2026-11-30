#!/usr/bin/env python3
"""Word-level timings with faster-whisper on CPU (int8). Free, local, MIT.
Decodes with ffmpeg first: faster-whisper 1.2.1 + av 19 break on av.open(metadata_errors=...).
Usage: transcribe.py audio.wav out_words.json --lang en|pt|es [--model small]
"""
import argparse, json, subprocess, numpy as np
from faster_whisper import WhisperModel
ap = argparse.ArgumentParser(); ap.add_argument("audio"); ap.add_argument("out")
ap.add_argument("--lang", default="en"); ap.add_argument("--model", default="small")
a = ap.parse_args()
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", a.audio, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
segs, _ = WhisperModel(a.model, device="cpu", compute_type="int8").transcribe(
    np.frombuffer(pcm, np.float32), language=a.lang, word_timestamps=True)
words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for s in segs for w in s.words]
json.dump(words, open(a.out, "w", encoding="utf-8"), ensure_ascii=False)
print(f"{len(words)} words -> {a.out}")
