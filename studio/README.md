# Studio

Infrastructure for producing faceless animated videos with free and open-source AI tools, for any of
the 42 researched concepts (not one niche). Built 2026-11-30. **No channel, no official episode, no
publication.** The person approves concept and creative direction first.

| Path | What |
|---|---|
| `PIPELINE.md` | The 17 stages, owners, gates, checkpoint commands |
| `scripts/checkpoint.py` | Episode state machine (survives sessions) |
| `scripts/validate_storyboard.py` | Storyboard gates, including the anti-slideshow rule |
| `scripts/transcribe.py`, `scripts/captions.py` | Word timings (faster-whisper) → styled, synced captions from the script text |
| `scripts/sfx_synth.py` | Original procedural SFX and beds |
| `scripts/assemble.py` | FFmpeg edit: clips, crossfades, reframing, narration, SFX, ducked music, captions, -14 LUFS |
| `scripts/new_library_item.py` | New character / environment / voice / style / reference entry |
| `scripts/blender/scene_test.py` | Headless Blender scene + camera animation example |
| `templates/episode/` | Stage files 00-15, storyboard YAML, credit guard |
| `library/` | Reusable characters, environments, voices, styles, references, SFX, music |
| `cloud/` | Free-GPU notebook (Wan2GP on Kaggle/Colab) - untested until the person's account exists |
| `episodes/` | Productions (empty) |
| `tests/` | `test_studio.py` + dated technical test runs with REPORT.md |
| `docs/TOOLS.md` | Tool matrix: free?, licence, quota, watermark, API/MCP, hardware, status |
| `docs/SKILLS.md` | Installed skills by area, sources, licences, dependencies |
| `docs/USER-ACTIONS.md` | What only the person can do (free accounts/tokens) |
| `docs/RECOVERY.md` | How a new session rebuilds tools and finds where work stopped |

Agents: `.claude/agents/` (24). Method: `.claude/skills/cinematic-story-method/`.
