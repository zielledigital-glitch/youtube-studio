# Gap map: credit-based method → free stack

Status on 2026-11-30: the referenced "Zack-d-fimls-skill.md" was **not available** (not in the
repository, not in session uploads). The person described it as depending on the Higgsfield MCP and
credit-consuming models, and mentioning references and scripts that may be missing. The table below
maps each stage the person listed to what replaced it here. When the file is provided:
1. list every reference/script it names;
2. mark each as "covered by <file>", "new: needs implementing" or "not applicable (paid)";
3. implement the missing ones as **our own** files, never presented as the originals.

| Stage | Credit-based dependency (as described) | Free replacement here | Status |
|---|---|---|---|
| Topic research | (unknown) | youtube-niche-finder-free, yt-viral, TubeLab free reads | in place |
| Curiosity loops, hooks | (unknown) | references/research-and-hooks.md, yt-script | in place |
| Script | (unknown) | references/script-craft.md, genres.md, yt-script | in place |
| Storyboard / scene planning | (unknown) | 04_storyboard.yaml + validate_storyboard.py | in place, tested |
| Character sheets | Higgsfield image models (credits) | code rigs, Blender models, AI reference packs via free GPU | code/Blender tested; AI pack pending GPU access |
| Visual consistency | Higgsfield reference/character features (credits) | rigs/models; reference-based editing on free GPU | partial |
| Camera direction | Higgsfield camera presets (credits) | storyboard-and-camera.md; GSAP/Blender/ffmpeg moves | in place, tested |
| Animation | Higgsfield video models (credits) | HyperFrames, Remotion, Blender; Wan 2.2/LTX on free GPU | 2D/3D tested; AI video pending |
| Narration | (unknown, likely paid TTS) | Kokoro via hyperframes tts | tested |
| Sync | (unknown) | faster-whisper + captions.py | tested |
| Edit | (unknown) | HyperFrames assembly, ffmpeg assemble.py | tested |
| QA | (unknown) | edit-and-qa.md checklist, generated-media-qa, media-qc-delivery | in place |

Scripts written for this studio (ours, not reconstructions): `studio/scripts/checkpoint.py`,
`validate_storyboard.py`, `captions.py`, `transcribe.py`, `sfx_synth.py`, `assemble.py`,
`new_library_item.py`, `blender/scene_test.py`.
