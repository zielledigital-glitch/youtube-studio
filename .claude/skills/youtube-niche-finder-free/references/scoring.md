# Scoring and classification (implemented in scripts/score_niche.py)

Bands for every score: 🟢 71-100 strong, 🟡 50-70 fair, 🔴 under 50 weak.

## Channel level (channel_profile.py)
- **Baseline:** median views of the newest 60 long-form videos.
- **Outlier:** views >= 2x (and >= 3x) the median of up to 5 neighbours either side. Newest 2 videos skipped.
- **Momentum:** median of newest 10 / median of the 10 before. >= 1.5 is growing; under 0.5 is FADING.
- **Reach:** average views / subscribers. Above 1 = shown beyond subscribers.
- **Small and growing:** <= 100K subs AND (first upload <= 18 months OR <= 40 long videos)
  AND (momentum >= 1.5 OR reach >= 1, unless one hit carries the channel: CV > 1.5 with at most one 3x outlier)
  AND median views >= 1,000 AND not fading.

## Niche level
| Score | Formula | Source |
|---|---|---|
| Demand | log scale of the median of channel medians: 1K -> 0, 1M -> 100 | this skill |
| Breakout | 15 x channels with a 3x outlier + 20 x small growing channels, cap 100 | this skill |
| Openness | the LOWER of: TubeLab's mean(avg views / subs) / 1.1 x 100, and the same on median views / subs (one hit cannot inflate it); channels >= 1K subs, reach > 3x sample median left out | TubeLab "Unsaturated" formula + this skill |
| Money signal | advertiser tier (high 70 / medium 50 / low 25, judgment) + up to 20 for share of channels showing non-ad income + 10 if median share of 8 min+ videos >= 0.6 | this skill; NOT revenue |
| Production ease | (6 - difficulty) x 20 | judgment, see production-difficulty.md |
| Opportunity | weighted mean: demand .25, breakout .25, openness .20, money .20, ease .10; +10 if Trends rising, -10 if declining | this skill |

Also reported: TubeLab's Market Size formula (mean of each channel's top video / 1M x 100) for comparison.

## Verdict gates (first match wins; the number never overrides a gate)
1. **INSUFFICIENT DATA** - fewer than 5 on-topic channels profiled.
2. **AVOID** - policy risk high.
3. **UNPROVEN** - fewer than 2 distinct channels with a 3x outlier. One viral video is here.
4. **AVOID** - Trends declining and openness under 40.
5. **CROWDED** - openness under 40 and no small channel growing.
6. **AVOID** - more than half the channels fading (momentum under 0.5): a spike wearing off.
7. **VALIDATED** - 8+ channels, 3+ channels with 3x outliers, 2+ small growing, opportunity >= 60,
   demand >= 50, openness >= 50, and 3+ profiled channels also found by a relevance-sorted search.
8. **PROMISING** - everything else; the report names the gate it missed and what data would settle it.

## Exclusions
- Channels with likes/view under 0.002 and median views over 50K (likely paid views).
- Channels under 1K subs from Openness (ratios meaningless).
- Off-topic, wrong-language or not-animated channels never enter profiles.json.
