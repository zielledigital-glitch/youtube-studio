# Audit of the 2026-11-30 tests (artistic, not technical)

How it was reviewed: every MP4 was decoded and sampled at 4 frames per second into contact sheets
(`studio/tests/2026-11-30/audit/*_4fps.jpg`), motion was measured frame to frame (mean luma difference,
share of near-identical consecutive frames), and audio loudness was measured. Claude cannot watch video
the way a person does; "watched" here means dense frame sampling + motion metrics + audio analysis.

## Verdict
The tests proved the plumbing (render, voice, captions, mix, export) and failed as animation. None of
them is close to the quality bar the person set. The earlier report called them "WORKS"; that was a
technical verdict and should not have been read as an artistic one. The QA used then only checked specs.

## Measured motion
| File | Length | Mean frame diff | Near-static frames | Reading |
|---|---|---|---|---|
| t04_hf_2d_1080p (SVG robot) | 8.0 s | 0.19 | **95%** | almost nothing moves: a slow camera drift and a few rig twitches |
| t04c_remotion (logbook) | 5.0 s | 0.49 | 28% | text typing; motion graphics, not animation |
| t05_blender (lighthouse) | 2.0 s | 1.83 | 24% | the only shot with real 3D camera + light motion |
| t06_still_pushin | 5.0 s | 0.38 | 19% | a zoom on a still; the "motion" is the crop |
| t12_integration_169 | 9.2 s | 0.92 | 43% | dominated by the still and the static 2D shot |

## Problems by category (score 0-10, 5 = basic/amateur, 8 = competitive)
| Criterion | Score | Evidence |
|---|---|---|
| Character design | 2 | The only character is a geometric SVG robot (rounded rects + ellipse). No human anywhere, although the narration is about a lighthouse keeper |
| Anatomy / proportions | 0 | No anatomy exists to judge; nothing human-shaped |
| Facial expression | 1 | Two black dots; a blink is the full range |
| Body motion | 1 | Arm rotates ±55° on a pivot (yoyo), antenna wobbles; no weight, no follow-through, 95% static frames |
| Naturalness | 1 | Mechanical yoyo tweens with identical timing |
| Rigging | 1 | 4 pivots; no skeleton, no deformation |
| Materials / textures | 2 | Blender: flat Principled colours, no textures, no roughness variation; water is a flat plane |
| Lighting | 3 | Blender beam and lamp emission read; 2D has a radial glow only |
| Shadows | 2 | Blender has shadows; 2D has none |
| Depth | 2 | Three flat hill silhouettes; Blender has a horizon but an empty sea |
| Composition | 3 | Subject centred every shot; no foreground, no framing devices |
| Set complexity | 1 | Lighthouse made of a cylinder, cone and 3 icospheres; 2D: hills + moon |
| Camera movement | 3 | One dolly+orbit (Blender); everything else a slow push |
| Cinematic direction | 1 | No shot progression (WS→MS→CU), no motivation, no coverage |
| Visual continuity | 0 | **Three unrelated styles in 9 s**: untextured 3D, AI matte painting, flat vector cartoon |
| Narrative pacing | 2 | 3 shots in 9.2 s (~3 s each), long holds on static frames |
| Image/action/narration sync | 1 | Narration: keeper climbs 112 steps, the light is on, nobody climbed. Picture: an exterior, then a robot waving. Nothing narrated is shown |
| Stylised realism | 1 | None of the shots aims at a coherent stylised-real look |
| Professional finish | 1 | **Third-party watermark "pollinations.ai" visible in shot 2 of the master** (frames 2.0-5.1 s); test label "Engine test · 2D" on screen |
| **Average** | **1.5** (formal scorecard: 1.3, `qa/2026-11-30_t12_integration.json`) | Critical defects: no characters, narration not depicted, style break, watermark |

## Root causes (not tool excuses)
1. Engine-first thinking: each test proved a tool, not a shot. Nobody designed a shot list from a story.
2. No asset backbone: no character sheet, no model, no environment, so every shot improvised its subject.
3. QA measured loudness and resolution and called a 95%-static shot "PASS".
4. CPU-only container: Blender at ~15 s/frame pushed the work toward cheap 2D and still zooms.
5. AI image path blocked (no token) so a watermarked anonymous image was used as a placeholder and
   shipped into the master.

## What stays
Checkpoints, stage files, storyboard validator, transcription/captions, procedural SFX as a fallback,
FFmpeg assembly, the library structure, the docs. What goes as a primary production method: SVG puppets,
still zooms, flat parallax, primitive-only 3D sets.
