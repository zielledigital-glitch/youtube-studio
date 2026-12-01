"""Pipeline D test: the same alley shot (S2) re-rendered as graphic-novel 2.5D: every material replaced by
a 3-step toon ramp of its base colour, Freestyle ink outlines, flat hard light. Same character, set, frame.
Usage: blender -b /opt/studio-tools/renders/alley4/shot_alley.blend -P toon_still.py -- out.png [frame] [camera]
"""
import bpy, sys
a = sys.argv[sys.argv.index("--") + 1:]; out = a[0]; frame = int(a[1]) if len(a) > 1 else 71; cam = a[2] if len(a) > 2 else "S2_medium_track"
sc = bpy.context.scene; sc.frame_set(frame); sc.camera = bpy.data.objects[cam]
for m in bpy.data.materials:
    if not m.use_nodes: continue
    nt = m.node_tree; out_n = next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"), None)
    if not out_n: continue
    base = (0.6, 0.6, 0.6, 1)
    bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    img = None
    if bsdf:
        bc = bsdf.inputs["Base Color"]
        base = tuple(bc.default_value)
        if bc.is_linked: img = bc.links[0].from_node
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse"); s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation = "CONSTANT"
    el = ramp.color_ramp.elements; el[0].position = 0.0; el[0].color = (0.12, 0.12, 0.14, 1); el[1].position = 0.08; el[1].color = (0.55, 0.55, 0.55, 1)
    e3 = el.new(0.35); e3.color = (1, 1, 1, 1)
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"; mix.inputs["Factor"].default_value = 1.0
    nt.links.new(diff.outputs[0], s2r.inputs[0]); nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
    if img is not None: nt.links.new(img.outputs[0], mix.inputs["A"])
    else: mix.inputs["A"].default_value = base
    nt.links.new(ramp.outputs["Color"], mix.inputs["B"])
    emi = nt.nodes.new("ShaderNodeEmission"); nt.links.new(mix.outputs["Result"], emi.inputs["Color"])
    nt.links.new(emi.outputs[0], out_n.inputs["Surface"])
    for l in list(out_n.inputs["Displacement"].links): nt.links.remove(l)
sc.render.use_freestyle = True; sc.render.line_thickness_mode = "ABSOLUTE"; sc.render.line_thickness = 1.6
fs = sc.view_layers[0].freestyle_settings
ls = fs.linesets[0] if len(fs.linesets) else fs.linesets.new("ink")
if ls.linestyle is None: ls.linestyle = bpy.data.linestyles.new("ink")
ls.linestyle.color = (0.05, 0.04, 0.04)
sc.cycles.samples = 8; sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("WROTE", out)
