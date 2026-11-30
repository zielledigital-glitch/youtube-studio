# Status · 2026-11-30

## Done
- Installed and read: Jakeschincariol/youtube-agent-skill (11 `yt-*` skills) and
  TubeLabHQ/youtube-research-skills (method source; kept under `reference/`).
- Built `youtube-niche-finder-free`: 7 scripts, 6 references, gate tests (5/5 PASS).
- Verified free tools: TubeLab balance 0 credits, `get_channel` and `get_video_transcript` work;
  yt-dlp search and channel listings work; Google Trends worked once, then 429.
- Test run with real data: `research/runs/2026-11-30/RELATORIO-TESTE.md`.
  3 niches, 32 channels profiled, 27 on topic. Verdicts after method fixes:
  - animated survival / what-if stories: VALIDATED (traction), but 4 of 9 channels fading, money signal 37.
  - "entire history of X in N minutes", animated maps: PROMISING (only 2 channels also found by relevance search).
  - 3D reconstructions of real crashes: PROMISING (demand 37, typical median ~13K views).
- TubeLab credits spent: 0.

## Open
- Google Trends direction not measured for the test niches (429).
- Test run covered 3 niches only; it is a tool test, not the niche decision.
- 10 of ~96 single-video reads were bot-blocked from the cloud IP.

## Next action (only when the user asks)
Full open-discovery run with the whole seed list, then the report from SKILL.md's Output format.
No channel creation or video production yet.
