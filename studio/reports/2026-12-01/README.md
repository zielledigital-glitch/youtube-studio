# Quality rebuild · 2026-12-01

| File | What |
|---|---|
| 01_AUDIT_previous_tests.md | Artistic audit of the 2026-11-30 tests (scorecard 1.3/10) |
| 02_ZACK_D_FILMS_analysis.md, zack/ | 24-Short stratified sample: metadata, thumbnail frames (contact sheet only), 6 transcripts; observed vs inferred |
| 03_SKILL_COMPARISON.md | Reference skill vs cinematic-story-method v1/v2; missing files and our implementations |
| 04_TOOLS_RESEARCH.md | Free 3D/generative tools: licences, hardware, status |
| 05_PIPELINES.md | Pipelines A-D on one brief |
| 06_CREATIVE_DIRECTIONS.yaml | 27 directions (9 concepts x 3) with moodboard prompts; artwork pending GPU |
| 07_SKILLS_AGENTS_REVIEW.md | What each skill/agent delivers; changes made |
| 08_MONETIZATION_CHECK.md | Policy re-check and process mapping |
| 09_ART_QA.md, qa/ | Scorecards (old 1.3, Pipeline A 4.9, toon still 3.0), test matrix, costs, bottlenecks |
| 10_VISUAL_REPORT.html, media/ | Visual comparison page (published as a private artifact) |

## Reproduce Pipeline A test (about 75 min of CPU in the cloud container)
```bash
bash scripts/setup.sh && bash scripts/setup_studio.sh --3d
blender -b -P studio/scripts/blender/build_human.py -- studio/library/characters/test-walker/build.json /opt/studio-tools/work_test_walker.blend
cd studio/tests/2026-12-01/pipelineA
FAST_GI=1 blender -b /opt/studio-tools/work_test_walker.blend -P shot_alley.py -- /opt/studio-tools/renders/alley_anim stills 8 100   # check stills first
FAST_GI=1 blender -b /opt/studio-tools/work_test_walker.blend -P shot_alley.py -- /opt/studio-tools/renders/alley_anim anim 8 100
ffmpeg -framerate 30 -i /opt/studio-tools/renders/alley_anim/f_%04d.png -c:v libx264 -crf 17 -pix_fmt yuv420p /opt/studio-tools/renders/alley_anim/alley.mp4
python3 ../../../scripts/assemble.py edit_testF.yaml
```
