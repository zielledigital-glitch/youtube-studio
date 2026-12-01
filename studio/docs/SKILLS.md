# Installed skills (2026-11-30)

67 third-party skill folders in `.claude/skills/` (69 installed on 2026-11-30, two paid-gateway skills removed on 2026-12-01), installed by `scripts/install_skills.sh` at pinned commits,
plus the existing research skill and 11 `yt-*` skills. Each third-party folder carries
`LICENSE.upstream` and `UPSTREAM.txt` (origin repo, commit, path).

| Source | Commit | Licence | Count | Read before install |
|---|---|---|---|---|
| heygen-com/hyperframes | 0ccc108 | Apache-2.0 | 11 (7 published + 4 repo-internal doctrine: motion-doctrine, seam-craft, cut-the-curve, captions-overlay) | README, CLAUDE.md, SKILL.md files, plugin-installation.md |
| remotion-dev/skills | 10b5cd0 | **no LICENSE file in the repo**; it mirrors `packages/skills` of the Remotion monorepo, so the Remotion License applies (free for individuals and organisations of up to 3 people, commercial use allowed; Company Licence above that) | 12 | README, package.json, remotion-license skill |
| calesthio/generative-media-skills | 8c85352 | MIT | 43 (2 gateway skills removed 2026-12-01; published form: SKILL.md + scripts/references/assets; EVAL.md and tests excluded as their contract says) | README, CLAUDE.md→AGENTS.md, SKILL_INDEX.md |
| ours | - | - | 2: `cinematic-story-method` (v2), `blender-3d-production` | - |

## Dependencies the skills need
- HyperFrames: Node ≥ 22 and Chromium (present), FFmpeg; the CLI is fetched by
  `.claude/skills/hyperframes/scripts/plugin-cli.mjs` (pins 0.10.2 per project). `hyperframes tts` needs
  `pip install kokoro-onnx soundfile`. HeyGen media features need an account and credits: **blocked** by
  `.hyperframes/credit-limit.json` = 0 in episode folders.
- HyperFrames "usage note" (telemetry beacon `hyperframes events`): **not sent** by default in this
  studio (privacy rule: no user details to outside services). The person can opt in.
- Remotion: `npm i remotion @remotion/cli react react-dom`; renders with its own headless Chromium.
- generative-media-skills: pure Python stdlib scripts; provider skills document APIs we do not call
  when they are paid.

## Skills by production area
| Area | Skills |
|---|---|
| 2D animation | hyperframes, hyperframes-registry, 2d-character-rig-animation, anime-animation-production, remotion-markup |
| 3D animation | threejs-scene-composition, 3d-asset-production, tencent-hunyuan3d, (Blender via studio/scripts/blender) |
| Motion graphics | motion-graphics-direction, motion-doctrine, cut-the-curve, hyperframes-registry, remotion-elements, remotion-maps, title-kinetic-typography |
| Cinematic direction | cinematic-shot-direction, cinematic-trailer-production, cinematic-story-method |
| Creative direction | visual-style-direction, production-design-direction, color-grading-finishing |
| Visual storytelling | cinematic-story-method, documentary-montage-production, editing-montage |
| Character design | character-design-continuity, 2d-character-rig-animation |
| Character consistency | character-design-continuity, asset-continuity-management, generated-media-qa |
| Set / environment creation | production-design-direction, threejs-scene-composition, 3d-asset-production |
| Storyboard | storyboard-previsualization, cinematic-story-method (validate_storyboard.py) |
| Scene composition | cinematic-shot-direction, hyperframes-video-composition, remotion-video-composition, vfx-compositing |
| Lighting | lighting-direction |
| Camera movement | cinematic-shot-direction, motion-doctrine, cut-the-curve |
| Video editing | editing-montage, ffmpeg-media-finishing, hyperframes-cli, remotion-render, media-qc-delivery |
| Narration | kokoro-tts, qwen3-tts, resemble-chatterbox, performance-direction |
| Sound effects | sound-design-foley, video-to-audio-foley, media-use |
| Soundtrack | music-supervision-scoring, ace-step, audio-mixing-mastering |
| Captions | captions-overlay, captions-media-accessibility, remotion-captions |
| Transitions | seam-craft, cut-the-curve, hyperframes-registry, editing-montage |
| Reverse-engineering reference videos | reverse-any-video, reference-media-analysis, precise-video-description, style-sampling |
| AI video / image (free self-host routes) | alibaba-wan-video, ltx-2-video, tencent-hunyuanvideo, black-forest-labs-flux, comfyui-media-workflows |
| Rights, QA, delivery | media-provenance-rights, generated-media-qa, media-qc-delivery |

`reverse-any-video` and `style-sampling` say they are HyperFrames Pro features in their own text; the
local CLI may refuse parts of them without a plan. Use them for analysis only, never to remake and
publish someone else's video.
