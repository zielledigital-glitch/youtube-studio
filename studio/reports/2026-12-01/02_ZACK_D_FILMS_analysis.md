# Zack D Films: audiovisual analysis (for method, not imitation)

## What was actually examined (and what was not)
| Evidence | Amount | Source file |
|---|---|---|
| Shorts list metadata (title, views) | 4,262 Shorts listed | yt-dlp `--flat-playlist` on the Shorts tab, 2026-12-01 |
| Representative sample | 24 Shorts: 8 eras (list position) x top 3 by views | `zack/sample.json` |
| Frame per video | 1 public thumbnail frame each (24) | `zack/thumbs/`, `zack/contact_sheet_thumbnails.jpg` |
| Transcripts with timings | 6 of 7 requested (one returned empty) | `zack/transcripts.json` |
| Channel stats | Shorts median 5.05M views, 29.9M subs (saved 2026-11-30) | `research/runs/2026-11-30-full/prof/ref_zackdfilms_shorts.json` |

**Not done: watching the videos in motion.** The project's permanent rule is "yt-dlp metadata only,
never media downloads", so no video file was downloaded and no frames were extracted from playback.
Everything below about motion, cutting rhythm, camera moves and sound is **INFERENCE** (from the
original skill file, transcripts and single frames) unless marked OBSERVED. To truly study motion, the
person can (a) watch and annotate with the template in `zack/WATCH_SHEET.md`, or (b) authorise a
change to that rule for a small, analysis-only, non-redistributed sample. That decision is the person's.

## OBSERVED in 24 frames (thumbnail = a frame the channel chose; may not be typical)
- **Rendering:** stylised-realistic 3D in 22/24; 1 live-action presenter (oldest era) and 1 near-photoreal
  macro. Soft global illumination, physically plausible materials (skin with subsurface look, glossy
  plastic, brushed metal, wet tissue, wood grain on dice table).
- **People:** realistic adult/child proportions, slightly enlarged eyes and clean, sculpted hair; faces
  carry clear single emotions (worry, focus, pain, awe). Costume detail at the fold level (camouflage,
  armour plates, knit sweater).
- **Backgrounds:** two families. (a) Full environments: cockpit, school corridor, suburban street in a
  flood, desert firing range, underwater reef, grass field with tree, house stairwell. (b) **Isolated
  subject on a saturated cobalt/cyan gradient** for explainers (funnel, blood-vessel figure, armour,
  stitches) — 7/24.
- **Explanation devices inside the 3D world:** x-ray/cutaway (whole-body blood vessels, translucent
  machine, tissue cross-sections in 3/24), macro detail (tooth, splinter, stitches, a chocolate),
  glowing red highlight on an impact point (armour), numeric overlay on an object (weight on a tube).
- **Captions:** 1-3 words at a time, white bold sans with soft shadow, lower-middle third, on every frame.
- **Branding:** the channel name is printed on in-world objects in 3/24 frames (balloon, funnel, armour).
  We will not copy this device's form; a studio may use its own subtle mark.
- **Colour:** high saturation, cyan/teal dominant, warm skin as the contrast colour.

## OBSERVED in 6 transcripts
| Video | Words | Seconds | Words/s | Shape |
|---|---|---|---|---|
| The Boy With The Empty Pot | 163 | 62.6 | 2.61 | **Parable with a twist ending** ("the king had boiled all the seeds") |
| Why One Shooter Gets A Blank Round | 80 | 28.5 | 2.81 | Hidden reason → moral reframe |
| Could Ancient Armor Stop Bullets? | 75 | 31.4 | 2.39 | **Myth → mechanism → verdict** ("some people think…") |
| How Stitches Work | 77 | 33.0 | 2.33 | Process explainer, step by step |
| Water-filled tubes block a flood | 87 | 35.5 | 2.45 | Real-event mini story; **kicker line** "Saved by water holding back water." |
| Flying A Plane With No Pilot | 185 | 74.9 | 2.47 | **Second-person survival** ("Imagine you wake up…"), ends on a question |
| Can You Outrun Night Forever? | 141 | 47.2 | 2.99 | What-if → impossible path → clever real answer |
Pace: 2.3-3.0 words/s (median 2.5). The first sentence states the premise with stakes in ≤ 3 s
(all 6). "You see," is the pivot into the explanation in 3/6. Lengths 28-75 s. No sign-off lines.

## INFERRED (not observed in motion)
- Shot rhythm of 6-9 cuts per 10 s, zoom punches and screen shakes come from the original skill file,
  not from our viewing.
- Sound design (whooshes, impacts, ambience) cannot be described without audio; not claimed.
- Production process (team size, software) is not public in our sources; the skill file's "50-person
  team" claim is unverified.

## What the method teaches (and what we take)
1. One concrete question in the first sentence, paid off in the last.
2. Every narrated noun is on screen at the moment it is said (frames match caption words in 24/24).
3. Explanation happens **inside** the world (cutaways, macro, glow highlights), not as slides.
4. Consistent, believable humans and props across a video.
5. Saturated, high-key look built for phone screens; captions always on.

## What we do not take
Their colour signature (cobalt gradient backdrops), the in-world logo device, their characters, voice,
titles with emoji endings as a template, thumbnails, or specific video premises.
