# Skills and agents review (judged by what they deliver)

## Skills (81 folders after this review)
| Group | Verdict | Skills |
|---|---|---|
| **Used and essential** | drive the pipeline | cinematic-story-method (v2), **blender-3d-production (new)**, youtube-niche-finder-free, yt-viral, yt-script, yt-package, yt-seo, yt-chapters, kokoro-tts (but its `kokoro` package path fails on Py3.13: use kokoro-onnx), ffmpeg-media-finishing, captions-media-accessibility |
| **Craft references worth loading per stage** | knowledge, no tool calls | cinematic-shot-direction, lighting-direction, storyboard-previsualization, character-design-continuity, production-design-direction, visual-style-direction, performance-direction, editing-montage, sound-design-foley, audio-mixing-mastering, music-supervision-scoring, color-grading-finishing, generated-media-qa, media-qc-delivery, media-provenance-rights, asset-continuity-management, reference-media-analysis, precise-video-description, 3d-asset-production, documentary-montage-production, cinematic-trailer-production, social-short-production, anime-animation-production |
| **Needed once a free GPU exists** | not usable yet | alibaba-wan-video, ltx-2-video, tencent-hunyuanvideo, tencent-hunyuan3d, black-forest-labs-flux, qwen3-tts, resemble-chatterbox, ace-step, comfyui-media-workflows, video-to-audio-foley |
| **Demoted** (2D motion graphics; useful for maps, titles, captions, inserts; not a primary animation method any more) | keep | hyperframes, hyperframes-cli, hyperframes-registry, hyperframes-video-composition, motion-doctrine, cut-the-curve, seam-craft, captions-overlay, remotion-* (12), 2d-character-rig-animation, title-kinetic-typography, motion-graphics-direction, threejs-scene-composition, vfx-compositing |
| **Redundant pairs** | keep one as primary | hyperframes ↔ hyperframes-video-composition; remotion-best-practices ↔ remotion-video-composition; captions-overlay ↔ captions-media-accessibility ↔ remotion-captions |
| **Depend on paid services / plans** | flagged | media-use (HeyGen credits; free local paths still useful; credit limit 0), reverse-any-video and style-sampling (HyperFrames Pro per their own text), remotion-license (info only). **Removed:** image-generation-gateways, video-generation-gateways (fal/Replicate/Together/WaveSpeed: paid only) |
| **Not relevant to faceless animation now** | dormant | yt-edit (raw-recording transcripts), yt-comment, yt-audit, yt-retention, yt-plan, yt-shorts (post-launch or live-action) |
| **Missing, now created** | - | blender-3d-production (Pipeline A toolkit) |
| **Still missing** | to build when GPU access exists | free-GPU runner skill (Kaggle/Colab: ComfyUI + Wan 2.2/Qwen-Image job submission and retrieval), facial-performance library per character |

## Agents (26)
New, because no existing agent owned the work: **technical-artist-3d** (modelling fixes, rigging,
retargeting, facial poses, PBR, set assembly, render optimisation) and **art-qa** (independent
artistic scoring; quality-assurance is now technical only).
Extended (section "Added responsibilities (2026-12-01)"): studio-director (review loops), creative-director
(art direction, style formula lock), character-designer, environment-designer, cinematographer
(lighting design, lenses, 9:16 cameras), animation-director (body + facial performance), quality-assurance
(technical scope), video-editor (edit map), sound-designer, retention-analyst, storyboard-artist,
story-architect, screenwriter.
Unchanged and fine for now: niche-researcher, viral-intelligence-analyst, audience-researcher,
channel-strategist, historical-researcher, horror-and-suspense-writer, voice-director, thumbnail-designer,
youtube-growth-strategist, monetization-specialist, performance-analyst.

## Real collaboration
The review loops are written into `studio/PIPELINE.md` ("Collaboration protocol"): who hands what to
whom, and which reviews must happen before a render or an edit. Subagents cannot call each other, so
the main session runs the loop the studio-director plans.
