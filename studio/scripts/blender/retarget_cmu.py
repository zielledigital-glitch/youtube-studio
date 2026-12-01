"""Retarget a CMU mocap FBX (Poser-style bone names) onto an MPFB 'default' rig, then bake keys.

Method: world-space rotation delta per mapped bone, after aligning rest directions. For each frame, the source bone's rotation change
from its rest pose is applied to the target bone's rest orientation, so different rest poses (T vs A)
do not break the transfer. Root translation is scaled by the hip-height ratio, then ground-locked (lowest ankle at rest height). Unmapped in-between
bones (upperleg02, spine04 ...) keep their rest pose and simply follow their parents.

Usage (inside another script):  from retarget_cmu import retarget; retarget(rig_obj, "/path/07_01.fbx", start=1)
CMU data terms: may be used in commercial products; the data itself may not be resold. Credit mocap.cs.cmu.edu.
"""
import bpy
from mathutils import Matrix

MAP = [("hip", "root"), ("abdomen", "spine05"), ("chest", "spine03"), ("neck", "neck01"), ("head", "head"),
       ("lCollar", "clavicle.L"), ("lShldr", "upperarm01.L"), ("lForeArm", "lowerarm01.L"), ("lHand", "wrist.L"),
       ("rCollar", "clavicle.R"), ("rShldr", "upperarm01.R"), ("rForeArm", "lowerarm01.R"), ("rHand", "wrist.R"),
       ("lThigh", "upperleg01.L"), ("lShin", "lowerleg01.L"), ("lFoot", "foot.L"),
       ("rThigh", "upperleg01.R"), ("rShin", "lowerleg01.R"), ("rFoot", "foot.R")]

def _rot(m): return m.to_quaternion().to_matrix().to_4x4()

def retarget(tgt, fbx_path, start=1, frame_step=1, max_frames=None, skip=(), ground=True):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=fbx_path)
    src = next(o for o in set(bpy.data.objects) - before if o.type == "ARMATURE")
    act = src.animation_data.action
    f0, f1 = int(act.frame_range[0]), int(act.frame_range[1])
    if max_frames: f1 = min(f1, f0 + max_frames - 1)
    sc = bpy.context.scene
    order = [b.name for b in tgt.data.bones]  # parents before children
    pairs = sorted([p for p in MAP if p[1] in tgt.data.bones and p[0] in src.data.bones and p[1] not in skip], key=lambda p: order.index(p[1]))
    s_rest = {s: _rot(src.matrix_world @ src.data.bones[s].matrix_local) for s, _ in pairs}
    t_rest = {t: _rot(tgt.matrix_world @ tgt.data.bones[t].matrix_local) for _, t in pairs}
    # Rest poses differ (CMU T-pose vs MPFB A-pose): first rotate each target rest so its bone direction
    # matches the source rest direction, then apply the source's delta on top.
    for s_, t_ in pairs:
        if t_ == "root": continue
        ys = s_rest[s_].col[1].to_3d().normalized(); yt = t_rest[t_].col[1].to_3d().normalized()
        t_rest[t_] = yt.rotation_difference(ys).to_matrix().to_4x4() @ t_rest[t_]
    src_hip_rest = (src.matrix_world @ src.data.bones["hip"].matrix_local).to_translation()
    tgt_root_rest = (tgt.matrix_world @ tgt.data.bones["root"].matrix_local).to_translation()
    ratio = tgt_root_rest.z / max(src_hip_rest.z, 1e-6)
    ankle_rest = min((tgt.matrix_world @ tgt.data.bones[f"foot.{x}"].head_local).z for x in "LR") if "foot.L" in tgt.data.bones else 0
    for pb in tgt.pose.bones: pb.rotation_mode = "QUATERNION"
    out_f = start
    for f in range(f0, f1 + 1, frame_step):
        sc.frame_set(f)
        for s, t in pairs:
            ps = src.pose.bones[s]; pt = tgt.pose.bones[t]
            delta = _rot(src.matrix_world @ ps.matrix) @ s_rest[s].inverted()
            new_world = delta @ t_rest[t]
            cur = tgt.matrix_world @ pt.matrix
            m = Matrix.Translation(cur.to_translation()) @ new_world
            if t == "root":
                hip = (src.matrix_world @ ps.matrix).to_translation()
                pos = tgt_root_rest + (hip - src_hip_rest) * ratio
                m = Matrix.Translation(pos) @ new_world
            pt.matrix = tgt.matrix_world.inverted() @ m
            bpy.context.view_layer.update()
        if ground and "foot.L" in tgt.pose.bones:
            # Ground lock: CMU root height drifts; keep the lowest ankle at its rest height every frame
            # so the character never floats or sinks (critical defect found in the 2026-12-01 test).
            low = min((tgt.matrix_world @ tgt.pose.bones[f"foot.{x}"].head).z for x in "LR")
            root = tgt.pose.bones["root"]; m = tgt.matrix_world @ root.matrix
            m.translation.z += ankle_rest - low; root.matrix = tgt.matrix_world.inverted() @ m
            bpy.context.view_layer.update()
        for s, t in pairs:
            pt = tgt.pose.bones[t]
            pt.keyframe_insert("rotation_quaternion", frame=out_f)
            if t == "root": pt.keyframe_insert("location", frame=out_f)
        out_f += 1
    bpy.data.objects.remove(src, do_unlink=True)
    return out_f - start  # frames written
