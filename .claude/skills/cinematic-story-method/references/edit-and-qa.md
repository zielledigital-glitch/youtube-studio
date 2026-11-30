# Edit, export and QA

## Edit (video-editor)
- Assemble in HyperFrames (one root composition, one scene per sub-composition) or with
  `studio/scripts/assemble.py` (ffmpeg) when all shots are already rendered clips.
- Cut on action or on the word. Hold the hook frame long enough to read (≥ 0.6 s).
- Transitions: cut by default; match cut for clue→answer; whip for place change; dip to black only
  for time jumps; dissolve almost never in Shorts.
- Captions burned in for Shorts; sidecar (.srt) plus burned for long form only if the style calls for it.

## Export
| Deliverable | Spec |
|---|---|
| 16:9 | 1920x1080, 30 fps, H.264 High, CRF 18, yuv420p, AAC 48 kHz 192 kbps, -14 LUFS |
| 9:16 | 1080x1920, same codec settings |
| Thumbnail | 1280x720 JPG/PNG < 2 MB (16:9); Shorts use a frame chosen in YouTube |
Verify with `ffprobe` and record in 11_edit.md.

## QA checklist (quality-assurance) - fail on any item
1. Accuracy: every claim in 03_factcheck.md is resolved; nothing new was added after fact check.
2. Originality: no character, design, script line, thumbnail, voice or music taken from another
   creator; reference-media-analysis notes kept as direction, not copies.
3. Continuity: characters on-model (compare against library sheets), props and light states match the
   board, screen direction kept.
4. Motion: validate_storyboard.py passes; watch for frozen frames > 1.5 s that were not intended.
5. Technical: resolution, fps, duration, no black frames at head/tail, audio -14 LUFS ±1, true peak
   ≤ -1, captions in sync (spot-check 5 words), no AI artifacts on hands/faces/text in frame.
6. Policy: 14_monetization.md verdict is "ok" (reused/inauthentic, AI disclosure for realistic
   content, violence level, kids risk, music rights).
7. Packaging matches content: the title and thumbnail promise is paid off in the video.
Write the result in 15_qa.md; fixes go back to the owning stage with `checkpoint.py reopen`.
