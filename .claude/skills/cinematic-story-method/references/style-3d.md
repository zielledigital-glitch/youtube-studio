# Style formulas for stylised-real 3D (ours; the reference skill's style-3d.md was not provided)

A style formula is a fixed block of text + render settings. It is copied byte-identical into every
prompt (generative) and every scene setup (Blender) of a series. Changing it means a new series look,
approved by the person. Below are starting formulas; none is approved yet.

## Formula fields
render family · proportions · skin/material response · palette (hex) · key light · fill/rim ·
atmosphere · lens set · depth of field · texture scale · grade (view transform + look) · forbidden.

## F1 "Lucid Real" (explainers, One Shift, Fork in History)
Prompt block: `stylised realistic 3D render, believable adult proportions with slightly enlarged eyes,
soft subsurface skin, clean sculpted hair, physically based materials, warm key light from camera-left,
cool rim light, soft global illumination, shallow depth of field, crisp micro-detail, high dynamic range,
saturated but natural colours, cinematic composition`
Blender: AgX + "Punchy"; key 4500 K area at 45°, rim 7000 K behind; HDRI 0.6; lenses 24/40/85 mm;
DOF f/2.8 on MS/CU; palette anchors (to be chosen by creative-director; must not be cobalt-gradient
backdrops, which are another channel's signature).
Forbidden: cartoon outlines, flat shading, plastic skin, empty backgrounds.

## F2 "Night Ledger" (psychological horror, Night Shift Logs, Rules of the Place)
Prompt block: `grounded realistic 3D, natural adult proportions, desaturated palette with one warm
practical light source, deep shadows, cold moonlight fill, visible film grain, slow camera, wide lenses
close to the subject, atmospheric haze, no gore`
Blender: AgX + "Base Contrast"; 1 practical (2700 K) + moon fill (8000 K, 1/8 power); volumetric haze
or mist pass when GPU allows; lenses 18/28/50 mm; DOF f/2 on CU.
Forbidden: jump-scare faces, blood, cute proportions (kids-cartoon look with adult horror).

## F3 "Archive Diorama" (The Last Archivist, mysteries, Wrong Century)
Prompt block: `miniature diorama look, tilt-shift depth of field, handcrafted materials (paper, wood,
felt, brass), soft overhead practical light, warm dust in the air, slightly stylised figurines with
expressive faces, macro lens perspective`
Blender: focal 100-135 mm at small scale, strong DOF, bevelled geometry, fabric/wood PBR, 3200 K key.
Forbidden: photographic people, sharp CG perfection.

## Lighting recipes (all formulas)
- Volume: key at 30-60° off camera axis; never pure front light on faces.
- Separation: rim or background light brighter than the subject's shadow side.
- Contact: every object touching the ground casts a visible contact shadow (no floating).
- Practicals motivate colour; colour temperature contrast ≥ 2000 K between key and fill in night scenes.

## Materials
Use measured PBR sets (Poly Haven / ambientCG, CC0). Roughness variation is mandatory on large
surfaces (no uniform 0.5). Skin uses SSS; fabric uses sheen; metal uses roughness maps.
