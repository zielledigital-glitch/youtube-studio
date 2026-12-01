# Storyboard, camera and light

Board format: `studio/templates/episode/04_storyboard.yaml`. Validate with
`python3 studio/scripts/validate_storyboard.py`. Load `storyboard-previsualization`,
`cinematic-shot-direction` and `lighting-direction` for depth.

## Shot grammar we use
| Size | Use |
|---|---|
| EWS / WS | Place and scale; opening of a chapter; the "rule of the world" |
| MS / MCU | Character doing the thing; most narration lines |
| CU / ECU | The detail that matters: clue, object, eye, hand. Horror lives here |
| Insert | Evidence, a document, a clock face, a map |
| POV | Second-person scripts; hands in frame |

Every shot answers "what moves?": camera, subject, light, weather, or text. If nothing moves it is a
slide; the validator allows at most 15% static shots in shorts and 25% in long form, never two in a row.

## Camera moves (and what they mean)
| Move | Meaning | Engines |
|---|---|---|
| Slow push-in | Attention, dread, realisation | all; still_move via zoompan |
| Pull-out / reveal | Context, isolation, scale | all |
| Lateral track / parallax | Travel, time passing | hyperframes layers, blender |
| Orbit | Object of importance, 3D space | blender, three.js |
| Tilt up/down | Height, power, discovery | all |
| Handheld drift (subtle) | Unease, POV | blender noise modifier, GSAP seeded noise |
| Whip pan | Energy cut between places | transition in edit |
| Rack focus | Shift attention without cutting | blender DOF, CSS/SVG blur layers |
| Locked frame + edge motion | Horror: something moves where you are not looking | all |
Keep one dominant move per shot. Ease in and out; constant speed only for travel.

## Screen direction and continuity
Keep the 180° line per scene; the protagonist moves left→right toward the goal, threats enter from the
opposite side. Match eyelines across cuts. Note prop and light state per shot in the board.

## 16:9 vs 9:16
Block each aspect separately: a 16:9 camera path cropped to 9:16 loses the subject (seen in test T4b on
2026-11-30). Vertical: subject centred in the upper-middle third, captions in the lower third above the
UI safe zone, vertical moves (tilt, crane) read better than lateral.

## Light by mood
| Mood | Key | Fill | Colour |
|---|---|---|---|
| Dread / horror | single practical, side or under | almost none | cold ambient + one warm source |
| Mystery | top light, pools | low | desaturated with one accent colour |
| History (day) | sun with motivated bounce | medium | period-plausible, no neon |
| Wonder / reveal | back light, rim | soft | warm highlights, cool shadows |
Lights are motivated: say what the source is in the board.
