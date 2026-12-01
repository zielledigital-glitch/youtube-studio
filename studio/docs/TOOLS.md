# Tool matrix (checked 2026-11-30, updated 2026-12-01)

**2026-12-01 update.** Pipeline A (3D) tools added and tested; see
`studio/reports/2026-12-01/04_TOOLS_RESEARCH.md` for the full candidate list (rigging, mocap, image-to-3D,
video models, licences) and `05_PIPELINES.md` for the comparison.

| Tool | Licence | Status 2026-12-01 | Measured |
|---|---|---|---|
| MPFB 2.0.18 (Blender extension) | GPL-3 code (tool, not shipped) | TESTED-OK | human with rig, skin, eyes, brows, lashes, hair, clothes, shoes in 4 s |
| MakeHuman system assets pack | CC0 | TESTED-OK | 21 garments, 10 hair styles, skins by age/ethnicity |
| CMU mocap (FBX mirror) | commercial use in products allowed, data not resold | TESTED-OK | walk retargeted; needed rest-pose alignment + ground lock |
| Poly Haven models/textures/HDRIs | CC0 | TESTED-OK | `studio/scripts/polyhaven_fetch.py` |
| Cycles CPU 1080p (alley set + human) | GPL app | TESTED | 16 spp full GI ≈ 63 s/frame; 8 spp + Fast GI ≈ 27-33 s/frame |
| EEVEE | GPL app | FAILS here | no GPU/EGL in the container |
| Blender GPU notebook (`studio/cloud/blender_gpu_render.ipynb`) | - | UNTESTED | needs the person's Kaggle/Colab account |
| HyperFrames / Remotion | - | demoted | for maps, titles, captions, inserts; not primary animation |
| Image/video generation gateways skills | paid | REMOVED | skills deleted from `.claude/skills/` |


Legend for **Status**: TESTED-OK (ran here, output saved) · TESTED-LIMITED (ran, with a limit that
matters) · BLOCKED-NEEDS-USER (needs the person's free account/token; steps in USER-ACTIONS.md) ·
DOC-ONLY (read docs, not run) · DISCARDED. Licence and quota facts come from the sources listed at the
end; quotas change often and are re-checked before relying on them. "Monetisable" means the licence of
the tool/model lets us use outputs in monetised videos; YouTube's own rules still apply
(research/runs/*/POLICY*.md).

The person's PC (Windows, 8 GB RAM, integrated AMD, 496 MB VRAM) runs **none** of the heavy models.
Everything below runs in this cloud container (4 CPU cores, ~15 GB RAM, no GPU) or on a free cloud GPU.

## Rendering, editing, animation

| Tool | Free? | Licence / commercial | Quota / limits | Res. / length | Watermark | API / MCP / automation | Hardware | Consistency / motion | Claude Code fit | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| **HyperFrames** 0.10.2 (HeyGen) | yes (local render) | Apache-2.0; outputs ours | none locally; HeyGen media features use credits (blocked: credit-limit 0) | any; tested 1920x1080 and 1080x1920, 30 fps | no | CLI + skills; MCP connector exists (HeyGen account) | CPU + Chromium; software GL here | deterministic: identical every render | excellent: built for agents | TESTED-OK (T4, T4b) |
| **Remotion** 4.0.548 | yes for individuals and orgs ≤ 3 people | Remotion Licence: free tier allows commercial use; Company Licence needed above 3 people | none locally | any | no | CLI, Node API, skills | CPU + Chromium | deterministic | very good | see REPORT T4c |
| **Blender** 5.3.0 | yes | GPL-3 for the app; your renders are yours | none | any; tested 1920x1080 | no | Python `bpy`, headless `-b -P` | Cycles CPU here ≈ 20 s/frame 1080p at 8 samples; EEVEE needs GPU/EGL | models = perfect consistency; real camera/light | good (scripts) | TESTED-OK (T5/T6, Cycles) |
| **FFmpeg** 6.1.1 | yes | LGPL/GPL build; outputs ours | none | any | no | CLI | CPU | n/a | excellent | TESTED-OK (T6b, T11, T12) |
| **GSAP** (inside HyperFrames) | yes | GSAP "no charge" licence (all plugins free since 2025) | none | n/a | no | JS | browser | deterministic | good | TESTED-OK (via T4) |

## Voice, transcription, sound

| Tool | Free? | Licence / commercial | Quota | Quality notes | API / automation | Hardware | Status |
|---|---|---|---|---|---|---|---|
| **Kokoro-82M** via `hyperframes tts` (kokoro-onnx 0.6.1) | yes | Apache-2.0 weights; commercial ok | none | EN good; PT-BR usable but weaker (one word misheard by ASR in test) | CLI; Python | CPU, ≈ real time (6.2 s audio in 7 s) | TESTED-OK (T7) |
| `kokoro` Python package | yes | Apache-2.0 | - | - | - | - | TESTED-FAILED here: build dependency fails on Python 3.13; use kokoro-onnx |
| **faster-whisper** 1.2.1 (small, int8) | yes | MIT; Whisper weights MIT | none | EN exact; PT one error on a number word | Python | CPU: 8.6 s audio in 4.9 s | TESTED-OK (T8) with workaround: decode with ffmpeg first (av 19 breaks `av.open(metadata_errors=)`) |
| **sfx_synth.py** (ours) | yes | ours | none | clean stylised SFX; not Foley realism | CLI | CPU, 3 s for 10 sounds | TESTED-OK (T9) |
| **ACE-Step 1.5** (music) | yes (self-host) | MIT (per model card in installed skill) | GPU time | not tested | Python/Gradio/REST | needs GPU | DOC-ONLY → run on Kaggle/Colab |
| **Chatterbox** (Resemble) | yes (self-host) | MIT; outputs PerTh-watermarked (inaudible) | GPU time | expressive, multilingual | Python | GPU preferred | DOC-ONLY |
| **Qwen3-TTS** open weights | yes (self-host) | Apache-2.0 | GPU time | multilingual, voice design | Python | GPU | DOC-ONLY |
| Freesound | free account + API key | per-sound CC licences (CC0 / CC-BY / CC-BY-NC: NC not usable) | API rate limits | real recordings | REST with key | - | BLOCKED-NEEDS-USER for API; manual CC0 downloads possible |

## Image and video generation (AI)

| Tool | Free? | Licence / commercial | Quota | Res. / length | Watermark | API / MCP | Hardware | Consistency / motion | Status |
|---|---|---|---|---|---|---|---|---|---|
| **Wan 2.2** (TI2V-5B, I2V/T2V-A14B) open weights | yes (self-host) | Apache-2.0 code and weights | GPU time | 480p/720p, ~5 s clips (121 frames) | none when self-hosted | Python, ComfyUI, Wan2GP (has MCP) | 5B: ≥24 GB VRAM official; with Wan2GP offloading reported to run on less | best open motion; refs via I2V | BLOCKED-NEEDS-USER (free GPU account) |
| **Wan2GP / WanGP** v20 | yes | WanGP Community Licence 2.0: free use incl. companies, outputs may be sold, credit WanGP when selling/licensing an output; no reselling the tool. Models keep their own licences | GPU time | per model | none | web UI, CLI, **MCP interface** | NVIDIA ≥ 4-8 GB depending on model; AMD RDNA2+ supported (not integrated Vega-class with 496 MB) | many models in one place | BLOCKED-NEEDS-USER (run in Kaggle/Colab) |
| **LTX-Video / LTX-2** open weights | yes (self-host) | LTX-2 Community Licence: free under $10M annual revenue | GPU time | up to 4K claimed; short clips | none self-hosted | Python, ComfyUI | GPU | fast, synced audio in LTX-2 | DOC-ONLY |
| **HunyuanVideo 1.5** | yes (self-host) | Tencent community licence; excludes EU/UK/South Korea; check MAU clause | GPU | 720p | none | Python | GPU | good | DOC-ONLY |
| **FLUX.1 [schnell]** / **FLUX.2 [klein] 4B** | yes (self-host or ZeroGPU Space) | Apache-2.0 (schnell, klein 4B). FLUX.1/2 [dev] and klein 9B are non-commercial | ZeroGPU daily quota | up to ~1.5 MP | none | gradio_client to Spaces; Python | GPU | prompt-only consistency poor; Kontext-style editing better | BLOCKED-NEEDS-USER (HF token); anonymous quota exhausted from cloud IP |
| **Qwen-Image / Qwen-Image-Edit** | yes (Space or self-host) | Apache-2.0 | ZeroGPU quota | ~1.3 MP | none | gradio_client | GPU | Edit model keeps identity from a reference | BLOCKED-NEEDS-USER (HF token) |
| **HF ZeroGPU Spaces** | free account | depends on each model | docs (2026): ~2 min/day anonymous, ~5 min/day free account, 40 min PRO; sources disagree | per Space | none | gradio_client from this container | H200/A10G slices | - | TESTED: anonymous runs refused ("exceeded your ZeroGPU runs limit") on 2 Spaces → BLOCKED-NEEDS-USER |
| **Kaggle Notebooks** | free account; GPU needs phone-verified account | Kaggle terms; outputs ours | ~30 GPU h/week (floating), 12 h sessions; T4x2 or P100 | - | - | Kaggle API (`kaggle kernels push`) with the person's key | 2xT4 16 GB | - | BLOCKED-NEEDS-USER |
| **Google Colab** free | free account | Colab terms (free tier has usage restrictions and no guarantees; check current FAQ before running UIs) | unpublished, varies; T4 when available, ~12 h max | - | - | notebooks; no official headless API for free tier | T4 16 GB | - | BLOCKED-NEEDS-USER (interactive) |
| **Pollinations.ai** image API | free, anonymous | outputs usable per their terms (re-check); model is chosen by the service | anonymous: 1 image / 45 s per IP | asked 1280x720, got 1024x576 | **yes, logo watermark** even with `nologo=true` | HTTP GET; key from free signup removes limits | none local | prompt-only: poor (T2) | TESTED-LIMITED (T1, T2): fine for rough boards, not for delivery |
| **ChatGPT Images** (free plan) | free account, small unpublished daily limit | OpenAI terms assign output to the user (re-check current terms) | unpublished; secondary sources say 2-3/day free | up to 1536 px | C2PA metadata, no visible mark | **no free API** (API is paid); no integration available here | - | strong reference editing in the app | MANUAL ONLY: the person can generate in the app and drop files into `studio/library/` |
| **Open-Generative-AI** (Anil-matcha) | the UI is MIT; generation runs through **MuAPI, a paid API**; local mode only in the desktop app on the user's GPU or a remote Wan2GP | MIT (UI) | MuAPI credits | - | - | needs MuAPI key | desktop GPU | - | DISCARDED: cloud path is paid; local path needs a GPU the person does not have; also markets "no content filters" |
| Kling / Hailuo / Vidu / PixVerse / Dreamina free tiers | small daily credits | free tiers commonly watermark and often forbid commercial use (secondary sources; terms differ by plan and country) | daily credits | 5 s, 540-720p | usually yes | web only, no free API | - | strong motion | DISCARDED for production: watermark and/or non-commercial on free tier; manual use only after reading the terms |
| Google Flow / Veo free credits | ~50 credits/day (secondary sources) | Google terms; watermark status disputed by sources | daily | 8 s 720p | visible watermark reported on free in some regions + SynthID | web only | - | strong | DOC-ONLY, manual; re-check terms |
| Higgsfield | credits | - | - | - | - | MCP (paid) | - | - | DISCARDED (paid; the reason this method was rebuilt) |
| HeyGen media (via HyperFrames media-use) | 3 min voice/month free; others credits | - | - | - | - | - | - | - | DISCARDED for now (credit-limit 0); free local paths used instead |

## 3D generation
| Tool | Licence | Status |
|---|---|---|
| Hunyuan3D 2.0/2.1 | Tencent community licence; excludes EU/UK/South Korea, MAU gate | DOC-ONLY (Space RUNNING on ZeroGPU; needs HF token) |
| TRELLIS (Microsoft) | MIT | DOC-ONLY |
| Blender primitives / hand modelling | GPL app, outputs ours | TESTED-OK |

## Sources
- Installed provider skills (verified 2026-07-09/10 by their authors): `.claude/skills/alibaba-wan-video`,
  `ltx-2-video`, `tencent-hunyuanvideo`, `kokoro-tts`, `black-forest-labs-flux`, `ace-step`,
  `resemble-chatterbox`, `qwen3-tts`, `tencent-hunyuan3d`.
- Wan2GP licence: `LICENSE.txt` in https://github.com/deepbeepmeep/Wan2GP (read 2026-11-30, commit HEAD 4f8d5ed).
- Open-Generative-AI README: https://github.com/Anil-matcha/Open-Generative-AI (commit 1889781).
- Remotion licence: https://www.remotion.dev/docs/license and https://www.remotion.dev/docs/license/faq
- ZeroGPU: https://huggingface.co/docs/hub/spaces-zerogpu ; forum https://discuss.huggingface.co/t/what-is-the-free-zerogpu-quota-for-1-space/178610
- Kaggle/Colab quotas (secondary): https://gpuperhour.com/blog/free-cloud-gpus-and-credits ,
  https://research.google.com/colaboratory/faq.html
- LTX-2 licence: https://huggingface.co/Lightricks/LTX-2.3/blob/main/LICENSE
- Free video tiers (secondary, conflicting): https://fast.io/resources/best-free-ai-video-generators-2026/ ,
  https://aliteq.com/best-free-ai-video-generator
- ChatGPT free images (secondary): https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq
- Direct tests: `studio/tests/2026-11-30/REPORT.md`.
