# Technical tests · 2026-11-30

Environment: Claude Code cloud container, 4 CPU cores, ~15 GB RAM, **no GPU**, Python 3.13, Node 22,
FFmpeg 6.1.1. Content is neutral and original (a lighthouse, a small robot, a test logbook). No episode
of any channel concept was produced.

**Real cost of every test: $0.** No credits, no paid API, no trial, no TubeLab call. Times are wall-clock
in this container and include CPU contention where two jobs overlapped (noted).

Outputs are in `out/`. Large intermediates (Blender PNG frames, Remotion `node_modules`) are not
committed; the scripts regenerate them.

| # | Test | Tool | Result | Time | Quality / limits found |
|---|---|---|---|---|---|
| T1 | Image generation (cloud, no account) | Pollinations.ai anonymous | WORKS, LIMITED · `out/poll_lighthouse.jpg` | 4 s | Asked 1280x720 + `model=flux` + `nologo=true`; got **1024x576**, EXIF says model **SANA**, **logo watermark** bottom-right. Rate limit **1 image / 45 s per IP** (HTTP 402 `FREE_LIMIT`). OK for rough boards, not for delivery |
| T2 | Character consistency (prompt + fixed seed, 3 poses) | Pollinations | FAILS the goal · `out/char_sheet_pollinations.jpg` | ~5 s/img + 45 s waits | Eye count 2→3→1, teal body ignored, antenna count varies, background ignored. Text-only prompting cannot hold a character |
| T2b | Image generation on HF ZeroGPU, anonymous | FLUX.1-schnell Space via gradio_client | BLOCKED | <5 s | `You have exceeded your ZeroGPU runs limit. Authenticate with a Hugging Face token` on the first call: anonymous quota of the shared cloud IP is used up. Needs the person's free HF token |
| T3 | Image-to-video, anonymous | `multimodalart/wan2-1-fast` Space (Wan 2.1 I2V) | BLOCKED | <5 s | Same ZeroGPU refusal. Confirms the block is account-level, not one Space |
| T4 | 2D animation + camera (16:9) | HyperFrames 0.10.2, SVG rig + GSAP | WORKS · `out/t04_hf_2d_1080p.mp4` | render 17-18 s for 8 s of 1080p30 | `check`: 0 errors, 2 warnings (fixed one). Rig blink/wave/tilt/antenna; 3-layer parallax; push-in. Character identical in every frame. Software GL (no WebGL) still fine for 2D |
| T4b | Same scene, 9:16 | HyperFrames | WORKS after fix · `out/t04b_hf_2d_vertical_1080x1920.mp4` | 18 s | The 16:9 camera path pushed the robot **out of frame** in 9:16. Re-blocked the camera; now centred. Lesson in the method: block each aspect separately |
| T4c | Motion graphics (React), 16:9 + 9:16 from one component | Remotion 4.0.548 | WORKS · `out/t04c_remotion_1080p.mp4`, `out/t04d_remotion_vertical.mp4` | npm install 17 s (242 packages); render 29 s (first, incl. bundling) and 13 s for 5 s of video | QA found a layout defect of ours: the stamp covers the last log line. Not fixed (engine test only); noted as an example for QA |
| T5 | 3D animation | Blender 5.3.0 headless, Cycles CPU, 8 samples + denoise | WORKS · `out/t05_blender_cycles_1080p.mp4` | probe 960x540: 6 s/frame; **48 frames 1920x1080: 729 s (~15 s/frame)** with other jobs running | Rotating spot "beam", emissive lamp, water. A 10 s shot at 30 fps ≈ 75 min on this CPU: fine for previews, too slow for volume → free GPU notebook for long renders |
| T5b | EEVEE (fast raster) | Blender | FAILS here | - | No GPU: Vulkan unavailable; with Mesa EGL installed → `EGL_BAD_MATCH`. EEVEE needs a GPU machine |
| T6 | Camera movement | Blender (dolly-in + 35° orbit), GSAP (push-in + parallax), FFmpeg zoompan on a still | WORKS · T5, T4, `out/t06_still_pushin_1080p.mp4` | zoompan: 5 s 1080p in 8 s | zoompan on a 1024 px source upscaled to 4K before cropping avoids jitter; the source resolution still limits sharpness |
| T7 | Narration EN + PT | Kokoro-82M via `hyperframes tts` (kokoro-onnx 0.6.1) | WORKS · `out/t07_narr_en_kokoro.wav` (bm_george), `out/t07_narr_pt_kokoro.wav` (pm_alex) | EN 8.64 s audio in 22 s (first run, downloads a 338 MB model); PT 6.19 s in 7 s | The `kokoro` torch package **fails to build** on Python 3.13 here (Cython error in a dependency); `kokoro-onnx` works. EN pace 2.3 words/s |
| T8 | Audio sync (word timings) | faster-whisper 1.2.1, `small`, int8, CPU | WORKS · `out/*_words.json` | model load 8.2 s; EN 4.9 s for 8.6 s audio; PT 4.1 s | EN transcript exact. PT: "cento e doze degraus" came back as "112°C" (cannot tell whether Kokoro's PT pronunciation or ASR caused it). Library bug: `av` 19 rejects `metadata_errors=`; workaround = decode with ffmpeg first (`studio/scripts/transcribe.py`) |
| T9 | Sound effects | `studio/scripts/sfx_synth.py` (procedural, ours) | WORKS · `studio/library/sfx/*.flac` | 10 sounds in 3 s | Clean, licence-free, stylised (ocean, wind, whoosh, riser, hit, chime, heartbeat, drone, clock, room tone). Not a substitute for recorded Foley realism |
| T10 | Captions synced to voice | `studio/scripts/captions.py` | WORKS · `out/t08_*_shift.ass` | <1 s | Script text + whisper times: the PT caption shows "cento e doze degraus" correctly despite T8. Karaoke highlight on the active word; no overlaps |
| T11 | Edit (3 engines + transitions + mix) | `studio/scripts/assemble.py` (FFmpeg) | WORKS · `out/t12_integration_169_1080p.mp4` (EN), `out/t12b_integration_916_1080x1920.mp4` (PT) | 9 s per master | Blender 3D → still push-in → 2D rig, 0.4 s crossfades, ocean + whoosh + chime, drone music ducked under narration, burned captions. 9:16 needed `anchor_x: 0.72` to keep the lighthouse in frame |
| T12 | MP4 render + 1080p export | FFmpeg / HyperFrames / Remotion | WORKS | - | Masters: H.264 High, 1920x1080 and 1080x1920, 30 fps, AAC 48 kHz stereo; loudness **-13.9 / -14.1 LUFS, peak -1.0 dBFS** (target -14 / -1) |
| T13 | Studio tooling tests | `studio/tests/test_studio.py` | 13/13 PASS | 8 s | checkpoint order, template guard, skip/approve rules, credit guard, storyboard gates, caption alignment, SFX, 9:16 assembly |

## Not tested (and why)
| Item | Why | What unblocks it |
|---|---|---|
| Wan 2.2 / Wan2GP image-to-video and text-to-video | needs a GPU; anonymous ZeroGPU refused; Kaggle/Colab need the person's account | `studio/docs/USER-ACTIONS.md` steps 1-3, then `studio/cloud/wan2gp_free_gpu.ipynb` |
| Reference-based character consistency (Qwen-Image-Edit / FLUX Kontext) | same ZeroGPU block | HF token (step 1) |
| ACE-Step music, Chatterbox/Qwen3-TTS voices, Hunyuan3D | GPU | Kaggle/Colab |
| ChatGPT Images | no free API; the app is manual | the person generates in the app and saves files to `studio/library/` |
| Open-Generative-AI | cloud path is the paid MuAPI | discarded (see TOOLS.md) |

## Quotas used
Pollinations: 4 anonymous images. Hugging Face ZeroGPU: 0 (refused). TubeLab: 0 calls. No account of the
person was used.
