# Free data sources: what each gives and what it cannot

| Source | Gives | Cannot give | Notes |
|---|---|---|---|
| yt-dlp search (`ytsearch`, results URL with `sp`) | video id, title, channel, channel id, views, duration | upload date, subscribers | `sp` filters: date (week/month/year), sort (views/date), length |
| yt-dlp channel `/videos` flat | subscribers, newest videos with views and duration | dates (one extra read per video) | `--dates` adds first and newest upload |
| yt-dlp single video (metadata) | upload date, likes, comments, description, tags, language | revenue | ~1-2 s each; used for dates and money signals |
| TubeLab `get_channel` / `get_channel_videos` (free) | subs, 120 newest long videos, per-video ratio and z-score, rough dates, outlier counts, monthly views estimate | audience, monetization, RPM (search-only fields) | responses ~75K chars, saved to file; read one at a time |
| TubeLab `get_channel_shorts` (free) | sample of Shorts with outlier flags | - | |
| TubeLab `get_video`, `get_video_transcript`, `get_video_comments` (free) | details, timed transcript, 100 top comments | - | hook = transcript events until startMs 45000 |
| Google Trends (pytrends, gprop=youtube) | relative interest 0-100, rising and top related queries | volumes | unofficial; may 429; retry later or use the website |
| Web search / fetch | new topic words, channel names, policy pages | trustworthy channel metrics | re-measure everything yourself |

## Forbidden
TubeLab `search_channels`, `search_outliers`, `search_related_channels`, `search_related_outliers`,
`search_trending_formats`; YouTube Data API keys; any paid API, scraper service or subscription;
logged-in sessions.

## Lost versus paid TubeLab (say so in reports when it matters)
No index-wide outlier search, no filter by channel creation date, no audience estimates, no
AdSense/lost-ads/terminated data, no RPM bands, no trending title formulas. Discovery therefore
depends on query breadth; run more queries rather than trusting a thin sample.
