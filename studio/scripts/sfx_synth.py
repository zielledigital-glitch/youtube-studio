#!/usr/bin/env python3
"""Procedural sound effects and beds: original, deterministic, no third-party licenses.

Not a replacement for recorded Foley; a free baseline layer for ambience, transitions and stingers.
Usage: python3 sfx_synth.py <kind> <out.wav> [--dur S] [--seed N]
kinds: ocean, wind, room_tone, whoosh, riser, hit, chime, heartbeat, drone, clock, footstep, flicker
"""
import argparse, wave, numpy as np

SR = 48000

def _lp(x, a):  # one-pole low-pass, a in (0,1): higher = darker
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc = a * acc + (1 - a) * v; y[i] = acc
    return y

def _env(n, att, rel):
    e = np.ones(n); a = int(att * SR); r = int(rel * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e

def gen(kind, dur, rng):
    n = int(dur * SR); t = np.arange(n) / SR; w = rng.standard_normal(n)
    if kind == "ocean":
        swell = 0.55 + 0.45 * np.sin(2 * np.pi * t / 6.5) ** 2
        return _lp(w, 0.985) * swell * 6 * _env(n, 1.5, 1.5)
    if kind == "wind":
        gust = 0.5 + 0.5 * np.sin(2 * np.pi * t / 4.1 + np.sin(2 * np.pi * t / 9.3))
        return (_lp(w, 0.97) * 4 * gust + _lp(w, 0.995) * 6) * _env(n, 1, 1)
    if kind == "room_tone":
        return _lp(w, 0.993) * 2 + 0.02 * np.sin(2 * np.pi * 50 * t)
    if kind == "whoosh":
        bell = np.exp(-((t - dur * 0.6) ** 2) / (2 * (dur * 0.18) ** 2))
        bright = _lp(w, 0.8) * bell * 1.2
        return (bright + _lp(w, 0.97) * bell * 3) * _env(n, 0.02, 0.05)
    if kind == "riser":
        f = 80 * (2 ** (t / dur * 3)); ph = 2 * np.pi * np.cumsum(f) / SR
        return (0.35 * np.sin(ph) + _lp(w, 0.9) * (t / dur) * 0.8) * (t / dur) ** 2
    if kind == "hit":
        f = 55 * np.exp(-t * 3); ph = 2 * np.pi * np.cumsum(f) / SR
        return (np.sin(ph) * np.exp(-t * 2.2) + _lp(w, 0.6) * np.exp(-t * 25) * 0.6)
    if kind == "chime":
        out = np.zeros(n)
        for k, (f, d) in enumerate([(880, 1.8), (1318.5, 1.4), (1760, 1.0), (2637, 0.6)]):
            out += np.sin(2 * np.pi * f * t) * np.exp(-t / d) / (k + 1)
        return out * _env(n, 0.002, 0.2)
    if kind == "heartbeat":
        out = np.zeros(n)
        for beat in np.arange(0.2, dur, 0.95):
            for off, amp in [(0, 1.0), (0.28, 0.7)]:
                tt = t - beat - off; m = tt >= 0
                out[m] += amp * np.sin(2 * np.pi * 48 * tt[m]) * np.exp(-tt[m] * 18)
        return out
    if kind == "drone":
        out = sum(np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.07 * (i + 1) * t)) / (i + 1)
                  for i, f in enumerate([55, 82.4, 110.3, 164.4]))
        return (out * 0.5 + _lp(w, 0.995) * 1.5) * _env(n, 2, 2)
    if kind == "clock":
        out = np.zeros(n)
        for k, beat in enumerate(np.arange(0.1, dur, 1.0)):
            tt = t - beat; m = tt >= 0
            out[m] += np.sin(2 * np.pi * (2400 if k % 2 else 2000) * tt[m]) * np.exp(-tt[m] * 120)
        return out
    if kind == "footstep":  # one gritty heel-toe step on stone (~0.25 s); --dur ignored beyond 0.4 s
        n = int(0.4 * SR); t = np.arange(n) / SR; w = rng.standard_normal(n)
        heel = np.exp(-t * 60) * (_lp(w, 0.5) * 0.8 + np.sin(2 * np.pi * 90 * t) * 0.6)
        toe = np.zeros(n); k = int(0.09 * SR); toe[k:] = np.exp(-t[:n - k] * 80) * _lp(w[:n - k], 0.3) * 0.5
        grit = _lp(w, 0.1) * np.exp(-t * 25) * 0.15
        return heel + toe + grit
    if kind == "flicker":  # fluorescent/filament buzz with dropouts
        hum = np.sin(2 * np.pi * 100 * t) * 0.3 + np.sin(2 * np.pi * 200 * t) * 0.15 + _lp(w, 0.7) * 0.2
        gate = (np.sin(2 * np.pi * 7.3 * t) + np.sin(2 * np.pi * 2.1 * t + 1) > -0.4).astype(float)
        return hum * _lp(gate, 0.98)
    raise SystemExit(f"unknown kind {kind}")

def write(path, x, peak_db=-3.0):
    x = x / (np.max(np.abs(x)) + 1e-9) * 10 ** (peak_db / 20)
    st = np.stack([x, x], 1)
    with wave.open(path, "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((st * 32767).astype("<i2").tobytes())

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("kind"); ap.add_argument("out")
    ap.add_argument("--dur", type=float, default=4.0); ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    write(a.out, gen(a.kind, a.dur, np.random.default_rng(a.seed)))
