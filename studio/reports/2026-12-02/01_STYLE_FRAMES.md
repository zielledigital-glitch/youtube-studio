# Three 3D styles, same character and set (representative frames, 2026-12-02)

Per the person's instruction, only representative frames were rendered; animated tests 1-5 wait for
the person's approval of a style. All frames 1920x1080 (expression sheet 1080x1080), Cycles CPU, $0.

## What changed from the 01-12 test (Pipeline A kept: MPFB, CMU walk, retarget, ground lock, CC0 sets)
| Area | Change | Files |
|---|---|---|
| Character | identity morphs (jaw, cheekbones, nose, head shape) applied before hair/clothes fit; skin pores, SSS, roughness, clearcoat tuned; three style variants of the same person (Ash) | `studio/library/characters/ash-style-{a,b,c}/`, `build_human.py` v2 |
| Face | 34 MPFB expression units as shape keys; 6 mixes (neutral, surprise, fear, worry, joy, curiosity), eye gaze, blinks; brows/lashes follow the face | `studio/scripts/blender/expressions.py` |
| Body/hands | IK carries the lantern beside the thigh; fingers curled around the handle; left hand relaxed; chest/neck/head "noticing" layer over mocap | `tests/2026-12-02/styles/style_frames.py` |
| Set | story set: laundry back door + step + deliveries, pipe runs, downpipe, sagging cable, puddles, door sconce, the far caged lamp, building across the street for reverse angles | `studio/scripts/blender/alley_set.py` |
| Light | per-style rigs: motivated practicals (far lamp, door sconce, lantern), sky fill, motivated face key from the far lamp; haze volume (A light, C dense) | `alley_set.py light_rig()` |
| Story fix | the far lamp is ON in every frame (01-12 showed it off while the narration said "on") | - |
| Bugs found and fixed before final renders | mocap trajectory ignores rig rotation (set rotated instead); lantern glTF had two roots; head morphs after hair fit left a hole in the hair; close-up framing and empty sky behind close-ups | - |

## Styles
| | A · cinematic stylised realism | B · narrative 3D | C · dark atmospheric realism |
|---|---|---|---|
| Character | adult proportions, defined jaw/cheekbones, pores, slick short hair, worksuit | same person pushed toward animation design: bigger head and eyes, smaller nose/chin, smooth skin, softer hair | same person older and heavier, rougher skin, civilian T-shirt and jeans |
| Light | warm practicals vs cool sky fill, light haze, AgX medium-high contrast | brighter, warm key + teal rim, punchy grade, more exposure | low key, sodium far lamp, dense haze, base contrast |
| Surfaces | wet cobbles, brick | drier, warmer tint | wetter, desaturated |
| Expression in CU | curiosity (reads weakly) | surprise (reads) | fear (reads) |
| Art QA (still frames, 14 criteria) | 6.1 | 6.2 | 6.3 |
| Render time hero / CU | 245 s / 261 s | 111 s / 129 s | 276 s / 308 s |
Expression sheet (style A, 6 frames at 1080x1080): ~147 s each.

## Honest reading
- Up from 4.9 (01-12 video) to ~6.1-6.3 on still frames. Still below 8. No critical defects in these frames.
- Biggest remaining gaps: MPFB faces still read as "game character" in close-up; joy is mouth-only;
  clothes lack seams/folds; B's environment is not stylised to match its character; a blurred window
  hotspot in the close-ups and a barrel tangent in the hero frames.
- Motion, rhythm and interaction cannot be judged from stills: tests 1-5 must be animated.

## Proposed next step (after the person approves a style)
Animated tests 1-5 in the approved style, each with a 30% preview pass before the full render:
1 face (blinks, eye darts, fear→relief), 2 body (walk → gradual stop → turn), 3 lantern handling
(raise, look, lower), 4 suspense beat, 5 a 10-15 s narrated sequence where the far lamp stays ON.
Estimated CPU cost at measured speeds: ~25-30 s/frame (A/C), ~12 s/frame (B) → a 12 s sequence ≈ 2.5-3 h
on this container; a free GPU notebook should cut this substantially (not yet measured).
