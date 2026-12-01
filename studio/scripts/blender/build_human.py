"""Build a rigged, dressed human with MPFB 2 (MakeHuman for Blender) from a JSON spec, save as .blend.

Pipeline A asset step. MPFB code is GPL-3 (used as a tool, not shipped); the MakeHuman system assets
(base mesh, skins, hair, clothes, eyes) are CC0. Requires: MPFB extension installed and the
makehuman_system_assets_cc0 pack extracted in MPFB's user data dir (scripts/setup_studio.sh --3d).

Usage: blender -b -P build_human.py -- spec.json out.blend
spec.json example (studio/library/characters/<id>/build.json):
{"macro": {"gender": 1.0, "age": 0.5, "muscle": 0.5, "weight": 0.5, "height": 0.55,
           "proportions": 0.6, "cupsize": 0.5, "firmness": 0.5, "race": {"african": 0.1, "asian": 0.2, "caucasian": 0.7}},
 "rig": "default", "skin": "skins/young_caucasian_male/young_caucasian_male.mhmat",
 "eyes": "eyes/materials/brown.mhmat",
 "assets": [["Eyebrows", "eyebrows/eyebrow001/eyebrow001.mhclo"], ["Eyelashes", "eyelashes/eyelashes01/eyelashes01.mhclo"],
            ["Hair", "hair/short02/short02.mhclo"], ["Clothes", "clothes/male_worksuit01/male_worksuit01.mhclo"],
            ["Clothes", "clothes/shoes02/shoes02.mhclo"]],
 "subdiv": 1}
"""
import bpy, json, os, sys
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.locationservice import LocationService

a = sys.argv[sys.argv.index("--") + 1:]
spec = json.load(open(a[0])); out = a[1]
data = LocationService.get_user_data()
P = lambda rel: os.path.join(data, rel)

bpy.ops.wm.read_factory_settings(use_empty=True)
basemesh = HumanService.create_human(macro_detail_dict=spec.get("macro"))
HumanService.add_builtin_rig(basemesh, spec.get("rig", "default"))
HumanService.set_character_skin(P(spec["skin"]), basemesh, skin_type=spec.get("skin_type", "ENHANCED_SSS"))
for kind, rel in [("Eyes", "eyes/high-poly/high-poly.mhclo")] + spec.get("assets", []):
    f = P(rel)
    if os.path.exists(f):
        mt = "PROCEDURAL_EYES" if kind == "Eyes" else "MAKESKIN"
        HumanService.add_mhclo_asset(f, basemesh, asset_type=kind, subdiv_levels=spec.get("subdiv", 1), material_type=mt)
    else:
        print("MISSING asset", rel)
bpy.ops.wm.save_as_mainfile(filepath=out)
print("SAVED", out, "objects:", [o.name for o in bpy.data.objects])
