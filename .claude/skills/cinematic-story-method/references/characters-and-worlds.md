# Characters and worlds that stay on-model

Library: `studio/library/characters/<id>/` and `studio/library/environments/<id>/` (templates in each
folder's README). Load `character-design-continuity`, `production-design-direction`,
`asset-continuity-management` for depth.

## Character sheet (one per recurring character)
`sheet.md` with: id, role, silhouette (describable in one line), proportions (heads tall, head:body),
palette (3-5 hex), shape language, costume and props with their states, expressions allowed
(neutral, fear, resolve, ...), forbidden changes, voice id, and the source of truth for the look:
- **code rig** (SVG/HTML for hyperframes or remotion): the files are the character. Fully consistent.
- **3D model** (`.blend` / glTF): the model is the character. Fully consistent; poses by armature.
- **AI reference pack**: front, 3/4, profile, 3 expressions, generated once, then only edited from the
  references (FLUX Kontext / Qwen-Image-Edit style editing) - never re-prompted from text.

## What the tests showed (2026-11-30, studio/tests/2026-11-30/REPORT.md)
- Text prompt + fixed seed, three poses: eye count, colours, antenna count and background all changed.
  Text-only generation does **not** keep a character. Do not plan an episode on it.
- Code rig (SVG robot): identical in every frame and every aspect, animatable (blink, wave, tilt).
- Blender model: identical; render cost is time (≈20 s per 1080p frame on 4 CPU cores at 8 samples).

## Routing for consistency
| Need | Use |
|---|---|
| Recurring mascot / narrator figure, stylised | code rig (2D) or Blender model (3D) |
| One-off painterly establishing shot | AI still (+ still_move or i2v) |
| Same human-like character across many painterly shots | AI reference pack + reference-based edit; pending a free GPU route (see TOOLS.md) |
| Crowds, background people | silhouettes / low-detail models; never named real people |

## Worlds
Environment sheet: id, era/place, layout sketch (top view with camera positions), palette, light
sources, props list with states, sound bed (ambience id), forbidden anachronisms (history), and the
"rule of the place" for horror concepts. Reuse environments across episodes; change time of day, weather
and dressing so each episode still looks new.
