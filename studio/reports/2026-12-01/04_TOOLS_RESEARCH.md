# Free 3D / generative production tools: research 2026-12-01

Status legend: **TESTED** (ran here), **VERIFIED-DOC** (licence/specs read at an official source),
**SECONDARY** (blogs/aggregators only), **UNVERIFIED**. "Free" means free to run on our own or a
free-tier machine indefinitely; temporary credits are not free.

## Humans, rigging, motion
| Tool | What | Licence (commercial) | Hardware | Status | Notes |
|---|---|---|---|---|---|
| **MPFB 2.0.18** (MakeHuman for Blender) | parametric humans, skins, hair, clothes, rigs incl. Rigify/game/CMU | code GPL-3 (tool only, not shipped); system assets **CC0** | CPU fine | **TESTED** | Built a dressed, rigged human in 4 s; turnaround 13 s/view at 540x960. Weak: generic faces, helmet-like hair cards, limited wardrobe (21 clothes, 10 hair) |
| **CMU mocap** (FBX mirror on Hugging Face `gbionics/cmu-fbx`) | 2,548 clips, no fingers | CMU terms: usable in commercial products, data not resold (SECONDARY quote of CMU) | - | **TESTED** | Retargeted walk to MPFB after fixing T-pose vs A-pose alignment; neck/head excluded |
| Mixamo | auto-rig + mocap library | free with Adobe account; royalty-free use (UNVERIFIED here) | web | not used | needs the person's Adobe account |
| **UniRig** (VAST) | automatic rigging of any mesh | code MIT; check weights on HF | GPU | SECONDARY | useful for image-to-3D props/creatures |
| **MoMask** | text-to-motion | code MIT; SMPL dependency is **non-commercial** | GPU | SECONDARY | SMPL licence blocks commercial use unless replaced |
| HY-Motion 1.0 (Tencent) | text-to-motion | Tencent community licence; EU/UK/KR excluded, MAU cap (SECONDARY) | GPU | SECONDARY | check territory before use |
| GVHMR / WHAM / FlowHMR | video → motion | weights research/non-commercial | GPU | SECONDARY | **not usable** for monetised work |
| video2mocap + NVIDIA GEM-X | video → BVH/FBX, "licence-clean by default" (its claim) | Apache-2.0 / NVIDIA Open Model Licence (UNVERIFIED) | GPU | UNVERIFIED | the person could act out motions on a phone camera; verify licence first |
| Blender IK / Rigify / NLA | hand-keyed acting, foot locking, layering | GPL app, outputs ours | CPU | partly TESTED | facial rig in MPFB exists (oris/levator bones); expressions not yet animated |

## 3D assets, materials, light
| Tool | Licence | Status | Notes |
|---|---|---|---|
| **Poly Haven** models, PBR textures, HDRIs | **CC0** (polyhaven.com/license) | **TESTED** | `polyhaven_fetch.py`; brick, cobblestone, 7 props, 3 HDRIs used |
| ambientCG | CC0 | VERIFIED-DOC (well known) | more PBR materials |
| Quaternius / Kenney | CC0 | known | stylised low-poly: only as a deliberate style |
| **TRELLIS.2-4B** (Microsoft) image → 3D with PBR | weights + code **MIT** (HF model card); nvdiffrast/nvdiffrec own licences | VERIFIED-DOC | GPU; ~100 s/asset on RTX 5090 (community) |
| Hunyuan3D 2.0/2.1 | Tencent community licence; EU/UK/KR excluded; MAU gate | VERIFIED-DOC (installed skill) | GPU |

## Image / video generation (free GPU required)
| Model | Licence | VRAM | Status | Fit |
|---|---|---|---|---|
| **Wan 2.2** TI2V-5B / I2V-A14B; **Wan 2.2 Animate** | Apache-2.0 | 5B: 24 GB official, 8 GB with offload (Wan2GP); 14B ≥ 24-80 GB | VERIFIED-DOC (skill) | i2v from our renders; Animate = character image + driving video |
| VACE / Phantom (reference-to-video) | UNVERIFIED | UNVERIFIED | SECONDARY | subject consistency from reference images |
| FramePack | UNVERIFIED (reported Apache) | ~6 GB | SECONDARY | long clips on small GPUs |
| LTX-2 | community licence, free < $10M revenue | GPU | VERIFIED-DOC | fast, audio-video |
| HunyuanVideo 1.5 | Tencent community licence (territory) | GPU | VERIFIED-DOC | |
| SkyReels V2 | contested (Skywork licence vs Apache) | 40 GB+ | SECONDARY | |
| Stable Video Diffusion | Stability community licence (commercial < $1M revenue, UNVERIFIED current) | GPU | UNVERIFIED | older, short clips |
| **Qwen-Image / Qwen-Image-Edit** | Apache-2.0 | ~20B, GPU | VERIFIED-DOC | style keys and reference sheets |
| FLUX.1 schnell / FLUX.2 klein 4B | Apache-2.0 (dev variants non-commercial) | GPU | VERIFIED-DOC | |
| ComfyUI | GPL-3 | GPU | known | graph runner for all of the above on Kaggle/Colab |
| Wan2GP | WanGP Community Licence 2.0 (credit when selling outputs) | 4-8 GB+ | VERIFIED-DOC | MCP + headless queue |

## Render speed (Blender) - measured and options
| Setup | Measured |
|---|---|
| Cycles CPU, 16 samples, full GI, 1080p, alley set + MPFB human | ~63 s/frame |
| Cycles CPU, 8 samples, Fast GI (AO 1 bounce), adaptive 0.05, 1080p | ~27 s/frame alone; ~33 s with other jobs |
| EEVEE | fails here (no GPU/EGL) |
Options ranked by expected gain (not yet measured here): GPU Cycles/OptiX on a free T4 (Kaggle/Colab,
typically an order of magnitude faster than 4 CPU cores; to be measured) → EEVEE on a GPU machine →
persistent data + instancing + texture size limits → render passes and layer reuse (static sets once,
characters per frame) → denoise at lower samples. Distributed rendering on free tiers: Kaggle/Colab
sessions are per account; running several accounts would breach terms - not proposed.

## Sources
UniRig https://github.com/VAST-AI-Research/UniRig · MoMask https://github.com/EricGuo5513/momask-codes ·
HY-Motion https://arxiv.org/html/2512.23464 · MPFB https://www.cgchannel.com/2025/03/check-out-open-source-blender-character-generation-plugin-mpfb-2/
and extensions.blender.org (mpfb 2.0.18, GPL-3.0-or-later) · CMU FBX https://huggingface.co/datasets/gbionics/cmu-fbx ·
CMU terms https://github.com/una-dinosauria/cmu-mocap/blob/master/READMEFIRST.txt ·
video2mocap https://github.com/freddysae0/video2mocap · FlowHMR https://studio.aifilms.ai/blog/flowhmr-open-source-3d-human-motion-capture-video ·
TRELLIS.2 https://huggingface.co/microsoft/TRELLIS.2-4B · video model overview (secondary)
https://builderai.tools/blog/best-open-source-video-generation-stack-2026 · Poly Haven https://polyhaven.com/license
