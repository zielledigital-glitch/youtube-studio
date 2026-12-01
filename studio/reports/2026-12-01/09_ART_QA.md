# Artistic QA and test results (2026-12-01)

Scorecards (validated by `studio/scripts/art_qa.py`): `qa/*.json`. Internal verdicts only.

| Clip | Average | Verdict | Critical defects |
|---|---|---|---|
| 2026-11-30 integration master (old) | **1.3** | FAIL | watermark; narrated subject never shown; style break |
| 2026-12-01 Pipeline A alley sequence (Test F master) | **4.9** | FAIL | narration says the lamp is on, last frames show it off |
| 2026-12-01 Pipeline D toon still | **3.0** (12 criteria) | FAIL | grey skin, night lighting removed |
Target: ≥ 8.0 with no critical defect. **Not reached.** Pipeline A is a large step up from the old tests
(+3.6) and fixes the old critical failures (real human, one style, narrated subject on screen, no
watermark), but it is still "basic/amateur" by our own anchors.

## Test matrix
| Test | Status | Evidence |
|---|---|---|
| A human: walk, look around, emotion, object | **partial**: walk + look around done; emotion **not achieved** (face static); object not done | tF master 0-4.5 s |
| B historical environment | **not done** (period set/costume not built) | - |
| C psychological horror: enters dark place, notices, reacts | **partial**: done, but the reaction is a chest lean only and the reveal shot is unreadable | tF master |
| D continuity (≥ 3 framings, same character) | **done**: 4 framings, identical model; consistency 9/10 | tF master, turnaround sheet |
| E physical action with an object | **not done** (CMU clips have no fingers; hand poses need keying) | - |
| F cinematic sequence with narration + SFX | **done**: 4 shots, narration, synced footsteps, flicker, ducked drone, -14.0 LUFS | `studio/tests/2026-12-01/out/tF_pipelineA_alley_1080p.mp4` |
| Pipelines B and C | **not run**: no GPU access (ZeroGPU anonymous refused; no Kaggle/Colab account) | - |
| Pipeline D | **one still, failed**: automatic toon conversion is not a style | `pipelineD/A_vs_D_S2.jpg` |
No test is declared approved.

## Costs and times (all $0, no credits)
| Step | Time |
|---|---|
| MPFB character build | 4 s |
| Turnaround 4 views 540x960, 32 spp | 52 s |
| Mocap retarget 79 frames | ~15 s |
| Stills check (4 shots, 1080p): 16 spp full GI / 8 spp Fast GI | 273 s / 126 s |
| Full sequence 160 frames 1080p, 8 spp + Fast GI | **4,310 s (27 s/frame)** |
| Narration (Kokoro) + timings + captions + assembly | < 30 s |
| Toon still 1080p | 30 s |
At 27 s/frame a 60 s Short needs ~13.5 h of this CPU: **not viable for production**. A GPU is needed.

## Where the gap to 8 is (bottlenecks, in order)
1. **Faces (3/10).** No facial performance. Fix: per-character expression library from MPFB face rig
   (brows, lids, eye direction, mouth corners), keyed per beat; eye darts during look-around; blinks.
2. **Identity (3/10).** No style formula applied. Fix: the person picks a direction; creative-director locks
   F1/F2/F3 values; technical-artist-3d builds a hero character from it (custom face shaping, skin shader
   with pore/roughness detail, better hair).
3. **Interaction (3/10).** Fix: keyed hand poses + IK targets on props (key, flashlight, door handle);
   mocap clips with reach/pick-up for the body.
4. **Narrative sync (3/10).** Fix: storyboard → shot contract check: each narrated event gets a frame
   range where it is visible; art-qa verifies at the end of every shot.
5. **Sets (5/10).** Fix: dressing kit (pipes, cables, puddles with reflections, signage, trash, decals),
   volumetric haze on GPU.
6. **Render budget.** GPU notebook (Kaggle/Colab) to afford more samples, volumetrics and longer shots.
7. **Surface realism and organic motion.** Pipeline C (Wan 2.2 over our 3D renders) is the likely way to
   lift skin, hair and cloth; it must be tested before any claim.

## What the person has to approve or decide (artistic)
- Whether Pipeline A's direction (grounded 3D humans) is worth pushing, given the 4.9 result.
- Which creative directions (from 27) to develop.
- Enabling a free GPU (USER-ACTIONS.md) so B/C can be compared on the same brief.
