"""Facial performance for MPFB characters built with build_human.py ("expressions" on).
Expressions are mixes of the 34 MPFB expression units (shape keys "x-..."), plus gaze on eye.L/eye.R bones.
Usage: from expressions import set_expression, key_expression, gaze, blink
"""
import bpy, math
from mathutils import Euler

def _sym(d):  # expand "eyebrows-*-up" to left and right
    out = {}
    for k, v in d.items():
        if "*" in k: out[k.replace("*", "left")] = v; out[k.replace("*", "right")] = v
        else: out[k] = v
    return out

EXPR = {  # tuned 2026-12-02 after the first close-up test (fear/worry/curiosity read too weakly)
 "neutral": {},
 "surprise": _sym({"eyebrows-*-up": 1.0, "eye-*-opened-up": 1.0, "mouth-open": 0.5, "mouth-parling": 0.3}),
 "fear": _sym({"eyebrows-*-inner-up": 1.3, "eyebrows-*-up": 0.5, "eye-*-opened-up": 1.0, "mouth-retraction": 0.9,
               "mouth-open": 0.3, "mouth-depression-retraction": 0.4, "neck-platysma": 1.0}),
 "worry": _sym({"eyebrows-*-inner-up": 1.2, "eyebrows-*-down": 0.35, "mouth-depression": 0.8, "mouth-compression": 0.5,
                "eye-*-slit": 0.1}),
 "joy": _sym({"mouth-corner-puller": 1.1, "eye-*-slit": 0.55, "mouth-upward-retraction": 0.25, "nose-compression": 0.2,
              "mouth-open": 0.1}),
 "curiosity": {"eyebrows-left-up": 1.1, "eyebrows-left-extern-up": 0.5, "eyebrows-right-down": 0.3, "eye-right-slit": 0.35,
               "eye-left-opened-up": 0.3, "mouth-pursing": 0.35, "mouth-corner-puller": 0.15},
}

def _keys(body): return body.data.shape_keys.key_blocks

def set_expression(body, name, amount=1.0):
    kb = _keys(body); target = EXPR[name]
    for k in kb:
        if k.name.startswith("x-"): k.slider_max = 1.5
        if k.name.startswith("x-"):
            k.value = target.get(k.name[2:], 0.0) * amount

def key_expression(body, name, frame, amount=1.0):
    set_expression(body, name, amount)
    for k in _keys(body):
        if k.name.startswith("x-"): k.keyframe_insert("value", frame=frame)

def gaze(rig, yaw_deg, pitch_deg, frame=None):
    """Turn both eyes (degrees; yaw + = character's left). Eyes lead head turns by 2-4 frames."""
    for side in ("L", "R"):
        b = rig.pose.bones[f"eye.{side}"]; b.rotation_mode = "XYZ"
        b.rotation_euler = Euler((math.radians(pitch_deg), 0, math.radians(yaw_deg)))
        if frame is not None: b.keyframe_insert("rotation_euler", frame=frame)

def blink(body, frame, length=5):
    """Natural blink: fast close (2 f), short hold, slower open."""
    kb = _keys(body)
    for side in ("left", "right"):
        k = kb.get(f"x-eye-{side}-closure")
        if not k: continue
        for f, v in ((frame, k.value), (frame + 2, 1.0), (frame + 3, 1.0), (frame + length, 0.0)):
            k.value = v; k.keyframe_insert("value", frame=f)
