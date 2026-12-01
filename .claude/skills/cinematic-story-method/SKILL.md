---
name: cinematic-story-method
description: The studio's production method (v2) for faceless animated story videos - 8 gated phases from topic to final cut - research, angle, curiosity-loop script, 10-second block scene plan with timed shot lists, asset sheets for consistency, 3D animation (Blender + MPFB humans + mocap) or generative blocks on a free GPU, narration with word timings and beat maps, edit maps with motivated zooms and shakes, technical and artistic QA. Genre-aware (explainer, story, horror, mystery, history, twist). 16:9 and 9:16. Free/open tools only. Use for any episode, pilot or test in studio/episodes/.
---

# Cinematic story method v2

Adapted from the structure of a credit-based reference skill for 3D myth-busting shorts (the person
provided it on 2026-12-01; it depended on Higgsfield MCP with Seedream, Gemini Omni and Seed Audio).
This file keeps its phase/gate discipline and rebuilds every step on free tools. It is our own text.
Comparison: `studio/reports/2026-12-01/03_SKILL_COMPARISON.md`. Missing referenced files were
re-implemented as ours (see `references/gap-map.md`).

## Runtime contract
- Free only. No credits, no paid API, no trial. HyperFrames credit limit 0. TubeLab reads only.
- **Look is locked per series**: one style formula (`references/style-3d.md`) copied byte-identical
  into every render setup and every generative prompt of that series.
- **Aspect is set per deliverable** and passed explicitly to every render / generation call: 1080x1920
  for Shorts, 1920x1080 for long form. A 9:16 version is re-blocked, never a centre crop.
- **Assets before shots**: no block is rendered with a character, prop or place that has no sheet
  (`studio/scripts/manifest.py block --assets` refuses unregistered ids).
- **State lives in files**: `state.json` (stages, `checkpoint.py`) + `manifest.json` (style, assets,
  blocks, attempts, beats, edit map). Resume from them; never from memory.
- **Characters never lip-sync** unless the concept needs dialogue; the narrator is off screen.
- No real brands, studios, people or IP in prompts or sets. No readable on-screen text inside
  generated imagery (graphics are added in edit or modelled deliberately).
- Nothing is published. The person approves (`checkpoint.py approve`, human only).

## The house formula (ours)
1. A curiosity loop opened in the first sentence and closed by the last line.
2. Every narrated noun or action is **on screen when it is said** (beat map → shot list).
3. Consistency from assets, not prompts: models/rigs/sheets are generated or built once and reused.
4. Explanation inside the world: cutaways, macro, in-scene highlight shapes, physical demonstrations.
5. One recognisable narrator voice per channel (original or licensed, never cloned without consent).
6. Motivated camera energy: zoom punches on reveals, shakes on impacts, stillness before turns.
The visual identity (palette, materials, lighting) comes from the person-approved direction in
`studio/reports/2026-12-01/06_CREATIVE_DIRECTIONS.md`, never from another channel.

## Pipeline (each phase has a GATE; stage names map to studio/PIPELINE.md)
1. **RESEARCH** (research) → 3-5 topic options with heat + hidden angle + visual potential.
   GATE 1: the person picks a topic (or it is given).
2. **ANGLE** (concept) → one sentence. Explainers: "Everyone believes X, but Y, because Z".
   Stories: "A [person] must [goal] but [obstacle], until [turn]". Horror: "The rule is X; tonight X breaks".
   GATE 2: a genuine flip or turn, not a retelling.
3. **SCRIPT** (script, fact_check) → `references/scriptwriter.md`. Beat skeleton by genre (five-beat
   Myth → Twist → Mechanism A → Mechanism B → Kicker for explainers; other skeletons for story/horror/
   mystery/twist). Rewrite pass. Fact check. GATE 3: the person approves the script (last mandatory stop
   before production, unless the person asked for more stops).
4. **SCENE PLAN** (storyboard) → `references/scene-planning.md`: 10-second blocks, timed shot list per
   block, asset roster with states. Pace table by genre. `validate_storyboard.py` must PASS.
   GATE 4: every block timed, every shot mapped to roster assets.
5. **ASSET SHEETS** (visual_direction, characters, environments) → style key frame; character
   turnaround + expressions + poses; prop sheets; environment plates; damage/wear states derived from
   the base asset. Pipeline A: `studio/scripts/blender/build_human.py` + `turnaround.py`. Pipeline B:
   reference images on a free GPU (Qwen-Image / FLUX schnell, Apache-2.0). GATE 5: every roster entry
   has a registered sheet in `manifest.json`.
6. **ANIMATION** (animation) → one render/generation job per block or shot. Pipeline A: Blender scene
   per block (`retarget_cmu.py` for mocap, keyed layers for acting, cameras per shot). Pipeline B:
   Wan 2.2 / LTX on Kaggle/Colab from the sheets. Retry ladder in `references/scene-planning.md` §5.
   GATE 6: all blocks done, no gaps (`manifest.py check`).
7. **VOICE** (narration) → one continuous take per episode (Kokoro until a better licensed voice is
   chosen), `transcribe.py` word timings, `manifest.py beats` beat map. Never time-stretch audio;
   rewrite the line instead. GATE 7: narration ≤ planned length, words.json, beat map.
8. **EDIT** (audio, edit) → `assemble.py` with `edit_map` (zoom punches at beats, shakes at impacts and
   block joins), SFX on visible actions, ambience, music ducked, captions, -14 LUFS.
   GATE 8: one master per deliverable aspect, then thumbnail → title → monetization → QA.

## QA (two separate passes)
- Technical QA: `references/edit-and-qa.md` (specs, sync, loudness, captions, render faults).
- Artistic QA: `references/art-qa.md` - 16 criteria scored 0-10 with frame evidence; target average
  ≥ 8 and no critical defect. A technical PASS never implies artistic approval. The person decides.

## References
| Need | File |
|---|---|
| Topic research, curiosity loops, hooks | `references/research-and-hooks.md` |
| Script skeletons, rewrite pass, pace | `references/scriptwriter.md`, `references/script-craft.md`, `references/genres.md` |
| Blocks, shot lists, pacing by genre, prompt template, edit grammar, retry ladder | `references/scene-planning.md` |
| Style formula families for stylised-real 3D | `references/style-3d.md` |
| Asset sheets and continuity | `references/characters-and-worlds.md` |
| Engine routing and free tools | `references/animation-routing.md` |
| Voice, sound, sync | `references/voice-sound-sync.md` |
| Worked example (our neutral test) | `references/worked-example.md` |
| Technical QA, artistic QA | `references/edit-and-qa.md`, `references/art-qa.md` |
| Formats, originality, gap map | `references/formats.md`, `references/originality.md`, `references/gap-map.md` |
