# youtube-studio

Research workspace and AI animation studio for a **faceless animated YouTube channel** (3D, stories,
curiosities, science, mysteries, visual explainers, or whatever the data shows).

## Current phase: rebuilding audiovisual quality (2026-12-01); waiting for concept + creative direction
- Research is finished (`research/STATUS.md`). All 42 concepts, ideas, raw data and reports stay in play.
- Studio infrastructure exists (`studio/`, 26 agents, 80 skills). The 2026-11-30 animation tests
  were judged artistically failed (audit: `studio/reports/2026-12-01/01_AUDIT_previous_tests.md`).
- Since 2026-12-01 the **primary production method is 3D** (Pipeline A: Blender + MPFB humans + CMU
  mocap + Poly Haven CC0, skill `blender-3d-production`), with generative video (Pipelines B/C) to be
  tested when a free GPU exists. HyperFrames/Remotion are only for maps, titles, captions and inserts.
  SVG puppets, still zooms and flat parallax are not acceptable as the main animation.
- 2026-12-02: three style frames (A/B/C) of character Ash await the user's choice; render stills and get
  approval before any animated sequence (`studio/reports/2026-12-02/01_STYLE_FRAMES.md`).
- **Do not create a channel, publish anything or produce an official episode** until the user approves
  a concept and a creative direction (27 proposals in `studio/reports/2026-12-01/06_CREATIVE_DIRECTIONS.yaml`).
- AI video/image on GPU and Blender GPU renders are pending the user's free accounts (`studio/docs/USER-ACTIONS.md`).
- Do not start a new research run unless the user asks for one.
- The user's current preferences (not final, other concepts stay in play): One Shift, Fork in History,
  animated psychological horror, twist-ending stories, fictional mysteries, Night Shift Logs, Wrong Century,
  Rules of the Place, The Last Archivist. The infrastructure must stay usable for every concept.
- Never change scores in `research/runs/2026-11-30-stories/concepts_scores.tsv` or `ranking.md` to favor
  these preferences. The ranking is a judgment score set before the preferences were recorded.

## Studio rules (permanent)
- Production follows `studio/PIPELINE.md`; every episode has `state.json` driven by
  `studio/scripts/checkpoint.py`. Agents never run `checkpoint.py approve`: approval is the user's.
- Free tools only. HyperFrames must not spend HeyGen credits: episode folders carry
  `.hyperframes/credit-limit.json` = 0; never raise it. `media-use` says "no cheaper or free swaps" -
  in this studio the free/local path always wins unless the user explicitly says otherwise.
- Do not send the HyperFrames usage beacon (`hyperframes events`) unless the user opts in.
- No agent publishes, uploads, schedules or creates accounts/channels. Tools that need the user's login
  or token: write the step in `studio/docs/USER-ACTIONS.md` and stop.
- Cinematic, not slides: `validate_storyboard.py` must PASS before any render spend.
- **Two QA passes**: technical (quality-assurance) and artistic (art-qa, `studio/scripts/art_qa.py`,
  16 criteria 0-10 with frame evidence; target average ≥ 8, no critical defect). Never report a technical
  PASS as artistic success. Render one still per shot and review it before any long render.
- "Watched" a video means decoded and sampled at ≥ 4 fps plus motion metrics; say so. Third-party
  videos are not downloaded (metadata, thumbnails, transcripts only) unless the user changes that rule.
- Run `python3 studio/tests/test_studio.py` after editing anything in `studio/scripts/`. All must PASS.
- The reference "Zack-d-fimls-skill.md" was provided on 2026-12-01 (session upload, not committed) and
  adapted into `cinematic-story-method` v2. Its six missing files were re-implemented as ours (gap map);
  never present them as recovered originals. No third-party voice cloning.

## Start of every session
1. `bash scripts/setup.sh` - installs or upgrades yt-dlp, pytrends and Pillow, then runs the gate
   tests. For production work also run `bash scripts/setup_studio.sh --3d` (Kokoro, faster-whisper,
   Blender, HyperFrames CLI, MPFB + CC0 assets, CMU clips, Poly Haven assets, studio tests; see
   `studio/docs/RECOVERY.md`). Cloud sessions start from a fresh container and nothing runs it automatically (there is
   no SessionStart hook, by the user's choice), so run it by hand each time there.
2. Read `research/STATUS.md` for where the work stands.
3. In a local (non-cloud) session, check the TubeLab connector's tool prefix with `/mcp`. The deny
   rules in `.claude/settings.json` use `mcp__TubeLab__...`, verified in the cloud session on
   2026-11-30. If the prefix differs locally, the rules do not apply there: tell the user and propose
   the corrected names. Do not edit the file without their approval.

## Settings policy
`.claude/settings.json` holds ONLY the deny list for TubeLab's five paid search tools. The user
approved exactly that. Do not add allow rules, pre-approvals or hooks, and do not change other
permissions, unless the user explicitly asks.

## Hard rules (permanent)
- **Free sources only:** public YouTube through yt-dlp (metadata only, never media downloads), web
  search, Google Trends, and these TubeLab tools: `get_credits_balance`, `get_channel`,
  `get_channel_videos`, `get_channel_shorts`, `get_video`, `get_video_transcript`,
  `get_video_comments`.
- **Never call** TubeLab `search_channels`, `search_outliers`, `search_related_channels`,
  `search_related_outliers` or `search_trending_formats` (also blocked in `.claude/settings.json`).
  No credits, paid APIs, API keys,
  subscriptions, cookies or logged-in sessions. The skills in `reference/tubelab-research-skills/`
  call those paid searches: they are reference material, never run them.
- **No invented numbers.** Every figure comes from a saved tool output. Revenue, RPM and AdSense
  status are not public: never state them as figures. Views are not revenue.
- **One viral video validates nothing.** Verdicts come from `score_niche.py` and its gates; never
  override a verdict by hand.
- Separate fact, inference and judgment in every report. Label judgment calls with their reason.
- Never commit credentials, tokens, cookies or `.env` files.

## Layout
| Path | What |
|---|---|
| `.claude/skills/youtube-niche-finder-free/` | The research skill: SKILL.md, scripts, references, tests |
| `.claude/skills/yt-*/` | 11 production skills from Jakeschincariol/youtube-agent-skill (MIT), for later phases |
| `.claude/skills/` (others) | 67 production skills from HyperFrames, Remotion, generative-media-skills (`studio/docs/SKILLS.md`) + `cinematic-story-method` and `blender-3d-production` (ours) |
| `.claude/agents/` | 26 studio agents (incl. technical-artist-3d and art-qa) |
| `studio/reports/2026-12-01/` | Quality rebuild: audit, Zack D Films analysis, skill comparison, tools, pipelines, 27 directions, reviews, art QA, visual report |
| `studio/` | Production infrastructure: PIPELINE.md, scripts, templates, library, cloud notebooks, tests, docs |
| `reference/tubelab-research-skills/` | TubeLabHQ/youtube-research-skills (MIT), read-only source of the method |
| `research/runs/YYYY-MM-DD/` | One folder per research run: raw data, profiles, scores, report |
| `research/STATUS.md` | Checkpoint: what is done, what is open, next action |
| `research/runs/*/POLICY*.md` | Official YouTube rules read (monetization, AI, inauthentic/reused, violence, kids) |
| `templates/voice.md` | Voice profile template used by the yt-* skills |
| `scripts/setup.sh` | Research tool install / upgrade + tests |
| `scripts/setup_studio.sh` | Studio tools (Kokoro, faster-whisper, Blender, HyperFrames) + studio tests |
| `scripts/install_skills.sh` | Re-install third-party skills at pinned commits |

## Known environment limits
- From cloud IPs YouTube sometimes answers single-video pages with "Sign in to confirm you're not
  a bot". Do not use cookies; fall back to TubeLab `get_video` (free) or report the gap.
- Google Trends via pytrends often returns 429 from cloud IPs. Retry later or read
  trends.google.com by hand; never guess a direction.
- TubeLab `get_channel` responses are ~75K characters and get saved to a file: parse, never echo.
- yt-dlp search cannot isolate Shorts; Shorts are measured with `channel_profile.py --tab shorts` on
  channels found by search.
- Public RSS (`https://www.youtube.com/feeds/videos.xml?channel_id=...`) gives the last 15 upload dates
  without the bot check; use it for cadence and as a date fallback.
- Run `python3 .claude/skills/youtube-niche-finder-free/tests/test_gates.py` after editing
  `score_niche.py`. Every gate must PASS.
- No GPU in the cloud container: Blender renders with Cycles on CPU (alley set + human at 1080p: ~63 s/frame
  at 16 spp, ~27-33 s/frame at 8 spp + Fast GI); EEVEE fails (no GPU/EGL). Heavy AI generation goes to free GPU notebooks (`studio/cloud/`).
- HF ZeroGPU Spaces refuse anonymous calls from the cloud IP (quota used up): needs the user's HF token.
- The `kokoro` Python package does not build on Python 3.13 here; use `kokoro-onnx` (what `hyperframes tts`
  uses). faster-whisper 1.2.1 breaks with av 19 on file input: use `studio/scripts/transcribe.py`.
- Mocap retargeting (CMU → MPFB): rest poses differ (T vs A) and CMU root height drifts; `retarget_cmu.py`
  aligns rest directions and ground-locks the lowest ankle. Check ankle heights after any new clip.
