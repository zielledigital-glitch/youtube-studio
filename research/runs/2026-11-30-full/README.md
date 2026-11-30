# Full run · 2026-11-30 · EN/PT/ES · long-form and Shorts

Report: [RELATORIO.md](RELATORIO.md) · ranking: [ranking.md](ranking.md) · sources: [SOURCES.md](SOURCES.md)

| File | What |
|---|---|
| `niche_queries.tsv`, `queries.txt`, `queries_pt2.txt` | Discovery queries (niche code, language, query) |
| `raw/month.json`, `year.json`, `relevance.json`, `month_short.json`, `pt2_*.json` | discover.py output per search window |
| `raw/trends_*.json` | trends.py output (relative index, not volume) |
| `curated.json`, `exclusions.tsv`, `ontopic_ids.json`, `channels_all.txt` | Shortlist per niche and why channels were removed |
| `prof/long_all.json`, `prof/short_all.json`, `prof/*.log` | channel_profile.py output (videos tab with dates; shorts tab) |
| `prof/ref_zackdfilms_shorts.json` | Reference channel, Shorts tab |
| `money_all.json`, `prof/money_*.log` | monetization_signals.py output (descriptions, not revenue) |
| `judgments.tsv` | Advertiser tier, difficulty, policy risk per niche, with reasons (judgment) |
| `niches/<code>_{long,short}.json` + `_profiles.json` + `_money.json` | score_niche.py inputs |
| `scores_long.*`, `scores_short.*` | score_niche.py output (text and JSON) |
| `shorts_vs_long.json` | Same-channel comparison of the two tabs |
| `proofs.json`, `proof_dates.json` | Proof outliers for the top niches and their dates (yt-dlp or TubeLab get_video) |
| `tubelab/` | Saved TubeLab get_channel responses, parsed profiles, hook notes from transcripts |
| `thumbs/sheet_top_small.png` | Thumbnail contact sheet used for the faceless/animated check |
| `make_niches.py`, `cand.py`, `select.py`, `dates.py` | Helper scripts used in this run |

Rebuild scores: `python3 make_niches.py long && python3 make_niches.py short`, then
`python3 ../../../.claude/skills/youtube-niche-finder-free/scripts/score_niche.py niches/*_long.json`.
