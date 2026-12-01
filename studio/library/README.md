# Studio library

Reusable building blocks. Reuse saves time and keeps a series consistent; each episode still needs its
own story, shots and dressing (see `.claude/skills/cinematic-story-method/references/originality.md`).

| Folder | One entry = | Source of truth for the look/sound |
|---|---|---|
| `characters/<id>/` | `sheet.md` + rig (`rig.svg`/`rig.html`), model (`model.blend`/`.glb`) or reference pack (`refs/`) | the rig/model/refs, never a text prompt |
| `environments/<id>/` | `sheet.md` + layers (`layers/*.svg|png`) or `set.blend` | layers/set |
| `voices/<id>/` | `voice.md` + `sample.wav` | engine + voice id + speed + pronunciation table |
| `styles/<id>/` | `style.md` + `frames/` (our own frames only) | style.md numbers |
| `references/` | analysis notes of other works (how a shot works), series bibles, lessons | notes only, no copied media |
| `sfx/`, `music/` | original or CC0 audio with a `LICENSES.md` line per file | the file + licence |

Create entries with `python3 studio/scripts/new_library_item.py <kind> <id>`.
Status 2026-11-30: templates only, plus test assets under `studio/tests/`. No series style is chosen;
the person approves concept and creative direction first.
