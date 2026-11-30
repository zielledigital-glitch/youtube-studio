---
name: cinematic-story-method
description: The studio's own production method for faceless animated story videos - topic research, curiosity loops, hooks, scripts, storyboards, character sheets, camera, animation routing to free tools, narration, sync, edit and QA - for cinematic stories, psychological horror, mystery, suspense, history and twist endings, in 16:9 and 9:16, short and long. Use when planning or producing any episode, pilot or test in studio/episodes/, or when asked "how do we make this video". Free and open-source tools only; never spends credits.
---

# Cinematic story method

The studio's production method. It borrows the *working method* of fast short-form animated
explainers (research a strange true thing, open a question in the first second, pay it off with
pictures, keep the camera moving, sync every cut to the voice) and rebuilds it for **original stories**
on **free tools**. It is not a recreation of any channel: no borrowed characters, look, voice, music,
titles, catchphrases or thumbnails. See `references/originality.md`.

Provenance: the person referenced a file "Zack-d-fimls-skill.md" that was not available in this
repository or session when this skill was written (2026-11-30). This skill was written from the stage
list the person gave, public knowledge of how short animated explainers are made, and the installed
craft skills. It is **not** that file. When the file is provided, compare it with
`references/gap-map.md` and fill the gaps; do not paste it in as ours.

## Hard rules
1. Free only. Never call paid APIs, buy credits, or use tools that spend credits (Higgsfield, HeyGen
   credits, fal/Replicate, paid TubeLab searches). HyperFrames projects carry
   `.hyperframes/credit-limit.json` = 0.
2. Nothing is published, uploaded or scheduled by an agent. The person approves with
   `checkpoint.py approve` and publishes by hand.
3. No invented facts, numbers or sources. Fiction is labelled fiction. Real history is fact-checked
   (stage `fact_check`).
4. No slideshows. Every shot has a camera move or in-frame action; `validate_storyboard.py` enforces it.
5. Every stage writes its file and updates `state.json` through `studio/scripts/checkpoint.py`.

## The pipeline (owner agent in brackets; full spec in studio/PIPELINE.md)
research [niche-researcher] → concept [channel-strategist] → script [screenwriter / horror-and-suspense-writer]
→ fact_check [historical-researcher] → storyboard [storyboard-artist + cinematographer]
→ visual_direction [creative-director] → characters [character-designer] → environments [environment-designer]
→ animation [animation-director] → narration [voice-director] → audio [sound-designer] → edit [video-editor]
→ thumbnail [thumbnail-designer] → title [youtube-growth-strategist] → monetization_review [monetization-specialist]
→ qa [quality-assurance] → human_approval [the person].

## How to use the references
| Step | Read |
|---|---|
| Find and test a topic, build the curiosity loop, write hooks | `references/research-and-hooks.md` |
| Write the script for the genre and length | `references/script-craft.md`, `references/genres.md` |
| Turn the script into shots, camera, light | `references/storyboard-and-camera.md` |
| Characters and places that stay on-model | `references/characters-and-worlds.md` |
| Pick the engine for each shot, free tools, quotas | `references/animation-routing.md` |
| Voice, sound, music, sync, captions | `references/voice-sound-sync.md` |
| Edit, export, QA | `references/edit-and-qa.md` |
| 16:9 / 9:16, short / long specs | `references/formats.md` |
| Own identity vs copying | `references/originality.md` |
| What the original Higgsfield-based method needed and what replaced it | `references/gap-map.md` |

Installed craft skills to load per stage are listed in `studio/PIPELINE.md` and in each agent file
under `.claude/agents/`.
