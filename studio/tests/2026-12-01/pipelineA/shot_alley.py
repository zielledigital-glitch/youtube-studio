"""Pipeline A test (tests A, C, D, F): MPFB character + CMU walk + CC0 alley set, 4 shots, 30 fps.
Neutral original content: a worker walks into an alley at night, stops, looks around, notices a light
flicker at the far end. No violence.

Usage: blender -b work_test_walker.blend -P shot_alley.py -- <out_dir> <mode: stills|anim> [samples] [res%]
"""
import bpy, math, os, sys
from mathutils import Quaternion, Vector
sys.path.insert(0, "/home/user/youtube-studio/studio/scripts/blender")
from retarget_cmu import retarget
a = sys.argv[sys.argv.index("--") + 1:]
out, mode = a[0], a[1]; samples = int(a[2]) if len(a) > 2 else 16; pct = int(a[3]) if len(a) > 3 else 100
PH = "/opt/studio-tools/polyhaven"
sc = bpy.context.scene; sc.render.fps = 30
rig = bpy.data.objects["Human.rig"]; rig.location = (0, 4.6, 0)

# --- performance: mocap walk (frames 1-79), then hold + look-around + reaction (80-160)
n = retarget(rig, "/opt/studio-tools/mocap/07_01.fbx", start=1, skip=("neck01", "head"))
pb = rig.pose.bones
def key_rot(bone, f, axis, deg):
    b = pb[bone]; sc.frame_set(f)
    base = b.rotation_quaternion.copy()
    b.rotation_quaternion = base @ Quaternion(axis, math.radians(deg)); b.keyframe_insert("rotation_quaternion", frame=f)
# settle: hold the last walk pose through the end, then layer head/neck/spine motion on top
for bone in ("neck01", "head", "spine03"):
    sc.frame_set(n); pb[bone].keyframe_insert("rotation_quaternion", frame=160)
for f, yaw, pitch in [(1, 0, 0), (86, 0, 0), (98, -38, -4), (108, -38, -4), (120, 30, 2), (128, 30, 2), (136, 0, 6), (160, 0, 6)]:
    for bone, w in (("neck01", 0.45), ("head", 0.55)):
        sc.frame_set(f); b = pb[bone]
        q = Quaternion((0, 0, 1), 0)
        b.rotation_quaternion = b.rotation_quaternion @ Quaternion((0, 1, 0), math.radians(yaw * w)) @ Quaternion((1, 0, 0), math.radians(pitch * w))
        b.keyframe_insert("rotation_quaternion", frame=f)
# reaction at 136: small lean back of the chest (surprise), held
for f, deg in [(132, 0), (140, -7), (160, -6)]:
    sc.frame_set(f); b = pb["spine03"]; b.rotation_quaternion = b.rotation_quaternion @ Quaternion((1, 0, 0), math.radians(deg))
    b.keyframe_insert("rotation_quaternion", frame=f)

# --- set: alley with PBR brick walls and cobblestone ground (Poly Haven CC0)
def pbr(name, tex, scale):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; bsdf = nt.nodes["Principled BSDF"]
    uv = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = scale
    nt.links.new(uv.outputs["UV"], mp.inputs["Vector"])
    def img(file, non_color=False):
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f"{PH}/texture/{tex}/{file}")
        if non_color: t.image.colorspace_settings.name = "Non-Color"
        nt.links.new(mp.outputs["Vector"], t.inputs["Vector"]); return t
    nt.links.new(img("Diffuse.jpg").outputs[0], bsdf.inputs["Base Color"])
    nt.links.new(img("Rough.jpg", True).outputs[0], bsdf.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(img("nor_gl.jpg", True).outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], bsdf.inputs["Normal"])
    bump = nt.nodes.new("ShaderNodeDisplacement"); bump.inputs["Scale"].default_value = 0.03
    nt.links.new(img("Displacement.jpg", True).outputs[0], bump.inputs["Height"]); nt.links.new(bump.outputs[0], nt.nodes["Material Output"].inputs["Displacement"])
    return m
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 4, 0)); g = bpy.context.object; g.scale = (4.6, 24, 1)
g.data.materials.append(pbr("ground", "cobblestone_floor_001", (4.6, 24, 1)))
for x, rz in ((-2.3, math.radians(90)), (2.3, math.radians(-90))):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, 4, 2.5), rotation=(math.radians(90), 0, rz)); w = bpy.context.object
    w.scale = (24, 9, 1); w.location.z = 4.5; w.data.materials.append(pbr("brick", "brick_wall_001", (8, 3.6, 1)))
# far wall closes the alley so the background is never empty
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 15.5, 2.5), rotation=(math.radians(90), 0, 0)); fw = bpy.context.object
fw.scale = (4.6, 5, 1); fw.data.materials.append(pbr("brick_far", "brick_wall_001", (2, 2, 1)))
def prop(id_, loc, rot=0, s=1.0):
    bpy.ops.import_scene.gltf(filepath=f"{PH}/model/{id_}/{id_}_1k.gltf")
    for o in bpy.context.selected_objects:
        if o.parent is None: o.location = loc; o.rotation_euler[2] = math.radians(rot); o.scale = (s, s, s)
prop("Barrel_01", (-1.85, 7.5, 0), 20); prop("Barrel_01", (-1.75, 8.3, 0), 70)
prop("cardboard_box_01", (1.8, 6.2, 0), 15, 1.3); prop("cardboard_box_01", (1.75, 6.25, 0.45), -10, 1.1)
prop("exterior_aircon_unit", (2.05, 10.5, 1.6), -90); prop("can_rusted", (0.7, 2.2, 0), 0)
prop("WetFloorSign_01", (-1.3, 3.4, 0), 35)
prop("industrial_caged_sconce", (-2.25, 12.5, 2.6), -90)

# --- light: cold night HDRI, warm practical near camera side, flickering practical at the far end
w = bpy.data.worlds.new("night"); sc.world = w; w.use_nodes = True; nt = w.node_tree
env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(f"{PH}/hdri/moonless_golf/moonless_golf.hdr")
nt.links.new(env.outputs[0], nt.nodes["Background"].inputs[0]); nt.nodes["Background"].inputs[1].default_value = 0.35
# camera rays see a deep night sky; everything else is lit by the HDRI
lp = nt.nodes.new("ShaderNodeLightPath"); sky = nt.nodes.new("ShaderNodeBackground"); sky.inputs[0].default_value = (0.006, 0.009, 0.02, 1)
mix = nt.nodes.new("ShaderNodeMixShader"); nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
nt.links.new(nt.nodes["Background"].outputs[0], mix.inputs[1]); nt.links.new(sky.outputs[0], mix.inputs[2])
nt.links.new(mix.outputs[0], nt.nodes["World Output"].inputs[0])
def light(kind, loc, energy, color, size=0.3, rot=(0, 0, 0)):
    bpy.ops.object.light_add(type=kind, location=loc, rotation=rot); l = bpy.context.object
    l.data.energy = energy; l.data.color = color
    if kind in ("POINT", "SPOT"): l.data.shadow_soft_size = size
    return l
light("AREA", (0, -2.0, 5.5), 260, (0.55, 0.65, 1.0), rot=(math.radians(35), 0, 0)).data.size = 4  # moon fill from above the alley mouth
key = light("SPOT", (-1.9, 1.2, 3.0), 900, (1.0, 0.72, 0.45), 0.25, rot=(math.radians(55), 0, math.radians(-40))); key.data.spot_size = math.radians(70)
far = light("POINT", (-2.0, 12.5, 2.55), 180, (1.0, 0.8, 0.55), 0.1)
for f, e in [(1, 180), (138, 180), (140, 10), (142, 200), (145, 5), (149, 160), (152, 0), (160, 0)]:
    far.data.energy = e; far.data.keyframe_insert("energy", frame=f)

# --- cameras (one per shot), switched with markers
def cam(name, lens, f_dof=None):
    bpy.ops.object.camera_add(); c = bpy.context.object; c.name = name; c.data.lens = lens
    if f_dof: c.data.dof.use_dof = True; c.data.dof.aperture_fstop = f_dof
    return c
head = lambda f: (sc.frame_set(f), rig.matrix_world @ pb["head"].head)[1]
S1 = cam("S1_wide", 24, 5.6); S1.location = (0.9, -1.6, 0.55); S1.rotation_euler = (math.radians(86), 0, math.radians(8))
S1.data.dof.focus_object = rig; S1.data.dof.focus_subtarget = "spine03"
S2 = cam("S2_medium_track", 40, 2.8); S2.data.dof.focus_object = rig; S2.data.dof.focus_subtarget = "head"
for f in (56, 86):
    h = head(f); S2.location = (h.x + 0.35, h.y - 2.4, h.z - 0.15); S2.rotation_euler = (math.radians(90), 0, math.radians(8)); S2.keyframe_insert("location", frame=f); S2.keyframe_insert("rotation_euler", frame=f)
S3 = cam("S3_closeup", 85, 2.0); S3.data.dof.focus_object = rig; S3.data.dof.focus_subtarget = "head"
for f, d in ((86, 1.55), (134, 1.25)):
    h = head(f); S3.location = (h.x + 0.25, h.y - d, h.z + 0.02); S3.rotation_euler = (math.radians(90), 0, math.radians(9)); S3.keyframe_insert("location", frame=f)
S4 = cam("S4_ots_reverse", 35, 4.0); h = head(134); S4.location = (h.x + 0.45, h.y - 0.6, h.z + 0.08)
tgt = bpy.data.objects.new("look", None); sc.collection.objects.link(tgt); tgt.location = (-2.0, 12.5, 2.2)
tc = S4.constraints.new("TRACK_TO"); tc.target = tgt; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
S4.data.dof.focus_object = tgt
SHOTS = [("S1", S1, 1, 56), ("S2", S2, 56, 86), ("S3", S3, 86, 136), ("S4", S4, 136, 160)]
for name, c, f0, f1 in SHOTS:
    mk = sc.timeline_markers.new(name, frame=f0); mk.camera = c

# --- render settings: Cycles CPU, denoise, AgX, limited bounces
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = samples; sc.cycles.use_denoising = True
sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.03
sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 3; sc.cycles.glossy_bounces = 3; sc.cycles.transmission_bounces = 4
sc.render.use_persistent_data = True
if os.environ.get("FAST_GI") == "1":
    sc.cycles.use_fast_gi = True; sc.cycles.ao_bounces_render = 1; sc.cycles.adaptive_threshold = 0.05
    sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1920, 1080, pct
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
os.makedirs(out, exist_ok=True)
if mode == "stills":
    for name, c, f0, f1 in SHOTS:
        sc.frame_set((f0 + f1) // 2); sc.camera = c; sc.render.filepath = f"{out}/still_{name}.png"; bpy.ops.render.render(write_still=True)
else:
    sc.frame_start, sc.frame_end = 1, 160
    sc.render.image_settings.file_format = "PNG"; sc.render.filepath = f"{out}/f_"
    bpy.ops.render.render(animation=True)
bpy.ops.wm.save_as_mainfile(filepath=f"{out}/shot_alley.blend")
