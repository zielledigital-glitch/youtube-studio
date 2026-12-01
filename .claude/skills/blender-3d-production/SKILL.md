---
name: blender-3d-production
description: The studio's Pipeline A toolkit - build rigged, dressed humans with MPFB (CC0 MakeHuman assets), render turnarounds, retarget CMU mocap onto them, dress sets with Poly Haven CC0 models/PBR/HDRIs, light and shoot multi-camera shots, and render with Cycles (CPU here, GPU on free notebooks) using measured speed settings. Use for character sheets, environment builds, 3D shots and render optimisation in studio/episodes or studio/tests.
---

# Blender 3D production (Pipeline A)

All tools free; assets CC0 or CMU (commercial use allowed, data not resold). Blender 5.3 portable is
installed by `bash scripts/setup_studio.sh --3d`, which also installs MPFB 2.0.18 and the MakeHuman
CC0 system assets.

## Steps and scripts
| Step | Command | Measured (4 CPU cores) |
|---|---|---|
| Character from spec | `blender -b -P studio/scripts/blender/build_human.py -- build.json out.blend` | 4 s |
| Turnaround sheet | `blender -b char.blend -P studio/scripts/blender/turnaround.py -- out_prefix hdri.hdr 32 540 960` | ~13 s/view at 540x960 |
| Mocap retarget | `from retarget_cmu import retarget; retarget(rig, "07_01.fbx", skip=("neck01","head"))` | 79 frames in ~15 s |
| Assets | `python3 studio/scripts/polyhaven_fetch.py model|texture|hdri <id>` | seconds |
| Shot scene | see `studio/tests/2026-12-01/pipelineA/shot_alley.py` (set, lights, 4 cameras with markers) | - |
| Render 1080p | Cycles CPU 8 spp + Fast GI (`FAST_GI=1`) | ~27-33 s/frame |

## Rules learned in testing
- **Rest-pose mismatch breaks arms.** CMU is T-pose, MPFB is A-pose: align rest directions before
  applying rotation deltas (done in `retarget_cmu.py`). Map neck/head separately; drive look-at by keys.
- Hide the HDRI from camera rays (Light Path mix) or it becomes a visible, changing backdrop.
- Close every set: no visible ends of planes; extend walls above frame; add a far wall.
- Contact shadows and props near the walls make a set feel used; empty floors read as "CG".
- 9:16 needs its own cameras.
- Keep 30 fps when 3D is cut with other material.

## Known weaknesses (Pipeline A as tested)
- Faces: MPFB faces are generic and expressions were not animated in the test; facial animation needs
  the face rig poses (oris/levator/orbicularis bones) or shape keys keyed per beat.
- Hair: card hair reads as a helmet in close-up; prefer short or covered hair, or model hair per hero.
- Wardrobe: 21 CC0 garments; period costumes need modelling (or image-to-3D on a GPU, then retopo).
- Hands: CMU has no finger motion; hand poses must be keyed for interactions.
- Speed: CPU-only is ~30 s/frame at 1080p; a 60 s Short ≈ 15 h. Production needs a GPU notebook.

## Speed levers (in order to try)
GPU Cycles (OptiX/CUDA on Kaggle/Colab T4) · EEVEE on GPU · persistent data · lower samples + OIDN ·
Fast GI · adaptive threshold 0.05 · limit bounces · texture size 2k max · instancing for crowds/shelves ·
render static backgrounds once as plates and characters as a separate layer · lower resolution only for
previews, never for delivery.
