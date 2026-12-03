# 3D upgrade research (2026-12-02): characters, faces, hair, capture, assets

Builds on `studio/reports/2026-12-01/04_TOOLS_RESEARCH.md`. Status: TESTED (ran here) · VERIFIED-DOC ·
SECONDARY (blogs/aggregators) · UNVERIFIED.

## Characters
| Option | Licence | Status | Verdict |
|---|---|---|---|
| **MPFB 2 + MakeHuman CC0 assets** | GPL tool; CC0 assets | **TESTED** | Kept. Improved today: identity morphs (jaw, cheekbones, nose, head shape) applied before fitting; 34 FACS-like **expression units as shape keys**; brows/lashes follow the face; skin pores/SSS/roughness tuned. Limits: base topology and textures still read "game character" in close-up |
| CharMorph (MB-Lab successor) | GPL-3 code; base characters CC0 or CC-BY (per character) | SECONDARY | Candidate: more stylised base meshes with facial rig; test one base next; check each base's licence |
| MB-Lab | data assets AGPL-3, discontinued | SECONDARY | Discard |
| Blender Studio open-movie characters | CC-BY (typical for Blender Studio; not verified today) | UNVERIFIED | Possible reference rigs; attribution needed; check per asset |
| Human Generator, Character Creator, MetaHuman | paid or engine-locked | - | Not used |

## Faces and performance capture (free)
| Option | Licence | Status | Notes |
|---|---|---|---|
| **MPFB expression units (shape keys)** + `expressions.py` (6 mixes, gaze, blinks) | GPL tool / CC0 data | **TESTED** | Surprise, fear, joy read clearly; worry/curiosity subtle; no wrinkle maps |
| SyncRig (video → mocap, MediaPipe) | Apache-2.0 | SECONDARY | The person could act a scene on a phone; Rigify support not confirmed |
| Mocapy (video → BVH + facial morph sidecar) | UNVERIFIED | SECONDARY | BVH import path fits our retargeter |
| BlendArMocap (MediaPipe → Rigify) | GPL | SECONDARY | Unmaintained by its author |
| MediaPipe models | Apache-2.0 (Google) | VERIFIED-DOC (well known) | CPU-friendly; usable in this container |
| SMPL-based (GVHMR, WHAM, FlowHMR) | non-commercial | - | Not usable for monetised work |

## Assets
| Library | Licence | Status |
|---|---|---|
| Poly Haven | CC0 | TESTED (set, props, lantern, caged lamp, HDRI) |
| ambientCG | CC0 | VERIFIED-DOC (known) |
| BlenderKit | free assets under Royalty-Free (commercial OK, no resale in same form) or CC0; download needs a free BlenderKit account and its add-on | SECONDARY (official docs pages) - needs the person's free account |
| Kenney / Quaternius | CC0, stylised low-poly | only for deliberate styles |
| Blender built-in hair curves + Geometry Nodes hair assets | GPL app | not yet tested (hair cards still the bottleneck in close-ups) |

## Generative finishing (hybrid, Pipeline C) - still blocked by GPU access
Wan 2.2 (Apache-2.0) VACE / Animate on our Blender renders: keeps camera, layout and identity from 3D and
can add skin/hair/cloth realism; risk: identity drift and flicker; must be tested on the same shots.
TRELLIS.2 (MIT) for one-off props; Hunyuan3D (territory/MAU-restricted licence) not preferred.

Sources: [VIPER](https://github.com/Daniel-W-Blender-Python/VIPER-Blender-Facial-Motion-Capture) ·
[SyncRig](https://github.com/ryoyaks/SyncRig) · [Mocapy](https://github.com/justinjohn0306/Mocapy) ·
[BlendArMocap](https://github-redirect.dependabot.com/cgtinker/BlendArMocap) ·
[CharMorph docs](https://charmorph-docs.readthedocs.io/en/main/Introduction.html) ·
[CharMorph (CGChannel)](https://www.cgchannel.com/2025/03/check-out-new-open-source-3d-character-generator-charmorph/) ·
[MB-Lab licence](https://mb-lab-docs.readthedocs.io/en/latest/license.html) ·
[BlenderKit licences](https://www.blenderkit.com/docs/licenses/) · [BlenderKit FAQ](https://www.blenderkit.com/docs/licenses/licensing-faq/)
