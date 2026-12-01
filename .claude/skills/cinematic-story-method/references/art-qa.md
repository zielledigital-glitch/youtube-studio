# Artistic QA (separate from technical QA)

Score each criterion 0-10 with evidence: a frame (file + timecode) or a clip range. Anchors:
| Score | Meaning |
|---|---|
| 0-2 | absent or broken (no character where one is needed, broken anatomy, frozen picture) |
| 3-4 | crude: primitives, placeholder look, obvious errors a viewer notices at once |
| 5 | basic / amateur: works, reads, but generic; viewers scroll past |
| 6-7 | decent: clear intent, a few visible weaknesses (stiff face, plain set, flat light in places) |
| 8 | **competitive**: holds up next to strong channels in the niche at phone size; no visible defect |
| 9 | strong: distinctive and polished; small issues only on close inspection |
| 10 | exceptional: evidence of finish beyond the niche's best |
Reference anchor for "8": the reference channel's public frames studied in
`studio/reports/2026-12-01/02_ZACK_D_FILMS_analysis.md` (believable humans, full sets, in-world
explanation, clean light). An 8 is about competence, not imitating that look.

## Criteria
1 Character design · 2 Anatomy · 3 Expressiveness (face + body) · 4 Motion naturalness ·
5 Visual consistency · 6 Set quality · 7 Materials & textures · 8 Lighting · 9 Cinematic direction ·
10 Composition · 11 Physical interaction · 12 Narrative continuity · 13 Rhythm · 14 Visual identity ·
15 Immersion · 16 Professional finish.

## Critical defects (any one = FAIL regardless of average)
Broken anatomy or interpenetration visible at normal speed · foot sliding/floating in a hero shot ·
identity drift between shots · narrated event not shown · watermark or third-party mark · text glitches
in generated imagery · frozen picture > 1.5 s not planned · subject cut off in a re-framed aspect.

## Procedure
1. Sample every clip at ≥ 4 fps into a contact sheet; measure motion (mean frame difference, share of
   near-static frames) with the audit commands in `studio/reports/2026-12-01/01_AUDIT_previous_tests.md`.
2. Look at full-resolution frames at each shot's start, middle and end.
3. Fill `studio/templates/art_qa.json` and run `python3 studio/scripts/art_qa.py <file>`: it checks every
   criterion has a score and evidence, computes the average, lists critical defects and prints the verdict.
4. The verdict is internal. The person's approval is separate and recorded by them.
