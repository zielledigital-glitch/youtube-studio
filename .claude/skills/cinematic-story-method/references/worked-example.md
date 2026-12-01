# Worked example: "The far lamp" (neutral test, 2026-12-01)

Our own example (the reference skill's `replication-troy.md` was not provided). It is a technical and
artistic test, not an episode. Files: `studio/tests/2026-12-01/pipelineA/`.

1. **Angle** (horror skeleton): "The rule is that the far lamp is broken; tonight it is on."
2. **Script** (14 words, Kokoro bm_george, 4.9 s): "Every night, he takes the same alley. Tonight, the
   far lamp is already on."
3. **Scene plan** (one 5.3 s block, 4 shots, horror pace = 3 cuts in 5 s):
   | t | Shot | Action | Assets |
   |---|---|---|---|
   | 0.00-1.83 | S1 WS low angle, 24 mm, static | worker walks toward camera | test-walker, alley set |
   | 1.83-2.83 | S2 MS tracking backwards, 40 mm | walking, face lit by practical | test-walker |
   | 2.83-4.53 | S3 CU slow push, 85 mm, f/2 | stops, looks left, then right | test-walker |
   | 4.53-5.33 | S4 OTS reverse, 35 mm | far lamp flickers | sconce, far wall |
4. **Assets**: `build.json` → `build_human.py` → turnaround (`turnaround.py`); set from Poly Haven CC0
   (brick_wall_001, cobblestone_floor_001, barrels, boxes, sign, sconce, moonless_golf HDRI).
5. **Animation**: CMU 07_01 walk via `retarget_cmu.py` (rest alignment + ground lock; neck/head excluded),
   keyed look-around on neck/head, chest lean at the reaction, keyed light flicker.
6. **Checks before the long render**: one 1080p still per shot. Found and fixed: broken arms (T vs A
   pose), head drooping (neck mapping), visible HDRI sky, close-up facing away; then, from ankle height
   data, the character floating ~15 cm by the end (ground lock added).
7. **Voice**: `hyperframes tts` → `transcribe.py` → `captions.py --offset 0.25`.
8. **Edit**: `assemble.py edit_testF.yaml`: footsteps placed at the 5 measured heel strikes
   (`foot_contacts.py`), wind bed, low hit at the reveal, flicker buzz, drone ducked under the voice,
   one 5% zoom punch at the reveal (no shakes in horror), captions, -14 LUFS.
9. **QA**: technical + artistic scorecards in `studio/reports/2026-12-01/09_ART_QA.md`.
