# Test T5/T6: 3D animation + camera move in Blender, headless. Neutral original content.
# Usage: blender -b -P scene.py -- <engine> <out_prefix> <frames> <width> <height> <samples>
import bpy, sys, math
a = sys.argv[sys.argv.index("--")+1:]
engine, out, frames, W, H, samples = a[0], a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mat(name, rgb, emit=0.0, rough=0.6):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    if emit: b.inputs["Emission Color"].default_value = (*rgb, 1); b.inputs["Emission Strength"].default_value = emit
    return m
def add(obj, m): obj.data.materials.append(m); return obj
bpy.ops.mesh.primitive_plane_add(size=600); add(bpy.context.object, mat("water", (0.03, 0.09, 0.14), rough=0.15))
bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=3.2, depth=1.2, location=(0, 0, 0.3)); add(bpy.context.object, mat("rock", (0.12, 0.11, 0.1)))
bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.7, radius2=0.45, depth=4, location=(0, 0, 2.9)); add(bpy.context.object, mat("tower", (0.85, 0.82, 0.75)))
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.5, depth=0.6, location=(0, 0, 5.2)); add(bpy.context.object, mat("lamp", (1.0, 0.75, 0.35), emit=25))
bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.65, depth=0.7, location=(0, 0, 5.85)); add(bpy.context.object, mat("roof", (0.55, 0.12, 0.1)))
for i, (x, y) in enumerate([(2.2, 1.2), (-2.0, -1.4), (1.6, -2.1)]):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.6 + 0.2 * i, location=(x, y, 0.8)); add(bpy.context.object, mat(f"r{i}", (0.1, 0.1, 0.09)))
bpy.ops.object.light_add(type="POINT", location=(0, 0, 5.2)); L = bpy.context.object; L.data.energy = 900; L.data.color = (1, 0.72, 0.4)
# Rotating beam: a spot light keyed around Z.
bpy.ops.object.light_add(type="SPOT", location=(0, 0, 5.2)); S = bpy.context.object; S.data.energy = 4000; S.data.spot_size = 0.35; S.data.color = (1, 0.85, 0.6)
S.rotation_euler = (math.radians(80), 0, 0); S.keyframe_insert("rotation_euler", frame=1)
S.rotation_euler = (math.radians(80), 0, math.radians(360)); S.keyframe_insert("rotation_euler", frame=frames)
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(70), 0, math.radians(200))); bpy.context.object.data.energy = 0.6; bpy.context.object.data.color = (0.5, 0.6, 1.0)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.02, 0.04, 0.08, 1)
# Camera: dolly-in + quarter orbit on an empty pivot, looking at the tower.
bpy.ops.object.empty_add(location=(0, 0, 3.2)); piv = bpy.context.object
bpy.ops.object.camera_add(location=(0, -22, 5)); cam = bpy.context.object; cam.parent = piv; sc.camera = cam; cam.data.lens = 35
t = cam.constraints.new("TRACK_TO"); t.target = piv; t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"
piv.rotation_euler = (0, 0, 0); piv.keyframe_insert("rotation_euler", frame=1); piv.rotation_euler = (0, 0, math.radians(35)); piv.keyframe_insert("rotation_euler", frame=frames)
cam.location = (0, -22, 5); cam.keyframe_insert("location", frame=1); cam.location = (0, -14, 3.5); cam.keyframe_insert("location", frame=frames)
sc.frame_start, sc.frame_end = 1, frames; sc.render.fps = 24
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100
sc.render.engine = engine
if engine == "CYCLES": sc.cycles.device = "CPU"; sc.cycles.samples = samples; sc.cycles.use_denoising = True
elif engine == "BLENDER_EEVEE": sc.eevee.taa_render_samples = samples
sc.render.image_settings.file_format = "PNG"; sc.render.filepath = out
bpy.ops.render.render(animation=True)
