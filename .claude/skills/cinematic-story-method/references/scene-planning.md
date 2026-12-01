# Scene planning (our implementation; the reference skill's scene-planning.md was not provided)

## §1 Blocks
Split the narration timeline into blocks of ~10 s (N = ceil(duration / 10)). A block is the unit of
rendering, retry and continuity. Block joins land on sentence ends where possible.

## §2 Shot list per block
Line format (also stored in 04_storyboard.yaml):
`[t0-t1] SIZE/ANGLE · subject + action · camera move · highlight (if any) · assets (ids) · sfx`
Rules
- Vary size or angle on every cut. Never two cuts in a row at the same size.
- At least one MACRO / detail shot per Short; one cutaway or in-world explanation per mechanism beat.
- One light "gag" or surprise beat per Short (a deadpan reveal, an object that behaves unexpectedly).
- Every shot names its assets; anything on screen twice or more is on the roster.
- Highlights are in-world shapes (glow outlines, dashed trajectories, impact flashes), never words.
  Colour grammar is the series' own (set in the style formula), not borrowed.

## §3 Pace by genre (cuts per 10 s; starting points to test, not laws)
| Genre / format | Cuts per 10 s | Notes |
|---|---|---|
| Explainer Short (reference style) | 6-9 | the reference skill's figure; ~1.1-1.6 s per shot |
| Story Short | 4-6 | hold reactions 1.5-2.5 s |
| Psychological horror Short | 2-4 | long holds, slow push, stillness before the turn, then 1-2 fast cuts |
| Mystery Short | 4-6 | inserts on clues; match cut clue → solution |
| Long form (8-20 min) | 2-5 average | vary by chapter: 6-8 in action, 1-3 in dread or awe |
Retention-analyst checks the first 3 s: ≥ 2 visual changes in Shorts.

## §4 Edit grammar
- Zoom punch: 1.00 → 1.06-1.10 over 0.3-0.5 s on a reveal, a highlight appearing or the kicker; hold;
  ease back. 3-6 per Short; 0-2 per minute in long form. `edit_map.py` `punch`.
- Shake: ±0.6-1.2% of frame, 0.2-0.35 s, damped, at physical impacts and optionally at block joins.
  Never in horror dread passages (it breaks stillness). `edit_map.py` `shake` (stays < fps/2 Hz).
- Narration over picture from t=0; diegetic SFX ducked under the voice; music under -18 dB.
- Cut on the stressed word or 2-4 frames before it. No dead air > 1 s unless it is a planned silence.
- Trim the master to narration end + 0.3-0.5 s (Shorts) and loop the last frame toward the first when
  the story allows.

## §5 Generative block prompt template (Pipeline B/C, free GPU)
```
[STYLE FORMULA - byte-identical from style-3d.md for this series]
Aspect {9:16|16:9}. Duration {n}s. Characters only emote and gesture; they do NOT talk.
Audio: none (sound is added in edit).
Shots (timecoded):
00.0-01.4 {SIZE/ANGLE}: {subject} {action}. Camera: {move}.
01.4-02.6 ...
Continuity: {character id} wears {costume state}; {prop id} is {state}.
NEGATIVE: text, letters, logos, watermark, extra limbs, extra fingers, deformed hands, face morphing,
style change, flicker, camera cut mid-shot, cartoon, flat lighting.
```
Open video models follow multi-cut lists poorly; for them generate ONE shot per job (3-5 s) and cut in
edit. Record seed, model, steps, resolution, time and result in `manifest.json` attempts.

## §6 Retry ladder (any engine)
1. Re-run the same setup with a new seed (x2).
2. Reword: soften violence tokens, avoid tight close-ups of distressed faces, simplify the action (x2).
3. Re-stage: different shot size or angle that tells the same beat.
4. Never drop a block or leave a gap. After 8 failed attempts on one block, stop and surface it
   (`manifest.py attempt` enforces the cap).
