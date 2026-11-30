# Status · 2026-11-30 (research done; studio infrastructure built)

## Phase
**Niche and concept research is done** (three stages, merged into main). **Studio infrastructure is
built** (2026-11-30, see below). No concept chosen, no channel, no official episode, nothing published.
Next: the user approves a concept and a creative direction.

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

## Open
- Three verdicts sit exactly on the fading gate (history maps 6/12, EN what-if 6/12, ES what-if 4/7).
- PT/ES discovery was smaller than EN (35 and 15 queries vs 68); several PT niches have under 5 channels.
- Not measured: audience age and buying power (comments show interests only), Wan 2.2 real throughput on Kaggle/Colab.
- Pending the user's free accounts (`studio/docs/USER-ACTIONS.md`): HF token (ZeroGPU), Kaggle with phone
  verification or Colab (Wan2GP notebook), optional Pollinations/Freesound keys. ChatGPT Images is manual only.
- The Zack D Films reference file was not available; compare it with `cinematic-story-method/references/gap-map.md` when provided.
- PT narration: one word misrecognised in the Kokoro PT test; listen to PT/ES voices before any PT/ES launch.
- YouTube announces YPP updates from 2027-02-01 (details not published); recheck thresholds.
- 10 of ~96 single-video reads were bot-blocked from the cloud IP.
- Deny-rule prefix not yet checked in a local Claude Code session (see CLAUDE.md, step 3).
- Python tools are not persistent in cloud sessions: run `bash scripts/setup.sh` each session.

## Next action (only when the user asks)
1. `bash scripts/setup.sh` and, for production, `bash scripts/setup_studio.sh`.
2. The user picks one or more concepts to pilot and approves a creative direction (style, narrator voice);
   the `creative-director` agent drafts style options for approval.
3. The user completes the free-account steps in `studio/docs/USER-ACTIONS.md` so AI video and
   reference-based characters can be tested on a free GPU.
4. Then a technical pilot per chosen concept through the pipeline (`checkpoint.py new ...`), still without
   a channel and without publishing.
