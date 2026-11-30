# Methodology: what each source skill contributed

This skill merges nine methods. Eight come from TubeLabHQ/youtube-research-skills and depend on
TubeLab's paid searches there; the free substitute used here is named for each. One comes from
Jakeschincariol/youtube-agent-skill.

Name mapping: the requested `outlier-research`, `competitor-research` and `monetization-research`
do not exist under those names. Their methods live in `trend-report` + `yt-viral` (outliers),
`reverse-engineer-niche` (competitors) and `revenue-maxxing` (monetization).

| Method | Core idea kept | Paid step in the original | Free substitute here |
|---|---|---|---|
| niche-finder | Product is NEW niche ideas, not existing channels. Sample breakout channels and earners, then bend. | 6-8 `search_channels` pages | `discover.py` over many queries, `channel_profile.py` to find small growing channels |
| niche-validator | One verdict per niche. Market Size, Unsaturated, Profitable scores. "Ten established channels and no newcomer = closed." | RPM, channel age, lost-ads from search hits | Same two formulas on free profiles; channel age from first upload; money as visible-signal score; lost-ads not measured |
| niche-bending | Niche = market + format. Carry a proven format (3+ wins on its source) to a new market or language. | outlier search to check a bend is open | `discover.py` with the bend's words; count matching channels |
| outlier research (trend-report + yt-viral) | Rank by multiple over the channel's own baseline. A pattern needs 3 winners on different channels. Quote hooks word for word. | `search_outliers` | Neighbour-median ratio in `channel_profile.py`; transcripts via free `get_video_transcript` |
| competitor research (reverse-engineer-niche) | 12-20 channels, emerging first. Winners vs flops, dead versions, anchors, who-can-copy. | 10-15 searches incl. related channels | Channels from `discover.py`; flops = videos under half their neighbours' median in the profile |
| trend-report | Dated report of what wins now; month window by default; at most 2 winners per channel. | outlier + trending-formula searches | `discover.py --date month --sort views`, then profile; Trends rising queries |
| reverse-engineer-channel | Outliers by neighbour median (age-fair), turning points in the median, formats that travel, "anyone can copy" vs "needs their asset". | one related-outlier search | Free channel read; "travels" = the format wins on 2+ other sampled channels |
| monetization (revenue-maxxing) | Five layers: sponsors, buyer intent, audience capture, own products, ads (least important). Never invent revenue. | RPM, revenue, income detection | `monetization_signals.py` on descriptions; comments for buyer intent; advertiser tier as labelled judgment |
| yt-viral | Multiple over own median; need 4+ videos per channel; formula is about the title, not why it worked. | none | `swipe.py` reused as is |

## The three bends (from niche-finder / niche-bending)

1. **Twist a format** - same audience, changed package (e.g. "history in N minutes" -> "a city's
   history in N minutes, one 3D map").
2. **Merge two formats** - two proven packages into one (e.g. deep-sea scale comparison + horror story pacing).
3. **Carry a format** - a proven format into a market or language where it is missing. The new
   audience must already watch the topic; check with `discover.py` in that language.

## Open discovery (so the run finds what we did not think of)

- Seed widely: topic words x format words (`seed-queries.md`), plus every rising query Trends returns.
- Read web lists of new/fast-growing faceless channels and creator forums for topic words only;
  never take their numbers as data. Re-measure every channel yourself.
- Count channels you had never heard of. If fewer than a third of the shortlist is unfamiliar, the
  queries were too obvious: add rising queries and run again.
