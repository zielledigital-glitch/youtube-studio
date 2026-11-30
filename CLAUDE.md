# youtube-studio

Research workspace for choosing a niche for a **faceless animated YouTube channel** (3D,
stories, curiosities, science, mysteries, visual explainers, or whatever the data shows).

## Current phase: niche and concept research DONE; next is studio infrastructure
- Niche and concept research is finished (three stages, see `research/STATUS.md`): full niche run,
  competitive intelligence on three niches, and stage 3 with a 42-concept ranking. All 42 concepts, all
  video ideas, raw data, sources and reports stay in the repo and stay in play.
- **Next stage:** build the technical and creative infrastructure of the AI animation studio (skills,
  free tools, agents, pipeline, small neutral tests). It starts only when the user asks for it.
- **Do not create a channel, publish anything or produce an official episode** until the user approves
  a concept and a creative direction. The user has not chosen a concept.
- Do not start a new research run unless the user asks for one.
- The user's current preferences (not final, other concepts stay in play): One Shift, Fork in History,
  animated psychological horror, twist-ending stories, fictional mysteries, Night Shift Logs, Wrong Century,
  Rules of the Place, The Last Archivist.
- Never change scores in `research/runs/2026-11-30-stories/concepts_scores.tsv` or `ranking.md` to favor
  these preferences. The ranking is a judgment score set before the preferences were recorded.

## Start of every session
1. `bash scripts/setup.sh` - installs or upgrades yt-dlp, pytrends and Pillow, then runs the gate
   tests. Cloud sessions start from a fresh container and nothing runs it automatically (there is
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
| `reference/tubelab-research-skills/` | TubeLabHQ/youtube-research-skills (MIT), read-only source of the method |
| `research/runs/YYYY-MM-DD/` | One folder per research run: raw data, profiles, scores, report |
| `research/STATUS.md` | Checkpoint: what is done, what is open, next action |
| `research/runs/*/POLICY*.md` | Official YouTube rules read (monetization, AI, inauthentic/reused, violence, kids) |
| `templates/voice.md` | Voice profile template used by the yt-* skills |
| `scripts/setup.sh` | Tool install / upgrade + tests |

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
