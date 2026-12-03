# Status · 2026-12-01 (quality rebuild: 3D pipeline, new QA, 27 creative directions)

## Phase
Research done. Studio infrastructure built 2026-11-30. On 2026-12-01 the person judged the first
animation tests artistically poor; the studio was rebuilt around 3D (Pipeline A) with a separate
artistic QA. No concept chosen, no channel, no official episode, nothing published.

User's current preferences (recorded 2026-11-30, not final; the other 33 concepts stay in play):
One Shift, Fork in History, animated psychological horror, twist-ending stories, fictional mysteries,
Night Shift Logs, Wrong Century, Rules of the Place, The Last Archivist.
The 42-concept scores in `research/runs/2026-11-30-stories/` were not changed to favor them.

## Done
- Installed and read: Jakeschincariol/youtube-agent-skill (11 `yt-*` skills) and
  TubeLabHQ/youtube-research-skills (method source; kept under `reference/`, never run).
- Built `youtube-niche-finder-free`: 7 scripts, 6 references, gate tests (5/5 PASS).
- Verified free tools: TubeLab balance 0 credits, `get_channel` and `get_video_transcript` work;
  yt-dlp search and channel listings work; Google Trends worked once, then 429.
- Test run with real data: `research/runs/2026-11-30/RELATORIO-TESTE.md`.
  3 niches, 32 channels profiled, 27 on topic. Verdicts after method fixes:
  - animated survival / what-if stories: VALIDATED (traction), but 4 of 9 channels fading, money signal 37.
  - "entire history of X in N minutes", animated maps: PROMISING (only 2 channels also found by relevance search).
  - 3D reconstructions of real crashes: PROMISING (demand 37, typical median ~13K views).
- Repository: everything pushed to `zielledigital-glitch/youtube-studio`, branch `main`
  (first commit 1caaf0a, 136 files).
- `.claude/settings.json`: deny list for the 5 TubeLab paid search tools only, approved by the user.
  Tool names verified against the cloud session's active connector (`mcp__TubeLab__*`).
- TubeLab credits spent: 0.

- Full run (2026-11-30): 118 queries (EN 68, PT 35, ES 15), 384 channels profiled (long-form) +
  227 Shorts tabs, 340 on topic, 48 niches scored in long-form and 48 in Shorts. Report:
  `research/runs/2026-11-30-full/RELATORIO.md`. Long-form VALIDATED (all EN): science 2D explainers (88),
  3D how-it-works (86), history on maps (80), 2D storytime (80), POV "your life as" history (80),
  survival what-if (75), AI sci-fi shorts films (74), deep sea 3D (72). No Shorts niche VALIDATED.
  Suggested to start (not decided): POV "your life as" history, science 2D, animated economics.
- `channel_profile.py` gained `--tab shorts` (same math on the Shorts tab). Gate tests still 5/5 PASS.
- TubeLab credits spent in the full run: 0 (get_credits_balance, get_channel, get_video, get_video_transcript).

- Competitive intelligence (2026-11-30, `research/runs/2026-11-30-ci/`): POV history, 2D science and
  animated economics. 30 new channels, comments, transcripts, thumbnails, RSS cadence, official YouTube
  rules (`POLICY.md`). Expanded re-score: all three PROMISING (demand gate under 50 once small new
  channels are added). 9 channel concepts x 10 ideas in `RELATORIO-CI.md`; no concept chosen.

- Stage 3 (2026-11-30, `research/runs/2026-11-30-stories/`): the user's five favorite concepts (One Shift,
  Fork in History, psychological horror, twist endings, fictional mysteries) + 30 new concepts. Long-form:
  FORK (survival what-if) VALIDATED 79, HORROR VALIDATED 76, MYST/SHIFT PROMISING 76, TWIST PROMISING 51.
  Shorts: horror and fork CROWDED, none validated. Ranking of 42 concepts (judgment) in `ranking.md`.
  Suggested to test first (not decided): Fork in History/Wrong Century, Night Shift Logs, Rules of the Place
  or The Last Archivist. Official rules on fictional violence and kids in `POLICY-HORROR.md`.
- PR #1 (first run + CI) merged into main on 2026-11-30.
- PR #2 (stage 3) merged into main on 2026-11-30.

- Studio infrastructure (2026-11-30, `studio/`, `.claude/agents/`, `.claude/skills/`):
  - 69 production skills installed at pinned commits (`scripts/install_skills.sh`): HyperFrames 11
    (Apache-2.0), Remotion 12 (Remotion License; repo has no LICENSE file), generative-media-skills 45
    (MIT). Own method skill `cinematic-story-method` (the referenced Zack D Films file was never
    provided; gap map written).
  - 24 agents in `.claude/agents/` with responsibilities, inputs, deliverables, skills, quality criteria,
    collaboration and hard limits (no paid actions, no publishing, no approval on the user's behalf).
  - Pipeline of 17 stages with checkpoints (`studio/PIPELINE.md`, `studio/scripts/checkpoint.py`),
    episode template, storyboard validator with anti-slideshow gate, captions, transcription, procedural
    SFX, FFmpeg assembly, library templates, free-GPU notebook (untested).
  - Technical tests (`studio/tests/2026-11-30/REPORT.md`), all at $0: HyperFrames 2D 16:9 and 9:16,
    Remotion, Blender Cycles 3D with camera moves, still push-in, Kokoro EN/PT, faster-whisper timings,
    synced captions, procedural SFX, 3-engine edit with ducked music, 1080p masters at -14 LUFS.
    Blocked: ZeroGPU anonymous (quota), so AI image-to-video and reference-based consistency are untested.
    Prompt-only character consistency failed (Pollinations). EEVEE fails without GPU.
  - Studio tests 13/13 PASS (`studio/tests/test_studio.py`). TubeLab credits spent: 0.

- Quality rebuild (2026-12-01, `studio/reports/2026-12-01/`):
  - Audit of 2026-11-30 tests: artistic average 1.5/10 (no characters, narration not depicted, three
    styles in 9 s, third-party watermark in a master, 95% static frames in the 2D test).
  - Zack D Films study: 24-Short stratified sample (metadata, thumbnail frames, 6 transcripts); motion
    not analysed (no video downloads by project rule).
  - Reference skill adapted: cinematic-story-method v2 (8 phases + gates); 6 missing files re-implemented
    as ours (scriptwriter, scene-planning, style-3d, worked example, edit_map.py, assemble.py edit maps).
  - Pipeline A built and tested: MPFB human (CC0 assets) + CMU walk retarget (fixed T/A rest mismatch and
    root drift) + Poly Haven CC0 alley + 4-camera sequence at 1080p (Cycles CPU ~30 s/frame).
    Pipelines B and C untested (no GPU access); D partly (one still).
  - 26 agents (new: technical-artist-3d, art-qa); 80 skills (new: blender-3d-production; removed
    two paid-gateway skills); collaboration protocol in PIPELINE.md; art QA script; tests 21/21.
  - 27 creative directions (9 concepts x 3) with moodboard prompts; artwork pending GPU access.
  - Monetization re-check: July 2026 press reports on "inauthentic content" categories (official text
    not re-read today).

- Pipeline A evolution (2026-12-02, `studio/reports/2026-12-02/`): build_human v2 (identity morphs, 34 expression
  shape keys, brows/lashes follow the face, skin tuning), expressions.py, alley_set.py story set, IK lantern grip,
  three style variants of one character (Ash). Still frames only, awaiting the person's style choice:
  A 6.1 · B 6.2 · C 6.3 (from 4.9). Animated tests 1-5 not started (gated on approval).

## Open
- Three verdicts sit exactly on the fading gate (history maps 6/12, EN what-if 6/12, ES what-if 4/7).
- PT/ES discovery was smaller than EN (35 and 15 queries vs 68); several PT niches have under 5 channels.
- Not measured: audience age and buying power (comments show interests only), Wan 2.2 real throughput on Kaggle/Colab.
- Pending the user's free accounts (`studio/docs/USER-ACTIONS.md`): HF token (ZeroGPU), Kaggle with phone
  verification or Colab (Wan2GP notebook), optional Pollinations/Freesound keys. ChatGPT Images is manual only.
- Art approval of directions and of the Pipeline A test is the person's (see 09_ART_QA.md, 10_VISUAL_REPORT.html).
- Facial animation, hand interaction (test E) and the historical set (test B) are not yet done in Pipeline A.
- PT narration: one word misrecognised in the Kokoro PT test; listen to PT/ES voices before any PT/ES launch.
- YouTube announces YPP updates from 2027-02-01 (details not published); recheck thresholds.
- 10 of ~96 single-video reads were bot-blocked from the cloud IP.
- Deny-rule prefix not yet checked in a local Claude Code session (see CLAUDE.md, step 3).
- Python tools are not persistent in cloud sessions: run `bash scripts/setup.sh` each session.

## Next action (only when the user asks)
1. `bash scripts/setup.sh` and `bash scripts/setup_studio.sh --3d`.
2. The person reviews `studio/reports/2026-12-01/10_VISUAL_REPORT.html` and picks 1-3 creative directions.
3. The person enables a free GPU (Kaggle with phone verification, or Colab; HF token) per USER-ACTIONS.md,
   so Pipeline C (3D + Wan 2.2) and GPU Blender renders can be tested against Pipeline A.
4. Then per chosen direction: style key, hero character sheet with expression set, one 15 s test with
   face acting and an object interaction, art QA ≥ 8 before any pilot.
