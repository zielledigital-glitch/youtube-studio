# Research, curiosity loops and hooks

## 1. Topic research (owner: niche-researcher, viral-intelligence-analyst)
A topic qualifies when all four hold:
- **Concrete image in one line.** "A town where every clock stopped at 3:12" beats "time is strange".
  If the premise cannot be drawn as one frame, it will not survive 9:16.
- **A question the viewer cannot answer yet** and wants answered in under 3 seconds of hearing it.
- **A payoff we can show**, not only say. If the answer is abstract, find the picture for it first.
- **Evidence it travels**: outliers in `research/runs/*` (score_niche.py verdicts, neighbour ratio ≥3x),
  comments asking for it, or a validated concept in `concepts_scores.tsv`. One viral video is a lead,
  not evidence.
Tools: `youtube-niche-finder-free` (discover.py, channel_profile.py), `yt-viral` (swipe.py formulas),
TubeLab free reads (get_video, get_video_comments, get_video_transcript). Never TubeLab `search_*`.

For history: start from a primary or reputable secondary source and note it in `00_research.md` before
writing a line. For fiction: write the "rules of the world" (what is possible, what is not) first; a
twist that breaks unstated rules is a cheat.

## 2. The curiosity loop
A loop = question opened + delay + answer that opens the next question. Plan them as a ladder:

```
Q1 (0-2 s)  "Why is the light already on?"          -> answered at 60-70% of runtime
  Q2 (5 s)  "Who logged the 3 a.m. entry?"         -> answered at 40%
    Q3 (15 s) "Why are the stairs dusty?"          -> answered at 25%, reveals a bigger Q4
  Q4        "Then who has been living up there?"    -> payoff / twist at 85-95%
```
Rules: never close a loop without opening the next one until the final payoff; the first loop closes
last; each answer must change what the viewer thought, not just confirm it. Shorts: 2-3 loops. Long
form: one spine loop + a new loop per chapter (every 60-120 s).

## 3. Hooks (first 1-3 s short, first 15-30 s long)
Write 3 hooks, score with retention-analyst (clarity, stakes, curiosity gap, visual in frame 1, can be
understood with sound off). Formulas that fit our genres:
| Formula | Example shape (write your own words) |
|---|---|
| Impossible observation | "The light was on. Nobody climbed the stairs." |
| Rule + broken rule | "Rule one of the night shift: never answer the hallway phone. It's ringing." |
| Second-person stakes | "You have ninety seconds before the door unlocks itself." |
| Wrong-era detail | "The photo is from 1890. The man is holding something that wasn't invented yet." |
| Countdown / ledger | "Day 1 of the evacuation. 400 names on the list. By day 3, 401." |
| The fork | "If the messenger had been ten minutes late, you would be speaking a different language." |
| Cold open on the climax | Start at the most tense frame, then "Three hours earlier..." (only once per piece) |
Banned: "In this video...", "Did you know...", greeting the viewer, channel name before the hook,
clickbait the video does not pay off.

## 4. Sound-off test
The first frame alone must pose the question (a strong image + at most 4 words on screen in Shorts).
Shorts autoplay muted for part of the audience; captions are always on.
