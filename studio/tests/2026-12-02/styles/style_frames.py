"""Representative frames for the three 3D styles (same character design, same set, same moment).
Moment: the worker has walked into the alley with a lantern, stopped, and notices the far lamp is ON.
Frames: HERO (over-the-shoulder toward the lit far lamp) and CU (face reacting, lit by the far lamp).
Optional: EXPR sheet (6 expressions in the CU set-up).

Usage: blender -b <ash-style-X.blend> -P style_frames.py -- <A|B|C> <out_dir> <frames: hero,cu,expr> [pct=100] [samples]
"""
import bpy, math, os, sys
from mathutils import Vector, Quaternion
sys.path.insert(0, "/home/user/youtube-studio/studio/scripts/blender")
from retarget_cmu import retarget
from alley_set import build_set, light_rig
from expressions import set_expression, gaze, EXPR

a = sys.argv[sys.argv.index("--") + 1:]
style, out, which = a[0], a[1], a[2].split(","); pct = int(a[3]) if len(a) > 3 else 100
samples = int(a[4]) if len(a) > 4 else {"A": 40, "B": 28, "C": 48}[style]
os.makedirs(out, exist_ok=True)
sc = bpy.context.scene; sc.render.fps = 30
rig = bpy.data.objects["Human.rig"]; body = bpy.data.objects["Human"]; pb = rig.pose.bones

# --- performance: CMU walk toward the far lamp, settle at frame 64 (both feet planted), then act on top
rig.location = (0.15, 0.3, 0)   # mocap walks toward -Y in world space; the set is rotated to match
retarget(rig, "/opt/studio-tools/mocap/07_01.fbx", start=1, skip=("neck01", "head"))
F = 64; sc.frame_set(F)
def rot(bone, axis, deg):
    b = pb[bone]; b.rotation_mode = "QUATERNION"; b.rotation_quaternion = b.rotation_quaternion @ Quaternion(axis, math.radians(deg))
# noticing: chest rises and pulls back slightly (anticipation of a step back), head lifts toward the lamp
rot("spine03", (1, 0, 0), -5); rot("neck01", (1, 0, 0), -6); rot("head", (1, 0, 0), -4); rot("head", (0, 1, 0), 6)
# right arm: IK brings the hand beside the thigh, slightly forward, to carry the lantern (overrides the swing)
sh = rig.matrix_world @ pb["upperarm01.R"].head; hip = rig.matrix_world @ pb["upperleg01.R"].head
ik_t = bpy.data.objects.new("ik_hand_R", None); sc.collection.objects.link(ik_t); ik_t.location = (sh.x + (0.08 if sh.x > hip.x else -0.08), hip.y - 0.12, hip.z - 0.02)
ik_p = bpy.data.objects.new("ik_pole_R", None); sc.collection.objects.link(ik_p); ik_p.location = (sh.x, sh.y + 0.6, sh.z - 0.3)
ik = pb["lowerarm02.R"].constraints.new("IK"); ik.target = ik_t; ik.pole_target = ik_p; ik.chain_count = 4; ik.pole_angle = math.radians(-90)
bpy.context.view_layer.update()
# right hand grips the lantern: curl fingers 2-5 around the handle, thumb over
for f in (2, 3, 4, 5):
    for j, deg in ((1, 55), (2, 70), (3, 45)):
        n = f"finger{f}-{j}.R"
        if n in pb: rot(n, (1, 0, 0), deg)
for j, deg in ((2, 25), (3, 30)):
    if f"finger1-{j}.R" in pb: rot(f"finger1-{j}.R", (0, 0, 1), deg)
# left hand: relaxed, slightly curled (no dead flat fingers)
for f in (2, 3, 4, 5):
    for j, deg in ((1, 15), (2, 25), (3, 15)):
        n = f"finger{f}-{j}.L"
        if n in pb: rot(n, (1, 0, 0), deg)
bpy.context.view_layer.update()

# --- set and light (built along +Y, then turned 180 degrees so the walk heads toward the far lamp)
before = set(bpy.data.objects)
build_set(style); light_rig(style)
pivot = bpy.data.objects.new("set_pivot", None); sc.collection.objects.link(pivot)
for o in set(bpy.data.objects) - before:
    if o.parent is None and o is not pivot: o.parent = pivot
pivot.rotation_euler[2] = math.pi; bpy.context.view_layer.update()

# --- lantern in the right hand (CC0 prop), parented to the wrist so it stays in the grip
roots = []
bpy.ops.import_scene.gltf(filepath="/opt/studio-tools/polyhaven/model/Lantern_01/Lantern_01_1k.gltf")
parts = [o for o in bpy.context.selected_objects if o.parent is None]
lantern = bpy.data.objects.new("lantern", None); sc.collection.objects.link(lantern)
for o in parts: o.parent = lantern
lantern.scale = (0.75, 0.75, 0.75)
bpy.context.view_layer.update()
wr = pb["wrist.R"]; palm = rig.matrix_world @ ((wr.head + wr.tail) / 2 + (pb["finger3-1.R"].head - wr.head) * 0.9)
zs = [(lantern.matrix_world @ Vector(c)) for o in [lantern] + list(lantern.children_recursive) if o.type == "MESH" for c in o.bound_box]
top = max(v.z for v in zs); cx = sum(v.x for v in zs) / len(zs); cy = sum(v.y for v in zs) / len(zs)
lantern.location += Vector((palm.x - cx, palm.y - cy, palm.z - top + 0.02))
c = lantern.constraints.new("CHILD_OF"); c.target = rig; c.subtarget = "wrist.R"
bpy.context.view_layer.update(); c.inverse_matrix = (rig.matrix_world @ wr.matrix).inverted()
lamp_in = {"A": 25, "B": 35, "C": 60}[style]
bpy.ops.object.light_add(type="POINT", location=lantern.matrix_world.translation + Vector((0, 0, 0.16))); ll = bpy.context.object
ll.data.energy = lamp_in; ll.data.color = (1.0, 0.68, 0.38); ll.data.shadow_soft_size = 0.03; ll.name = "lantern_light"
lc = ll.constraints.new("CHILD_OF"); lc.target = rig; lc.subtarget = "wrist.R"; bpy.context.view_layer.update(); lc.inverse_matrix = (rig.matrix_world @ wr.matrix).inverted()

# --- cameras
head = rig.matrix_world @ pb["head"].head; chest = rig.matrix_world @ pb["spine03"].head
far = Vector((0, -16.9, 2.9))
def cam(name, lens, fstop, loc, aim, focus=None):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; c.name = name; c.data.lens = lens
    c.data.dof.use_dof = True; c.data.dof.aperture_fstop = fstop
    e = bpy.data.objects.new(name + "_aim", None); sc.collection.objects.link(e); e.location = aim
    t = c.constraints.new("TRACK_TO"); t.target = e; t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"
    c.data.dof.focus_distance = ((focus or aim) - Vector(loc)).length
    return c
# HERO: low over-the-shoulder, character on the right third, the lit lamp on the left third deep in the alley
hero = cam("HERO", 32, 4.0, (head.x + 0.95, head.y + 2.7, head.z - 0.2), Vector((head.x + 0.9, -12.0, head.z + 0.2)), head)
# CU: in front of the face, slightly off his eyeline, the far lamp behind the camera lights the face
face = head + Vector((0, -0.09, 0.03))   # head bone starts at the skull base; the face sits forward and up
cu = cam("CU", 85, 2.0, (face.x - 0.22, face.y - 1.45, face.z + 0.03), face)
# motivated key: the far lamp's light reaching his face, placed on the lamp's line and softened
bpy.ops.object.light_add(type="AREA", location=(face.x + 0.3, face.y - 3.5, face.z + 0.9)); kl = bpy.context.object; kl.name = "far_lamp_key"
kl.data.size = 1.6; kl.data.energy = {"A": 70, "B": 110, "C": 45}[style]; kl.data.color = (1.0, 0.68, 0.38) if style == "C" else (1.0, 0.78, 0.55)
ke = bpy.data.objects.new("key_aim", None); sc.collection.objects.link(ke); ke.location = face
kt = kl.constraints.new("TRACK_TO"); kt.target = ke; kt.track_axis = "TRACK_NEGATIVE_Z"; kt.up_axis = "UP_Y"
gaze(rig, 8, 6)

# --- render settings (quality first; measured times go to the report)
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = samples; sc.cycles.use_denoising = True
sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.02
sc.cycles.volume_bounces = 1; sc.cycles.volume_step_rate = 4 if style == "C" else 6
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1920, 1080, pct
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = {"A": "AgX - Medium High Contrast", "B": "AgX - Punchy", "C": "AgX - Base Contrast"}[style]
sc.view_settings.exposure = {"A": 0.3, "B": 0.8, "C": 0.2}[style]
hero_expr = {"A": "curiosity", "B": "surprise", "C": "fear"}[style]
import time
def shot(name, camobj, expr):
    set_expression(body, expr); sc.camera = camobj; sc.frame_set(F)
    t = time.time(); sc.render.filepath = f"{out}/{style}_{name}.png"; bpy.ops.render.render(write_still=True)
    print(f"TIME {style}_{name} {time.time() - t:.0f}s")
if "hero" in which: shot("hero", hero, hero_expr)
if "cu" in which: shot("cu", cu, hero_expr)
if "expr" in which:
    sc.render.resolution_x = sc.render.resolution_y = 1080
    for e in EXPR: shot(f"expr_{e}", cu, e)
bpy.ops.wm.save_as_mainfile(filepath=f"{out}/{style}_scene.blend")
