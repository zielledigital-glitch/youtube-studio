# Animation routing (free tools only)

Pick the engine per shot in the storyboard (`engine:`). Status of each tool is in
`studio/docs/TOOLS.md`; measured numbers in `studio/tests/2026-11-30/REPORT.md`.

| Engine | Best for | Runs where | Status 2026-11-30 |
|---|---|---|---|
| `hyperframes` | 2D scenes from SVG/HTML rigs, parallax, kinetic type, captions, maps, motion graphics, final assembly | this cloud container (CPU, Chromium) | tested: 8 s 1080p rendered in 17-18 s |
| `remotion` | same family as HyperFrames in React; data/maps (remotion-maps), when a React component library helps | cloud container | installed skills; render test in REPORT |
| `blender` | 3D sets, props, characters with armatures, real camera moves, light | cloud container CPU (Cycles); a free GPU notebook for long renders | tested: Cycles CPU ≈20 s/frame at 1080p, 8 samples |
| `still_move` | painterly still + camera move (push, pan, parallax split) | ffmpeg / hyperframes, cloud container | tested: 5 s 1080p in 8 s |
| `i2v` | AI image-to-video (Wan 2.2 TI2V-5B / I2V, LTX-Video) for organic motion: water, smoke, cloth, faces | free GPU: Kaggle / Colab notebook (Wan2GP) or HF ZeroGPU with the person's token | pending: needs the person's account (docs/USER-ACTIONS.md) |
| `t2v` | AI text-to-video, last resort (least control) | same as i2v | pending |

## Rules of thumb
- Recurring characters: code rig or Blender, not t2v.
- AI video clips: 2-5 s each, generated from an approved still (i2v), never as the only motion source
  of a long video. Plan 3 takes per accepted shot; log seed/prompt/model in 08_animation.md.
- Long renders (Blender > 200 frames, i2v batches) go to a free GPU notebook; the container is for
  previews, 2D, assembly and short 3D.
- Every engine writes 1080p (1920x1080 or 1080x1920) at 30 fps (Blender 24 → conform in edit or set 30).
- Keep project files (HTML, .blend, notebooks) in the episode folder; large renders follow
  docs/RECOVERY.md.

## Hybrid shots that avoid the slideshow look
1. AI still → split into 3 depth layers (foreground/mid/background) → parallax in hyperframes.
2. Blender set + 2D character rig composited in hyperframes.
3. AI i2v clip for the organic element (sea, fog) under a code-drawn foreground.
4. Motion graphics (maps, ledgers, timelines) as their own animated shots, not overlays on stills.
