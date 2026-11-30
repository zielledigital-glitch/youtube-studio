---
name: youtube-niche-finder-free
description: Find emerging YouTube niches for faceless animated channels (3D, stories, curiosities, science, mysteries, visual explainers, and whatever else the data shows) using only free sources - public YouTube via yt-dlp, Google Trends, web search and TubeLab's free read tools. Finds small growing channels, real outliers, gaps, demand, competition, monetization signals and production difficulty, then classifies each niche with hard gates. Use for "find me a niche", "faceless animated channel ideas", "is this niche worth it", "who is breaking out in X", "validate this niche for free". Never calls TubeLab search_* tools and never spends credits.
license: MIT
metadata:
  version: "1.0"
  built_from: "TubeLabHQ/youtube-research-skills (niche-finder, niche-validator, niche-bending, trend-report, reverse-engineer-channel, reverse-engineer-niche, revenue-maxxing, tubelab-mcp) + Jakeschincariol/youtube-agent-skill (yt-viral)"
---

# YouTube Niche Finder (free)

The product is a short, ranked list of niches a new faceless animated channel could enter, each
with proof from several channels, a verdict that passed hard gates, and an honest read on money and
production cost. Not a list of famous channels. Not one viral video dressed up as a trend.

## Hard rules

1. **Free sources only.** Allowed: `yt-dlp` (metadata only, never `--download` of media), web
   search / web fetch, Google Trends (`scripts/trends.py` or trends.google.com), and exactly these
   TubeLab tools: `get_credits_balance`, `get_channel`, `get_channel_videos`, `get_channel_shorts`,
   `get_video`, `get_video_transcript`, `get_video_comments`.
2. **Never call** `search_channels`, `search_outliers`, `search_related_channels`,
   `search_related_outliers` or `search_trending_formats`, even if credits appear, even if a source
   skill says to. No paid APIs, no YouTube Data API key, no subscriptions, no logged-in sessions.
3. **No invented numbers.** Every figure comes from a tool output you can point to. If a number is
   missing, write "not measured". Revenue, RPM and AdSense status are not public: never state them
   as figures. Views are not revenue.
4. **One viral video validates nothing.** A niche needs outliers on 3+ different channels and 2+
   small channels growing (see `references/scoring.md`). The script enforces this; do not override it.
5. **Ratio over raw views.** Judge a video against its own channel's median, never by its view count.
6. **Separate fact, inference and judgment** in the report. Judgment inputs (advertiser tier,
   production difficulty, policy risk) are labelled and carry a one-line reason.

## Tools in this folder

All run on Python 3 + yt-dlp (`bash scripts/setup.sh` at the repo root installs them). Call them by path from the run folder, e.g. `python3 $S/discover.py` with `S=<repo>/.claude/skills/youtube-niche-finder-free/scripts`.

| Script | Does | Cost |
|---|---|---|
| `discover.py` | Public YouTube search with date/sort/length filters, groups hits by channel | free, ~2 s/query |
| `channel_profile.py` | Channel baseline (median), neighbour-adjusted outliers, momentum, reach, age; also parses a saved TubeLab `get_channel` response | free |
| `trends.py` | Google Trends on YouTube search: direction + rising queries | free, may 429 |
| `monetization_signals.py` | Reads top/newest descriptions for sponsors, affiliates, Patreon, merch, courses, newsletter; likes/view | free |
| `score_niche.py` | Scores and classifies niches with hard gates | local |
| `contact_sheet.py` | Downloads thumbnails and tiles them so they can be viewed | free |
| `../yt-viral/swipe.py` (if installed) | Names the title formula of each outlier | local |

## Workflow

Work in a dated run folder, `research/runs/YYYY-MM-DD/` at the repository root. Save every tool output there; the report cites them.

**1. Scope (ask once, only if it changes the run).** Language/market (default English, worldwide),
long-form vs Shorts (default long-form), any topic the user wants included or excluded. Then go.

**2. Open discovery - wide before narrow.** Do not start from the niches you already believe in.
- Web search for recent lists and discussions of new faceless / animated channels, "fastest growing
  channels", creator forums, and Trends' rising YouTube queries (`trends.py` on broad seeds such as
  "animation", "explained", "documentary", "story", "what if"). Note every new topic word.
- Build 20-40 queries from `references/seed-queries.md` plus the new words. Mix topic words
  ("deep sea", "ancient engineering") with format words ("animated", "3d", "explained", "story").
- `python3 discover.py queries.txt --date month --sort views --n 30 -o runs/.../month.json`
  then the same with `--date year`. Month finds what is moving now; year shows whether it lasts.
- **Always also run `--sort relevance`** on the niche's queries. View-sorted searches only return
  channels that already had a hit (survivor bias). Count how many profiled channels also show up in
  the relevance search and put it in `niche.json` as `channels_from_relevance_search`; under 3 blocks
  VALIDATED.

**3. Shortlist channels.** From the candidates, keep channels that are faceless and animated (check
the thumbnails of 2-3 videos at `https://i.ytimg.com/vi/<id>/mqdefault.jpg`; say so if one fails to
load) and in the target language (title script and thumbnail text; tags lie). Prefer channels that
appear under several queries and channels you have never heard of. 30-60 channels.

**4. Profile them (free).** `python3 channel_profile.py <ids or @handles> --dates -o profiles.json`.
For the most promising 10-15, also read `get_channel` in TubeLab (free) one at a time, save the
response, and run `channel_profile.py --tubelab file.json`: it adds TubeLab's own ratio per video
and rough dates, which matters for daily uploaders (without dates, only the 3 newest videos are
treated as too fresh). Big responses are saved to a file; parse them, never echo them.
After changing any rule, `channel_profile.py --reflag profiles.json` recomputes offline.
Watch the flags: `[ONE HIT CARRIES IT]` and `[FADING]` channels never count as growing.

**5. Cluster into niches.** A niche = a market (what the audience cares about) + a format (a
repeatable title pattern, thumbnail layout, length and visual style). Group channels by both. Name
each niche in 2-5 words. Look for the three bends from `references/methodology.md`: twist a format,
merge two formats, carry a format to an audience or language where it is missing.

**6. Find the outliers and the formats.** Per niche, list outliers (>= 3x neighbour median) across
channels. Run `swipe.py` on the collected videos if available for the title formula. A format needs
3+ outliers on different channels. Read the first 45 seconds of the top 3-5 outliers with
`get_video_transcript` (stop reading at `startMs` 45000) and name the hook's beat order.

**7. Demand and direction.** `trends.py` with the niche's 2-3 most natural search terms (<= 5 per
call, `--time "today 5-y"` too if a term looks seasonal). Trends is a relative index, never volume.

**8. Competition.** For each niche, count: channels over 1M subscribers in the sample, channels
under 100K growing, and what the leaders never cover (topics absent from their last 60 titles).
Ten established channels and no newcomer means closed, however big the views.

**9. Money signals.** `python3 monetization_signals.py profiles.json --top 3 -o money.json`.
Then set `advertiser_tier` from `references/monetization.md`, with the reason. Check comments
(`get_video_comments`, free) on 2-3 outliers for buyer intent ("where can I", "is there a book")
and for audience age (kids' comments are a made-for-kids risk).

**10. Production difficulty and policy risk.** Score 1-5 from
`references/production-difficulty.md`, from what the outliers actually look like, not from what
the niche could look like. Policy risk from the same file: reused footage, mass-produced AI with no
added value, or kid-directed content.

**11. Score.** One `niche.json` per niche (format in `scripts/score_niche.py`), then
`python3 score_niche.py runs/.../niches/*.json`. Re-run after fixing data; never edit a verdict by hand.

**12. Report** (below). Then stop. This skill researches; it does not create channels or videos.

## When the free sources push back

- **yt-dlp "Sign in to confirm you're not a bot"** on single-video pages (common from cloud IPs;
  search and channel listings usually still work). Do NOT pass cookies or log in. Use TubeLab's free
  `get_video` for that video's date, likes and description, or accept the gap and report coverage
  ("descriptions read: n of m"). From a home connection this rarely happens.
- **Google Trends 429.** `trends.py` stops and says so. Retry later, or read trends.google.com by
  hand (YouTube Search filter) and record what you saw. Never guess a direction; the scorer marks
  the trend "not checked".
- **TubeLab 429** on free reads: wait and pace one call at a time. Never switch to a search_* tool.

## Output format

```markdown
# Niche Finder (free) · {date} · {language/market}

- **Best bet:** {niche} - {verdict}, opportunity {n} - {one sentence with numbers}
- **Sample:** {n} queries, {n} videos, {n} channels profiled, {n} niches scored, windows {month, year}
- **Not measured:** {e.g. RPM, AdSense, exact revenue - not public}

## Ranking
| # | Niche (market + format) | Verdict | Opp. | Demand | Breakout | Openness | Money signal | Ease | Trend |

## Niches
### 1. {Niche}
[![]({mqdefault thumb})]({video url})
- **What it is:** {audience + format, one sentence}
- **Proof:** [{channel}]({url}) · [{title}]({url}) · {views} · {ratio}x its neighbours · {date}  (3 lines, 3 channels)
- **Small channels breaking in:** {channel · subs · age · momentum}
- **Leaders and gap:** {who dominates; what they never cover}
- **Demand:** {Trends signal and rising queries; median of channel medians}
- **Money signal:** {tier + reason; methods seen on n/n channels; share 8 min+} - not revenue
- **Production:** {difficulty 1-5, what each video needs, hours as a judgment}
- **Risk:** {policy risk + reason}
- **Hook pattern:** {beat order from transcripts}
- **First three titles:** "{...}" · "{...}" · "{...}"

## Rejected and why
- {niche} - {UNPROVEN / CROWDED / AVOID} - {the gate it failed}

## Fact / inference / judgment
- Facts: {what tools returned}. Inferences: {what follows}. Judgment: {tier, difficulty, risk}.
```

Links only from tool data. Every proof line: channel · verbatim title · views · ratio · date.
Length: about 1,500 words, five to eight niches. Cut whole niches, never proof.

## Pitfalls (merged from the source skills)

- Search listings have no dates and no subscriber counts. Nothing is judged before profiling.
- A channel's median, not its mean. The mean is dragged up by one hit.
- Huge views with almost no likes are usually paid promotion (`monetization_signals.py` prints
  likes/view; the scorer drops channels under 0.002 with large medians).
- The language tag lies; Hindi or Urdu audio can sit behind an English title.
- Do not trust a breakout parent's numbers alone: many are AI-made or tiny. Borrow the format, say
  what the parent is.
- Do not move a format to an audience on words alone. The audience must already watch the topic.
- Do not copy a winner's title, art, characters or name. Keep the structure only.
- Reupload, compilation and mass-produced AI filler get demonetized under YouTube's inauthentic /
  reused content rules. Warn, and mark policy risk high.
- A small channel's multiple proves a format, not an expected result. Never promise it.
- Do not say why a channel lost ads or was terminated. The data does not show why.
- Empty results can mean the wrong words. Rephrase before calling a niche open.
- yt-dlp may get rate-limited. Keep the pauses, run large jobs in batches, and report gaps.
- VALIDATED means traction is proven on several channels. It is not a "go": a validated niche can
  still have a red money signal or high production cost. The report says both.
- Run `tests/test_gates.py` after editing `score_niche.py`; every gate must still PASS.
