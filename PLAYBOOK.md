# Daily video for the YouTube channel Yann's Ratings
Owner's request: one pixel-art explainer a day, published 18:00 Asia/Jerusalem, days 2-30 of `schedule.csv`. He is away: ask nothing.

## Each run
1. `git pull`. Read `schedule.csv`. If every row is `scheduled`, stop: the series is finished.
2. Keep a buffer: every row dated up to 3 days from today should be `scheduled`. Take the FIRST `todo` row if its date is within that window (or already past) and make that ONE video in this run. If the window is full, stop right away. Check Metricool getScheduledPosts (blogId 9371840) first and never post a title twice: if it is already there, only fix the csv.
3. Look up the facts (2-4 searches; NIH, universities, manufacturers, museums). No invented facts. Injuries stay clean and non-graphic.
4. Make `dayNN/film.py` and `dayNN/audio.py` following `PROMPT.md`, `STYLE.md` and the approved example `day01/`. Reuse `lib/engine.py` (drawing), `lib/art.py` (boy, cat) and copy helpers from `day01` (camera, PUNCH, SHAKE, bolt, burst, whip, icon, time map, all sound functions, groove). New scenes, setting and jokes for each topic; do not copy the day 1 storyline.
5. Check stills of every scene (`PYTHONPATH=../lib python3 film.py sheet x.png 1 2 3`), fix flaws, then `./render.sh NN`. It must print CHECK OK. Look at one contact sheet of the final file.
6. Commit and push to `main` (code + `videos/dayNN.mp4`; delete videos of posts already published, never of posts still waiting). Media link: `https://raw.githubusercontent.com/lukaanikit-tech/lukaayar/main/videos/dayNN.mp4`.
7. Metricool createScheduledPost, blogId 9371840, network youtube only, autoPublish true, 18:00 Asia/Jerusalem on the row's `publish_date`. If that moment has passed, use the next day whose 18:00 has no post, and move the dates of all later `todo` rows so that there is one a day. youtubeData: type short, privacy public, madeForKids false, title from the csv, category EDUCATION. Text: 1-2 sentences plus 3 hashtags.
8. Confirm with getScheduledPosts, set the row to `scheduled` with the post id, push. Report in Russian in two sentences.

## What the owner liked (approved version 2 of day 1)
30-40 s; hook question on screen in the first second; camera never still; something new every 1-2 s; cuts on a 120 bpm beat; a sound for every action plus music; funny side characters; the ending flows into the first frame. Captions 1-4 words, above y=400 of 480 (Shorts buttons cover the bottom).

## Simple words (owner's request after day 2; wins over PROMPT.md and STYLE.md)
Viewers found it too hard to follow. A 10-year-old must get it on the first watch, with poor English.
- One question, one answer, 3-4 steps. Leave out every fact the answer does not need.
- Everyday words only: no Latin, no science terms, no units, no formulas. "PEPSIN" becomes "TINY MOUTHS", "PH 1.5" becomes "SOUR AS LEMON". Simple, but still true.
- Compare each step with something from daily life (pump, door, sponge, scissors) and show that thing.
- At most 8-10 captions in the whole video, 2-4 short words each, on screen at least 1.5 s, one idea at a time.
- Keep the movement and sound rich, but only ONE main action per shot, held long enough to understand (about 3 s).
- Title from the csv; the post text in the same simple words.
- Before rendering, read only the captions in order: they must tell the whole story by themselves.

## Limits
Metricool's free plan publishes at most 20 posts per calendar month, so topics 25-30 are dated February 1-6. Never put more than 20 posts in one month.
Publish only to this channel. No other accounts, no purchases, no settings changes. If a step is refused, do not work around it: report it.
