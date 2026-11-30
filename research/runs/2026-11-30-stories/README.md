# Stage 3 · stories, horror, mystery, immersive history · 2026-11-30

Report: [RELATORIO-HISTORIAS.md](RELATORIO-HISTORIAS.md) · ranking: [ranking.md](ranking.md) · rules: [POLICY-HORROR.md](POLICY-HORROR.md) · sources: [SOURCES.md](SOURCES.md)

| File | What |
|---|---|
| `queries.tsv`, `q2.txt` | Discovery queries (concept, language, query) |
| `raw/*_views.json`, `raw/year_relevance.json`, `raw/month_short.json`, `raw/q2_*.json` | discover.py output |
| `new_channels.tsv`, `new_channels2.tsv` | 39 channels not in earlier samples |
| `prof/new_long_all.json`, `prof/short_all.json` | channel_profile.py (videos tab with dates; shorts tab) |
| `groups.json` | Channels per concept (SHIFT, FORK, HORROR, TWIST, MYST, HFY), new + earlier runs |
| `judgments.tsv`, `make_niches.py`, `niches/` | score_niche.py inputs |
| `scores_long.*`, `scores_short.*` | score_niche.py output |
| `outlier_ids.txt`, `raw/outlier_dates.json`, `outliers_dated.json` | 3x outliers dated (yt-dlp, RSS fallback) and bucketed 30/90/180/365 days |
| `raw/rss.json` | Last 15 upload dates per channel (public RSS) |
| `tubelab/comments_*.json` | TubeLab comments (free) on 4 outliers; a 5th (HFY) was read inline |
| `thumbs/sheet_small.png` | Best outlier thumbnail per channel |
| `prof/money_*.json` | monetization_signals.py on new channels |
| `concepts_scores.tsv`, `ranking.md` | Judgment scores for 42 concepts and the generated ranking |
