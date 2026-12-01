# Gap map (updated 2026-12-01)

The reference skill was provided on 2026-12-01 and read in full. It cites six files that were not
included. Each was implemented here as our own work, never presented as a recovered original:

| Cited (not provided) | Ours |
|---|---|
| references/replication-troy.md | references/worked-example.md |
| references/style-3d.md | references/style-3d.md |
| references/scriptwriter.md | references/scriptwriter.md |
| references/scene-planning.md | references/scene-planning.md |
| scripts/zack_edit.py | studio/scripts/edit_map.py |
| scripts/assemble_oneshot.sh | studio/scripts/assemble.py (with `edit_map`) |

Paid dependencies replaced: Higgsfield MCP (sandbox, job polling, media upload) → this container +
manifest.py; Seedream v5 Pro (stills, sheets) → Blender + MPFB renders (tested) or Qwen-Image / FLUX
schnell on a free GPU (pending); Gemini Omni (video blocks) → Blender animation (tested) or Wan 2.2 /
LTX on a free GPU (pending); Seed Audio (voice, cloning) → Kokoro (tested), Chatterbox / Qwen3-TTS on
GPU (pending; cloning only of the person's own voice with consent).

Full comparison: `studio/reports/2026-12-01/03_SKILL_COMPARISON.md`.
