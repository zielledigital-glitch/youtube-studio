# Reference skill ("Zack-d-fimls-skill.md") vs cinematic-story-method

The reference file was provided on 2026-12-01 (session upload; not committed: it is the person's
third-party file). It was read in full: frontmatter, runtime contract, house formula, Phases 1-8 with
gates, retry ladder, final QC checklist.

## Component by component
| Reference component | v1 (2026-11-30) | v2 (2026-12-01) | Free replacement / status |
|---|---|---|---|
| 8 phases with GATES, fixed order | stages existed, no per-phase gate text | phases 1-8 + gates in SKILL.md, mapped to checkpoint stages | done |
| Locked models (Seedream stills, Gemini Omni video, Seed Audio voice) | n/a | locked **style formula** + locked engine per series | Seedream → Blender/MPFB renders or Qwen-Image/FLUX schnell (GPU pending); Gemini Omni → Blender animation or Wan 2.2/LTX (GPU pending); Seed Audio → Kokoro (tested) |
| Aspect passed on every call | aspect in state.json | rule restated; 9:16 re-blocked, not cropped | done |
| Sandbox shell for probe/Whisper/ffmpeg | cloud container | same | done |
| Poll jobs to terminal state, retry ladder | none | `manifest.py attempt` (cap 8) + ladder in scene-planning §6 | done (local renders are synchronous) |
| `manifest.json` resumable source of truth | state.json only | `studio/scripts/manifest.py` (style, assets, blocks, attempts, beats, edit map) | done |
| Never expose model names in chat | n/a | not adopted: this studio reports tools openly to the person | deliberate difference |
| Characters never lip-sync; "do NOT talk" line | not stated | runtime contract + prompt template | done |
| No brand/IP names; no on-screen text in generations | partial | runtime contract + negative line | done |
| House formula: curiosity loop | yes | yes, plus genre skeletons | done |
| House formula: perfect consistency via sheets | library templates only | asset gate: blocks refuse unregistered assets; MPFB turnaround tested | done for 3D; AI refs pending GPU |
| Signature glossy 3D look (`style-3d.md`) | missing | our own formulas F1-F3, none copied | done (choice pending person) |
| Baked green/red annotations | missing | in-world highlight grammar, series-owned colours | spec done; not yet rendered |
| Cloned narrator voice | no | **not adopted for third-party voices**; own/licensed voice; cloning only of the person's own voice with their consent | policy |
| Zoom-ins and screen shakes at beats | no | `edit_map.py` + `assemble.py edit_map`; tested | done |
| Phase 1 trending-topic web search, 3-5 options | research skills | same + angle sentence forms by genre | done |
| Phase 3 script 75-85 words / 28-32 s, 5 beats, rewrite pass | script-craft (generic) | `scriptwriter.md` with genre skeletons and measured pace | done |
| Phase 4 blocks of 10 s, 6-9 cuts, shot format, roster with states | storyboard YAML | `scene-planning.md` §1-3, pace by genre | done |
| Phase 5 style key + sheets, subject-bleed guard | no | sheets + turnaround script; bleed guard kept in prompt template for generative path | partly tested |
| Phase 6 one call per 10 s block | no | Blender: one scene per block; generative: one shot per job (open models follow multi-cut lists poorly) | A tested; B pending GPU |
| Phase 7 one narration take, faster-whisper, beat map, never time-stretch | narration + transcribe | + `manifest.py beats` | done |
| Phase 8 concat + edit map + amix + loudnorm + QC probe + upload | assemble.py | assemble.py + edit map; **no upload** (nothing is published) | done (upload deliberately removed) |
| Final QC checklist | technical QA | technical QA + separate artistic QA (`art-qa.md`, `art_qa.py`) | done |
| After delivery: 2K upscale, title pass, save profile | partly | upscale only with a free model (Real-ESRGAN, BSD-3) when GPU exists | pending |

## Files the reference cites but did not include
| Cited file | Its role (as described) | Our implementation (new, ours, not a recovered original) |
|---|---|---|
| `references/replication-troy.md` | canonical worked example (Trojan Horse short) | `references/worked-example.md`: our neutral alley test, start to finish |
| `references/style-3d.md` | the locked STYLE FORMULA | `references/style-3d.md`: formulas F1-F3 + lighting/material rules |
| `references/scriptwriter.md` | script method + rewrite pass | `references/scriptwriter.md` |
| `references/scene-planning.md` | blocks, shot lists, prompt template §3, edit grammar §4 | `references/scene-planning.md` §1-6 |
| `scripts/zack_edit.py` | edit map → ffmpeg (punch, shake, `--print-vf`) | `studio/scripts/edit_map.py` |
| `scripts/assemble_oneshot.sh` | one-pass download/concat/edit/mix/upload | `studio/scripts/assemble.py` (one ffmpeg pass; no upload) |

## What we deliberately do differently
- Genre-aware structure (the reference is built for explainers only).
- Separate artistic QA with scores and evidence; the reference's checklist is binary.
- No hidden mechanics: the person sees which tools made what.
- No third-party voice cloning; no channel-signature colours or in-world logo device.
