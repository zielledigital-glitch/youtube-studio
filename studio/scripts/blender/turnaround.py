"""Render a character sheet turnaround (front, 3/4, profile, back) from a character .blend.

Usage: blender -b <character.blend> -P turnaround.py -- <out_prefix> <hdri.hdr> [samples=48] [w=720] [h=1280]
Lighting: HDRI for ambient + key (warm, 45 deg) + rim (cool, behind) area lights; 85 mm lens; neutral
grey floor with contact shadow. Cycles with denoise. Each view saved as <out_prefix>_<view>.png.
"""
import bpy, math, sys
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]
out, hdri = a[0], a[1]
samples = int(a[2]) if len(a) > 2 else 48; W = int(a[3]) if len(a) > 3 else 720; H = int(a[4]) if len(a) > 4 else 1280
sc = bpy.context.scene
body = next(o for o in bpy.data.objects if o.type == "MESH" and o.name == "Human")
zs = [(body.matrix_world @ Vector(c)).z for c in body.bound_box]; top = max(zs)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree
env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(hdri)
bg = nt.nodes["Background"]; bg.inputs["Strength"].default_value = 0.6; nt.links.new(env.outputs[0], bg.inputs[0])
bpy.ops.mesh.primitive_plane_add(size=40); fl = bpy.context.object
m = bpy.data.materials.new("floor"); m.use_nodes = True
m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.18, 0.18, 0.19, 1)
m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.55; fl.data.materials.append(m)
def area(name, loc, energy, color, size):
    bpy.ops.object.light_add(type="AREA", location=loc); l = bpy.context.object; l.name = name
    l.data.energy = energy; l.data.color = color; l.data.size = size
    t = l.constraints.new("TRACK_TO"); t.target = body; t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"
area("key", (-2.2, -2.6, top * 1.05), 450, (1.0, 0.92, 0.82), 1.6)
area("rim", (1.8, 2.4, top * 1.1), 380, (0.75, 0.85, 1.0), 1.0)
area("fill", (2.5, -2.0, top * 0.6), 90, (0.9, 0.95, 1.0), 2.5)
bpy.ops.object.empty_add(location=(0, 0, top * 0.55)); aim = bpy.context.object
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 85
tc = cam.constraints.new("TRACK_TO"); tc.target = aim; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = samples; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
dist = top * 4.2
for view, ang in [("front", 0), ("three_quarter", 35), ("profile", 90), ("back", 180)]:
    r = math.radians(ang); cam.location = (dist * math.sin(r), -dist * math.cos(r), top * 0.6)
    sc.render.filepath = f"{out}_{view}.png"; bpy.ops.render.render(write_still=True)
    print("WROTE", sc.render.filepath)
