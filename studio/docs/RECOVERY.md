# Recovering the studio in a new session

Cloud containers start empty except for the git checkout. Everything needed to resume is in the repo.

## 1. Rebuild the tools (about 1-4 minutes)
```bash
bash scripts/setup.sh          # research tools + gate tests
bash scripts/setup_studio.sh   # Kokoro (kokoro-onnx), faster-whisper, Blender 5.3, HyperFrames CLI, studio tests
```
Skills are files in `.claude/skills/` (no install needed). To refresh the third-party ones at their
pinned commits: `bash scripts/install_skills.sh` (bump pins on purpose only).

## 2. Find where work stopped
```bash
cat research/STATUS.md
python3 studio/scripts/checkpoint.py status
python3 studio/scripts/checkpoint.py next
```
Then ask the `studio-director` agent for the session plan.

## 3. What is in git and what is not
| In git | Not in git (regenerate) |
|---|---|
| stage files, state.json, storyboards, scripts, HyperFrames/Remotion source, .blend files, words.json, captions, edit YAMLs, final masters under ~50 MB | Blender PNG/EXR frame sequences, node_modules, model caches (~/.cache), HF downloads, intermediate renders |
Large finished masters: keep the latest master per aspect in `assets/renders/`; delete superseded takes
before committing. If a file is over 50 MB, keep it out of git and record its path and checksum in
`11_edit.md` (GitHub rejects files over 100 MB).

## 4. Commit often
After each closed stage: commit with the stage name (`git add studio/episodes/<slug> && git commit -m
"<slug>: storyboard done"`) and push to the working branch. A session can end at any time.
