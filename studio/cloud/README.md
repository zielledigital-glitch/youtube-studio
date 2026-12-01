# Cloud GPU runners (free tiers)

Heavy generation (AI video, AI images with reference editing, music models, long Blender renders) does
not run on the person's PC and is slow on this CPU container. These notebooks run on free GPUs under the
person's own account. Status: **UNTESTED** until the person completes `studio/docs/USER-ACTIONS.md`.

| File | What | Where |
|---|---|---|
| `wan2gp_free_gpu.ipynb` | Wan 2.2 TI2V-5B / I2V and other WanGP models; web UI via Gradio share link, or headless `--process` | Kaggle (GPU T4x2/P100) or Colab (T4) |
| `blender_gpu_render.ipynb` | Cycles GPU render of packed .blend shots (Pipeline A speed fix) | Kaggle or Colab |
| `wan2gp_jobs/` | Exported WanGP job JSON/ZIP files, versioned so a shot can be regenerated | repo |

Rules: no tokens inside notebooks; record every run (date, GPU, model, settings, seconds, quota used)
in the episode's `08_animation.md`; stop sessions when done to save the weekly quota.
