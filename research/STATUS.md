# Status · 2026-11-30

## Phase
Research tooling built, tested and in GitHub. **No research run in progress. No channel and no
videos yet.** Wait for the user before starting either.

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

## Open
- Google Trends direction not measured for the test niches (429 from the cloud IP).
- Test run covered 3 niches only; it is a tool test, not the niche decision.
- 10 of ~96 single-video reads were bot-blocked from the cloud IP.
- Deny-rule prefix not yet checked in a local Claude Code session (see CLAUDE.md, step 3).
- Python tools are not persistent in cloud sessions: run `bash scripts/setup.sh` each session.

## Next action (only when the user asks)
1. `bash scripts/setup.sh`
2. Full open-discovery run of `youtube-niche-finder-free` with the whole seed list
   (`references/seed-queries.md`), in `research/runs/YYYY-MM-DD/`, ending with the report from
   SKILL.md's Output format.
No channel creation or video production yet.
