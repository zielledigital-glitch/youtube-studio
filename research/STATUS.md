# Status · 2026-11-30 (niche and concept research done)

## Phase
**Niche and concept research is done** (three stages, all on 2026-11-30, merged into main).
**Next stage: build the technical and creative infrastructure of the AI animation studio**, when the user
asks. No concept chosen, no channel, no videos, nothing published.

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

## Open
- Three verdicts sit exactly on the fading gate (history maps 6/12, EN what-if 6/12, ES what-if 4/7).
- PT/ES discovery was smaller than EN (35 and 15 queries vs 68); several PT niches have under 5 channels.
- Not measured: audience age and buying power (comments show interests only), Wan 2.2 real throughput on Kaggle/Colab.
- YouTube announces YPP updates from 2027-02-01 (details not published); recheck thresholds.
- 10 of ~96 single-video reads were bot-blocked from the cloud IP.
- Deny-rule prefix not yet checked in a local Claude Code session (see CLAUDE.md, step 3).
- Python tools are not persistent in cloud sessions: run `bash scripts/setup.sh` each session.

## Next action (only when the user asks)
1. `bash scripts/setup.sh`
2. Studio infrastructure stage: production skills (HyperFrames, Remotion, generative-media), free cloud
   tools (Wan 2.2 on Kaggle/Colab/ZeroGPU, Kokoro, Faster Whisper, FFmpeg, Blender), a reusable agent team,
   the production pipeline with checkpoints, and small neutral technical tests. No official episode.
3. The user still picks a concept and approves a creative direction before any channel or episode.
