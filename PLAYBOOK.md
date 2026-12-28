# Daily video for the YouTube channel Yann's Ratings
Owner's request: one pixel-art explainer a day, published 18:00 Asia/Jerusalem, days 2-30 of `schedule.csv`. He is away: ask nothing.

## Each run
1. `git pull`. Read `schedule.csv`. If every row is `scheduled`, stop: the series is finished.
2. Call Metricool getScheduledPosts (blogId 9371840). If the row for today or an earlier date is still `todo`, take the FIRST `todo` row. If all rows up to today are done, stop right away (the second daily run is only a retry). Never post a title twice: if Metricool already has it, only fix the csv.
3. Look up the facts (2-4 searches; NIH, universities, manufacturers, museums). No invented facts. Injuries stay clean and non-graphic.
4. Make `dayNN/film.py` and `dayNN/audio.py` following `PROMPT.md`, `STYLE.md` and the approved example `day01/`. Reuse `lib/engine.py` (drawing), `lib/art.py` (boy, cat) and copy helpers from `day01` (camera, PUNCH, SHAKE, bolt, burst, whip, icon, time map, all sound functions, groove). New scenes, setting and jokes for each topic; do not copy the day 1 storyline.
5. Check stills of every scene (`PYTHONPATH=../lib python3 film.py sheet x.png 1 2 3`), fix flaws, then `./render.sh NN`. It must print CHECK OK. Look at one contact sheet of the final file.
6. Commit and push to `main` (code + `videos/dayNN.mp4`; delete videos of posts already published). Media link: `https://raw.githubusercontent.com/lukaanikit-tech/lukaayar/main/videos/dayNN.mp4`.
7. Metricool createScheduledPost, blogId 9371840, network youtube only, autoPublish true, 18:00 Asia/Jerusalem today (after 17:45: tomorrow 18:00, or the next day with no post). youtubeData: type short, privacy public, madeForKids false, title from the csv, category EDUCATION. Text: 1-2 sentences plus 3 hashtags.
8. Confirm with getScheduledPosts, set the row to `scheduled` with the post id, push. Report in Russian in two sentences.

## What the owner liked (approved version 2 of day 1)
30-40 s; hook question on screen in the first second; camera never still; something new every 1-2 s; cuts on a 120 bpm beat; a sound for every action plus music; funny side characters; the ending flows into the first frame. Captions 1-4 words, above y=400 of 480 (Shorts buttons cover the bottom).

## Limits
Publish only to this channel. No other accounts, no purchases, no settings changes. If a step is refused, do not work around it: report it.
