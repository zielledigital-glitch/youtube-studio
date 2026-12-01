"""Print heel-strike times (seconds) of an animated MPFB rig, for footstep SFX sync.
Usage: blender -b shot.blend -P foot_contacts.py -- <rig name> <f0> <f1> [out.json]
A strike = a local minimum of ankle height in the lowest 20% of that foot's range, after it rose above 50%.
"""
import bpy, json, sys
a = sys.argv[sys.argv.index("--") + 1:]; rig = bpy.data.objects[a[0]]; f0, f1 = int(a[1]), int(a[2])
sc = bpy.context.scene; fps = sc.render.fps; hits = []
for side in ("L", "R"):
    zs = []
    for f in range(f0, f1 + 1):
        sc.frame_set(f); zs.append((f, (rig.matrix_world @ rig.pose.bones[f"foot.{side}"].head).z))
    lo = min(z for _, z in zs); hi = max(z for _, z in zs); low_t = lo + 0.2 * (hi - lo); up_t = lo + 0.5 * (hi - lo)
    up = False
    for i in range(1, len(zs) - 1):
        z = zs[i][1]
        if z > up_t: up = True
        if up and z < low_t and z <= zs[i - 1][1] and z <= zs[i + 1][1]:
            hits.append({"t": round((zs[i][0] - 1) / fps, 3), "foot": side}); up = False
hits.sort(key=lambda h: h["t"]); print("CONTACTS", json.dumps(hits))
if len(a) > 3: json.dump(hits, open(a[3], "w"))
