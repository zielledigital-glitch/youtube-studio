"""Reusable story set: service alley behind a closed laundry at night (CC0 Poly Haven assets + modelled parts).
Every element has a job: back door + deliveries = a workplace; pipes, cables and a sagging wire = depth
layers and foreground; puddles = wet night and reflections of the practicals; the far caged lamp = the
story object ("the far lamp is on"). Style differences (dressing, light, atmosphere) live in light_rig().

Usage: from alley_set import build_set, light_rig;  build_set(style); light_rig(style)
"""
import bpy, math, random
PH = "/opt/studio-tools/polyhaven"

def _pbr(name, tex, scale, tint=None, rough_mult=1.0, bump=0.03):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; bsdf = nt.nodes["Principled BSDF"]
    uv = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = scale
    nt.links.new(uv.outputs["UV"], mp.inputs["Vector"])
    def img(f, nc=False):
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f"{PH}/texture/{tex}/{f}", check_existing=True)
        if nc: t.image.colorspace_settings.name = "Non-Color"
        nt.links.new(mp.outputs["Vector"], t.inputs["Vector"]); return t
    col = img("Diffuse.jpg").outputs[0]
    if tint:
        mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 1
        nt.links.new(col, mx.inputs["A"]); mx.inputs["B"].default_value = (*tint, 1); col = mx.outputs["Result"]
    nt.links.new(col, bsdf.inputs["Base Color"])
    r = img("Rough.jpg", True).outputs[0]
    if rough_mult != 1.0:
        mm = nt.nodes.new("ShaderNodeMath"); mm.operation = "MULTIPLY"; mm.inputs[1].default_value = rough_mult; nt.links.new(r, mm.inputs[0]); r = mm.outputs[0]
    nt.links.new(r, bsdf.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(img("nor_gl.jpg", True).outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], bsdf.inputs["Normal"])
    d = nt.nodes.new("ShaderNodeDisplacement"); d.inputs["Scale"].default_value = bump
    nt.links.new(img("Displacement.jpg", True).outputs[0], d.inputs["Height"]); nt.links.new(d.outputs[0], nt.nodes["Material Output"].inputs["Displacement"])
    return m

def _mat(name, rgb, rough=0.5, metal=0.0, emit=None, strength=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = strength
    # break uniform roughness with noise (no flat CG surfaces)
    nt = m.node_tree; n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 18
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = rough * 0.7; mr.inputs["To Max"].default_value = min(1, rough * 1.3)
    nt.links.new(n.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], b.inputs["Roughness"])
    return m

def _box(name, loc, size, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = [s / 2 for s in size]
    bpy.ops.object.transform_apply(scale=True); bv = o.modifiers.new("bevel", "BEVEL"); bv.width = 0.01; bv.segments = 2
    o.data.materials.append(mat); return o

def _pipe(name, a, b, r, mat):
    import mathutils
    A, B = mathutils.Vector(a), mathutils.Vector(b); d = B - A
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=r, depth=d.length, location=(A + B) / 2)
    o = bpy.context.object; o.name = name; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o.data.materials.append(mat)
    bpy.ops.object.shade_smooth(); return o

def _prop(id_, loc, rot=0, s=1.0):
    bpy.ops.import_scene.gltf(filepath=f"{PH}/model/{id_}/{id_}_1k.gltf")
    roots = [o for o in bpy.context.selected_objects if o.parent is None]
    for o in roots: o.location = loc; o.rotation_euler[2] = math.radians(rot); o.scale = (s, s, s)
    return roots

def build_set(style):
    tint = {"A": None, "B": (1.05, 0.92, 0.78), "C": (0.72, 0.72, 0.75)}[style]
    wet = {"A": 0.85, "B": 1.0, "C": 0.6}[style]  # roughness multiplier: lower = wetter
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 6, 0)); g = bpy.context.object; g.name = "ground"; g.scale = (4.6, 26, 1)
    g.data.materials.append(_pbr("ground", "cobblestone_floor_001", (4.6, 26, 1), tint, wet))
    for x, rz in ((-2.3, 90), (2.3, -90)):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(x, 6, 4.5), rotation=(math.radians(90), 0, math.radians(rz))); w = bpy.context.object
        w.scale = (26, 9, 1); w.data.materials.append(_pbr("brick", "brick_wall_001", (9, 3.2, 1), tint))
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 17.5, 4.5), rotation=(math.radians(90), 0, 0)); fw = bpy.context.object
    fw.scale = (4.6, 9, 1); fw.data.materials.append(_pbr("brick_far", "brick_wall_001", (1.8, 3.2, 1), tint))
    # the building across the street closes the reverse angle (no empty sky behind close-ups)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -6.5, 4.5), rotation=(math.radians(90), 0, 0)); fa = bpy.context.object
    fa.scale = (14, 9, 1); fa.data.materials.append(_pbr("facade", "brick_wall_001", (5, 3.2, 1), tint))
    for wx in (-3.2, 0.4, 3.6):
        _box(f"window_{wx}", (wx, -6.45, 3.4), (1.1, 0.05, 1.5), _mat("window", (0.05, 0.05, 0.05), 0.15, 0.0,
             emit=(1.0, 0.8, 0.55) if wx == 0.4 else None, strength=2.5 if wx == 0.4 else 0))
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -4.5, 0.001)); st = bpy.context.object; st.scale = (14, 5, 1)
    st.data.materials.append(_pbr("street", "cobblestone_floor_001", (14, 5, 1), tint, wet))
    paint = {"A": (0.16, 0.24, 0.22), "B": (0.10, 0.42, 0.40), "C": (0.14, 0.15, 0.14)}[style]
    door_m = _mat("door_paint", paint, 0.55, 0.3); frame_m = _mat("frame", (0.05, 0.05, 0.05), 0.45, 0.8)
    metal = _mat("pipe_metal", (0.32, 0.3, 0.28), 0.42, 0.9); rust = _mat("rust", (0.25, 0.12, 0.06), 0.8, 0.2)
    # back door of the laundry (left wall), frame, step, kick plate
    _box("door", (-2.27, 7.2, 1.05), (0.06, 1.0, 2.1), door_m); _box("door_frame", (-2.28, 7.2, 1.08), (0.04, 1.2, 2.25), frame_m)
    _box("step", (-2.05, 7.2, 0.08), (0.5, 1.4, 0.16), _mat("concrete", (0.35, 0.34, 0.32), 0.85))
    _box("kick", (-2.24, 7.2, 0.15), (0.01, 0.98, 0.25), metal)
    # pipe run and downpipe for depth lines; a sagging cable across the alley (foreground layer)
    _pipe("pipe_run", (-2.2, -2, 3.3), (-2.2, 17, 3.3), 0.06, metal); _pipe("pipe_run2", (-2.18, -2, 3.0), (-2.18, 17, 3.0), 0.035, rust)
    _pipe("downpipe", (2.22, 9.0, 0.1), (2.22, 9.0, 7.5), 0.07, metal)
    import bmesh
    cv = bpy.data.curves.new("cable", "CURVE"); cv.dimensions = "3D"; cv.bevel_depth = 0.012; sp = cv.splines.new("BEZIER"); sp.bezier_points.add(2)
    for p, co in zip(sp.bezier_points, [(-2.3, 2.2, 4.6), (0, 2.4, 3.8), (2.3, 2.6, 4.7)]): p.co = co; p.handle_left_type = p.handle_right_type = "AUTO"
    c = bpy.data.objects.new("cable", cv); bpy.context.collection.objects.link(c); c.data.materials.append(frame_m)
    # puddles: shallow reflective patches where water collects along the gutter line
    random.seed(4); water = _mat("puddle", (0.02, 0.02, 0.025), 0.04, 0.0)
    for i, (x, y, sx, sy) in enumerate([(0.5, 4.2, 1.1, 0.7), (-0.9, 9.5, 0.8, 1.4), (0.8, 12.8, 1.2, 0.9)]):
        bpy.ops.mesh.primitive_circle_add(vertices=24, radius=1, fill_type="NGON", location=(x, y, 0.012)); pd = bpy.context.object
        pd.scale = (sx, sy, 1); pd.data.materials.append(water)
        for v in pd.data.vertices[:-1] if len(pd.data.vertices) > 24 else pd.data.vertices: v.co.x *= random.uniform(0.75, 1.1); v.co.y *= random.uniform(0.75, 1.1)
    # deliveries waiting at the door, cleaning sign, rubbish: the alley is used
    _prop("cardboard_box_01", (-1.7, 8.3, 0), 12, 1.3); _prop("cardboard_box_01", (-1.75, 8.35, 0.45), -8, 1.1)
    _prop("Barrel_01", (1.85, 10.6, 0), 20); _prop("Barrel_01", (1.75, 11.4, 0), 75)
    _prop("exterior_aircon_unit", (2.05, 6.0, 2.2), -90); _prop("WetFloorSign_01", (-1.45, 6.3, 0), 30); _prop("can_rusted", (0.9, 2.6, 0), 0)
    _prop("industrial_caged_sconce", (-2.25, 7.2, 2.45), -90)   # light above the back door
    _prop("caged_hanging_light", (0, 16.9, 3.2), 0)             # THE far lamp (story object)

def light_rig(style):
    sc = bpy.context.scene
    w = bpy.data.worlds.new("night"); sc.world = w; w.use_nodes = True; nt = w.node_tree
    env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(f"{PH}/hdri/moonless_golf/moonless_golf.hdr")
    nt.links.new(env.outputs[0], nt.nodes["Background"].inputs[0])
    nt.nodes["Background"].inputs[1].default_value = {"A": 0.35, "B": 0.6, "C": 0.15}[style]
    lp = nt.nodes.new("ShaderNodeLightPath"); sky = nt.nodes.new("ShaderNodeBackground")
    sky.inputs[0].default_value = {"A": (0.01, 0.018, 0.04, 1), "B": (0.03, 0.06, 0.11, 1), "C": (0.004, 0.005, 0.008, 1)}[style]
    mix = nt.nodes.new("ShaderNodeMixShader"); nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(nt.nodes["Background"].outputs[0], mix.inputs[1]); nt.links.new(sky.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], nt.nodes["World Output"].inputs[0])
    def L(kind, loc, energy, color, size=0.2, rot=(0, 0, 0), spot=None, name=None):
        bpy.ops.object.light_add(type=kind, location=loc, rotation=rot); l = bpy.context.object; l.data.energy = energy; l.data.color = color
        if name: l.name = name
        if kind == "AREA": l.data.size = size
        elif kind in ("POINT", "SPOT"): l.data.shadow_soft_size = size
        if spot: l.data.spot_size = math.radians(spot); l.data.spot_blend = 0.6
        return l
    warm, sodium, cold, teal = (1.0, 0.74, 0.48), (1.0, 0.62, 0.30), (0.62, 0.72, 1.0), (0.45, 0.85, 0.9)
    k = {"A": 1.0, "B": 1.6, "C": 0.8}[style]
    L("POINT", (0, 16.9, 2.95), 260 * k, sodium if style == "C" else warm, 0.06, name="far_lamp")        # story lamp: ON
    L("POINT", (-2.0, 7.2, 2.35), 110 * k, warm, 0.05, name="door_sconce")
    L("AREA", (0, -3.5, 6.5), {"A": 220, "B": 420, "C": 90}[style], teal if style == "B" else cold, 6, rot=(math.radians(40), 0, 0), name="sky_fill")
    if style == "B":  # narrative look: brighter, warm-vs-teal colour contrast, soft big sources, readable shapes
        L("AREA", (2.2, 1.0, 3.0), 260, warm, 3.0, rot=(math.radians(60), 0, math.radians(60)), name="bounce_key")
        L("AREA", (-2.0, 12.0, 4.0), 300, teal, 4.0, rot=(math.radians(70), 0, math.radians(200)), name="teal_rim")
    if style in ("A", "C"):
        vol = bpy.data.materials.new("haze"); vol.use_nodes = True; vt = vol.node_tree; vt.nodes.remove(vt.nodes["Principled BSDF"])
        pv = vt.nodes.new("ShaderNodeVolumePrincipled"); pv.inputs["Density"].default_value = 0.006 if style == "A" else 0.02
        vt.links.new(pv.outputs[0], vt.nodes["Material Output"].inputs["Volume"])
        bpy.ops.mesh.primitive_cube_add(location=(0, 7, 3.5)); v = bpy.context.object; v.name = "haze"; v.scale = (2.28, 11, 3.5); v.data.materials.append(vol)
        v.visible_shadow = False
