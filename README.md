# youtube-studio

Niche research for a faceless animated YouTube channel, using free data only.

```bash
bash scripts/setup.sh          # tools + tests
```

Then ask Claude Code: "use youtube-niche-finder-free to find emerging niches". Project rules
live in `CLAUDE.md`; current state in `research/STATUS.md`.

## Contents
- `.claude/skills/youtube-niche-finder-free/` - research skill (yt-dlp, Google Trends, TubeLab free
  reads; never TubeLab paid searches)
- `.claude/skills/yt-*` - 11 skills from [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill), MIT (`.claude/skills/LICENSE-yt-skills-MIT`)
- `reference/tubelab-research-skills/` - [TubeLabHQ/youtube-research-skills](https://github.com/TubeLabHQ/youtube-research-skills), MIT, reference only
- `research/runs/` - raw data and reports per run

## Credits
The method merges TubeLab's research skills (MIT) and Jake Schincariol's `yt-viral` (MIT). Their
licenses are kept next to their files.
