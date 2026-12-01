# Production pipeline

Research → concept → script → fact check → storyboard → visual direction → characters → environments →
animation → narration → audio → edit → thumbnail → title → monetization review → QA → human approval.

Every episode is a folder `studio/episodes/<slug>/` made from `studio/templates/episode/`, with a
`state.json` checkpoint driven by `studio/scripts/checkpoint.py`. Work survives sessions because the
state and every stage file are in git (see `docs/RECOVERY.md`).

```bash
python3 studio/scripts/checkpoint.py new pilot-test --concept night-shift-logs --format short-9x16 --lang en
python3 studio/scripts/checkpoint.py next            # which stage, which agent
python3 studio/scripts/checkpoint.py start pilot-test script
python3 studio/scripts/checkpoint.py done  pilot-test script --note "hook B chosen"
python3 studio/scripts/checkpoint.py status
```
Stages run in order. `done` refuses when an earlier stage is open or when the output file is missing,
empty or still identical to the template. `skip` needs a reason and is refused for script,
storyboard, edit, monetization review, QA and approval. `approve` is the person's alone.

## Stages

| # | Stage | Owner agent (`.claude/agents/`) | Reads | Writes | Skills | Gate to pass |
|---|---|---|---|---|---|---|
| 0 | research | niche-researcher (+ viral-intelligence-analyst, audience-researcher) | research/runs/*, concepts_scores.tsv | 00_research.md | youtube-niche-finder-free, yt-viral | evidence from saved files; FACT/INFERENCE/JUDGMENT labels |
| 1 | concept | channel-strategist | 00 | 01_concept.md | yt-plan, cinematic-story-method | logline, promise, loop ladder, format chosen |
| 2 | script | screenwriter / horror-and-suspense-writer (+ retention-analyst) | 01 | 02_script.md, narration.txt | yt-script, cinematic-story-method | 3 hooks scored; word budget; claims listed |
| 3 | fact_check | historical-researcher | 02 claims | 03_factcheck.md | documentary-montage-production | every claim resolved with source |
| 4 | storyboard | storyboard-artist + cinematographer | 02, 03 | 04_storyboard.yaml | storyboard-previsualization, cinematic-shot-direction | `validate_storyboard.py` PASS |
| 5 | visual_direction | creative-director | 01-04, library/styles | 05_visual_direction.md | visual-style-direction, lighting-direction | numbers for every adjective; original |
| 6 | characters | character-designer | 05 | 06_characters.md, library/characters | character-design-continuity, 2d-character-rig-animation | source of truth exists (rig/model/refs) |
| 7 | environments | environment-designer | 05 | 07_environments.md, library/environments | production-design-direction | layers/sets exist; no anachronism |
| 8 | animation | animation-director + technical-artist-3d | 04-07 | assets/shots/*, 08_animation.md, manifest.json | blender-3d-production, alibaba-wan-video (GPU) | every shot rendered 1080p/30; art-qa scorecard per shot |
| 9 | narration | voice-director | narration.txt | assets/audio/narration*, words.json, 09_narration.md | kokoro-tts | listened/ASR-checked; timings saved |
| 10 | audio | sound-designer | 04, 09 | assets/audio/*, 10_audio.md | sound-design-foley, audio-mixing-mastering | licence per sound; -14 LUFS, ≤ -1 dBTP |
| 11 | edit | video-editor | 08-10 | assets/renders/*.mp4, 11_edit.md | editing-montage, ffmpeg-media-finishing, captions-overlay | spec verified with ffprobe; captions synced |
| 12 | thumbnail | thumbnail-designer | renders | 12_thumbnail.md, assets/stills/thumb_* | yt-package | legible at 168x94; original |
| 13 | title | youtube-growth-strategist | 02, 12 | 13_packaging.md | yt-package, yt-seo, yt-chapters | title+thumb one promise; truncation ok |
| 14 | monetization_review | monetization-specialist | all | 14_monetization.md | media-provenance-rights | verdict ok against POLICY files |
| 15 | qa | quality-assurance (technical) + art-qa (artistic) | all | 15_qa.md, art_qa scorecard | generated-media-qa, media-qc-delivery, cinematic-story-method/art-qa | technical all pass; art average ≥ 8, no critical defect |
| 16 | human_approval | **the person** | 15 + masters | 16_approval.md (by `approve`) | - | the person's decision; publishing stays manual |

After publication (optional stage 17): performance-analyst writes `17_performance.md` from exports the
person provides.

## Who coordinates
The `studio-director` agent reads the state and returns a plan; the main Claude Code session dispatches
each specialist agent (subagents cannot launch other subagents). Agents hand off through stage files
and a "Handoff" section at the top of each file.

## Collaboration protocol (since 2026-12-01)
| Step | Maker | Must review before moving on |
|---|---|---|
| Style formula + style key frame | creative-director | the person (approval of direction) |
| Script | screenwriter / horror-and-suspense-writer | retention-analyst (hooks, pace) → historical-researcher (facts) |
| Blocks + shot list | storyboard-artist | cinematographer (camera, light, lenses, 9:16 cameras) → retention-analyst |
| Character / set sheets | character-designer, environment-designer | creative-director; technical-artist-3d builds them |
| Builds (.blend), mocap, facial poses | technical-artist-3d | animation-director |
| Stills of every shot (before long renders) | technical-artist-3d | cinematographer + **art-qa** (no long render on a failing still) |
| Rendered shots | animation-director | **art-qa** scorecard |
| Narration, beats | voice-director | video-editor uses the beat map |
| Sound | sound-designer | video-editor |
| Edit + edit map | video-editor | quality-assurance (technical) + **art-qa** (artistic) |
| Packaging | thumbnail-designer, youtube-growth-strategist | monetization-specialist |
| Final | studio-director | the person (`checkpoint.py approve`) |
A shot or cut with an art average below 8 or any critical defect goes back, or is shown to the person
only as a labelled known gap.

## Not slides
Cinematic means motion inside the frame and camera grammar, not stills with zoom. Since 2026-12-01 the primary production method is 3D (Pipeline A, Blender + MPFB humans + mocap, `blender-3d-production`) with generative video (Pipeline B/C) once a free GPU is available; HyperFrames/Remotion are for maps, titles, captions and inserts. The storyboard
validator caps static shots (15% shorts, 25% long, never two in a row), and the routing table in
`.claude/skills/cinematic-story-method/references/animation-routing.md` lists hybrid techniques
(parallax layers, 3D sets with 2D rigs, AI clips for organic motion, animated graphics).

## Formats
`short-9x16`, `short-16x9`, `long-16x9`, `long-9x16` (see `references/formats.md`). Each aspect gets its
own camera blocking; one story can ship as a long 16:9 plus standalone 9:16 Shorts.

## Guards
- `.hyperframes/credit-limit.json` = 0 in the episode template: HyperFrames cannot spend HeyGen credits.
- No agent publishes, uploads or creates a channel; none holds credentials.
- Free tools only; any tool that needs the person's account is listed in `docs/USER-ACTIONS.md` and
  waits for them.
