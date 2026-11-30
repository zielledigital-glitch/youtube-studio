# youtube-studio

Research workspace and AI animation studio for a **faceless animated YouTube channel** (3D, stories,
curiosities, science, mysteries, visual explainers, or whatever the data shows).

## Current phase: studio infrastructure BUILT; waiting for concept + creative direction
- Niche and concept research is finished (three stages, `research/STATUS.md`). All 42 concepts, ideas,
  raw data, sources and reports stay in the repo and stay in play.
- Studio infrastructure is built (2026-11-30): `studio/` (pipeline, checkpoints, scripts, library,
  templates, tests, docs), 24 agents in `.claude/agents/`, 69 production skills + the studio's own
  `cinematic-story-method`. Technical tests: `studio/tests/2026-11-30/REPORT.md`.
- **Do not create a channel, publish anything or produce an official episode** until the user approves
  a concept and a creative direction. Pilots and tests use neutral content unless the user says otherwise.
- AI video/image on GPU is pending the user's free accounts (`studio/docs/USER-ACTIONS.md`).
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
- Run `python3 studio/tests/test_studio.py` after editing anything in `studio/scripts/`. All must PASS.
- The user referenced a "Zack-d-fimls-skill.md" that was never provided in the repo or session.
  `cinematic-story-method` is our own method, not that file; when it is provided, follow
  `references/gap-map.md`.

## Start of every session
1. `bash scripts/setup.sh` - installs or upgrades yt-dlp, pytrends and Pillow, then runs the gate
   tests. For production work also run `bash scripts/setup_studio.sh` (Kokoro, faster-whisper,
   Blender, HyperFrames CLI, studio tests; see `studio/docs/RECOVERY.md`). Cloud sessions start from a fresh container and nothing runs it automatically (there is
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
| `.claude/skills/` (others) | 69 production skills from HyperFrames, Remotion, generative-media-skills (`studio/docs/SKILLS.md`) + `cinematic-story-method` (ours) |
| `.claude/agents/` | 24 studio agents (roles, inputs, deliverables, skills, limits) |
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
- No GPU in the cloud container: Blender renders with Cycles on CPU (~15-20 s per 1080p frame at 8
  samples); EEVEE fails (no GPU/EGL). Heavy AI generation goes to free GPU notebooks (`studio/cloud/`).
- HF ZeroGPU Spaces refuse anonymous calls from the cloud IP (quota used up): needs the user's HF token.
- The `kokoro` Python package does not build on Python 3.13 here; use `kokoro-onnx` (what `hyperframes tts`
  uses). faster-whisper 1.2.1 breaks with av 19 on file input: use `studio/scripts/transcribe.py`.
