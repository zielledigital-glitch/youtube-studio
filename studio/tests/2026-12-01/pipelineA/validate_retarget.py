import bpy, sys, math
sys.path.insert(0, "/home/user/youtube-studio/studio/scripts/blender")
from retarget_cmu import retarget
rig = bpy.data.objects["Human.rig"]
n = retarget(rig, "/opt/studio-tools/mocap/07_01.fbx", start=1)
print("FRAMES", n, "root z at 1:", rig.pose.bones["root"].location[:])
sc = bpy.context.scene
bpy.ops.object.camera_add(location=(9, 0, 1.0), rotation=(math.radians(90), 0, math.radians(90))); sc.camera = bpy.context.object; sc.camera.data.lens = 28
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
sc.render.engine = "CYCLES"; sc.cycles.samples = 6; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 480, 270
for f in [1, 20, 40, 60]:
    sc.frame_set(f); sc.render.filepath = f"/tmp/claude-0/-home-user-youtube-studio/a2414be0-ee75-5169-ac6d-cf368fc7224d/scratchpad/rt_{f:03d}.png"; bpy.ops.render.render(write_still=True)
