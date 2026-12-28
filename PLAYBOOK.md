# Daily video for the YouTube channel Yann's Ratings
Owner's request: one pixel-art explainer a day, published 18:00 Asia/Jerusalem, days 2-30 of `schedule.csv`. He is away: ask nothing.

## Each run
1. `git pull`. Read `schedule.csv`. If every row is `scheduled`, stop: the series is finished.
2. Keep a buffer: every row dated up to 3 days from today should be `scheduled`. Take the FIRST `todo` row if its date is within that window (or already past) and make that ONE video in this run. If the window is full, stop right away. Check Metricool getScheduledPosts (blogId 9371840) first and never post a title twice: if it is already there, only fix the csv.
3. Look up the facts (2-4 searches; NIH, universities, manufacturers, museums). No invented facts. Injuries stay clean and non-graphic.
4. Make `dayNN/film.py` and `dayNN/audio.py`. THE MODEL IS `day06/`: the owner approved it on Dec 29 ("exactly like this") for all remaining videos. Same quality, hero, close-up cutaway, blood level, long healing part, rhyming caption pairs, sound locked to the beat. Reuse `lib/kit.py`, `lib/dummy.py`, `lib/tissue.py`, `lib/song.py`, `lib/art.py` (cat). About 36-45 s, 8-10 scenes. Where older rules here, in `PROMPT.md` or `STYLE.md` differ from day06, day06 wins; the injury and limits sections always hold. New place, new object, own poem, own tune and own jokes for each topic: do not just swap the object in the alley film.
5. Check stills of every scene (`PYTHONPATH=../lib python3 film.py sheet x.png 1 2 3`), fix flaws, then `./render.sh NN`. It must print CHECK OK. Look at one contact sheet of the final file.
6. Commit and push to `main` (code + `videos/dayNN.mp4`; delete videos of posts already published, never of posts still waiting). Media link: `https://raw.githubusercontent.com/lukaanikit-tech/lukaayar/main/videos/dayNN.mp4`.
7. Metricool createScheduledPost, blogId 9371840, network youtube only, autoPublish true, 18:00 Asia/Jerusalem on the row's `publish_date`. If that moment has passed, use the next day whose 18:00 has no post, and move the dates of all later `todo` rows so that there is one a day. youtubeData: type short, privacy public, madeForKids false, title from the csv, category EDUCATION. Text: 1-2 sentences, then the hashtags: ALWAYS `#shorts` first (owner's request), then 3-4 of your own that fit this topic.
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

## Sound and picture "in rhyme" (owner's request)
The whole video must feel like one song. Model: `day02/audio.py` + `day02/film.py` (the cut after this rule), NOT day 1.
- Write the sound with `lib/song.py`: `Song.hit` puts every sound on the 120 bpm grid, `Song.note(t,k)` gives a note of the chord playing at that moment. Pitched sounds (pops, squeaks, boings, voices, drips) take their pitch only from `note`. Whooshes and risers use `Song.before`, so they end on the beat.
- Put the ACTIONS on the same grid in film.py (bites, steps, hammer blows on 0.5 s or 0.25 s), then the sound matches both picture and music. Cuts only on 0.5 s. The camera nods with the beat.
- Actions act as instruments: chewing or steps replace the drum, drips play a xylophone, five squirts play five notes.
- One tune runs through the whole film; its lines 2 and 4 end alike. Change chords, tune and instruments a little per topic so videos differ, but keep 120 bpm and the rhyme.
- MORE RHYME than day 2 (owner's request, from day 3 on). The captions form one tiny poem: EVERY caption rhymes with the one before or after it (AABB), no caption is left without a pair, and both lines of a pair have about the same number of beats. Write the poem first, then build the scenes from it. Example: LIGHT COMES IN / LET'S BEGIN. Words stay simple and the facts stay true: if a rhyme would lie, find another rhyme.
- The sound rhymes too: the two captions of a pair appear on the same beat of the bar and end with the same short 3-note sound, and the main action of the second scene answers the first with the same rhythm (call and answer).
- Music stays under the action sounds. No wall of noise: at most 2-3 sounds at once.
- 5-7 scenes of 3-5 s in total. Skip side facts even if they are fun.

## Injury topics (days 3-30, the owner's new list)
The story is how the body protects and repairs itself. The injury is only the start. Goal: gripping, never disgusting, so YouTube does not restrict it.
- Reference film: `day06/` (scenes, captions, sound). Hero code: `lib/dummy.py`; helpers and render loop: `lib/kit.py` (`pair` shows a rhyming caption pair).
- Hero: a funny adult crash-test dummy with a see-through body (bones, vessels, nerves visible inside), the same in every video. NOT the boy from days 1-2: no child is ever hurt. The cat may appear, never hurt.
- The moment of injury has two shots: on the hero only a comic flash with a few round drops; then an EXTREME CLOSE-UP inside the body as a cutaway (owner's wish, he loves this): skin, fat, vessel, muscle, and the object, tooth, nail or sting passes layer by layer on the beat, blood fills the channel. Use `lib/tissue.py` (`tissue`, `blade`, `wound`, `white`, `germ`, `builder`, `newflesh`) and extend it for bones, nails, teeth.
- One scene of blood up close: big red cells rushing past the lens.
- HEALING is at least a quarter of the film, in the same close-up with a calendar card (true days for this injury, from a source): guards eat germs, builders fill layer by layer, new skin or bone closes, a small scar.
- Cutaway look stays clean like a textbook: no torn flesh, no organs falling out, no real-looking human skin or faces, no suffering. Blood on the hero: a thin bright trickle, a few drops, a small puddle (`trickle`, `drops`, `puddle` in `lib/dummy.py`), weaker once first aid starts.
- Stabbing, bullet, arrow: no attacker, no fight, no hand holding the weapon, no advice on where or how it does more harm. Show what the body and the doctors do. No jokes about the hurt person here; the helper cells may be funny.
- Everything is an accident. Never show anyone hurting themselves on purpose.
- Scenes: alarm (nerve signal) / plug (platelets) / guards (white cells) / repair, or what truly happens for this injury. Venom, burns, lightning and blood loss have their own true story.
- One short caption near the end gives the right first-aid step from an official source (Red Cross, NHS, CDC, Mayo Clinic, MedlinePlus): for example leave a stuck object in, press on the bleeding, call emergency. Correct beats rhyme here. Never imply that a serious injury heals without a doctor.
- Post text: one simple sentence, the same first-aid step, hashtags as in step 7, without blood or gore words.

## A new place in every video (owner's request)
Never the alley again (day 6 only) and never the same place twice. Own background, light, weather, colours, passers-by and background sounds. The first aid and the last scene also happen in or near this place, not always in the same hospital room. If the place does not fit the true story, choose another one that is not in this list.
- Day 3, What Happens When an Arrow Goes Through Your Leg? medieval castle fair, archery field, sunny day
- Day 4, What Happens When a Dog Bites Through Your Hand? green park with a pond, autumn
- Day 5, What Happens When You Hit Your Finger With a Hammer? garage workshop full of tools
- Day 7, What Happens When a Bullet Enters Your Body? desert film set, Wild West town
- Day 8, What Happens When You Step on a Rusty Nail? old abandoned barn at sunset
- Day 9, What Happens When a Bone Breaks Through Your Skin? snowy ski slope
- Day 10, What Happens When You Get Bitten by a Venomous Snake? jungle trail by a waterfall
- Day 11, What Happens When You Cut Your Finger Deeply? cozy kitchen, cooking dinner
- Day 12, What Happens When You Get Third-Degree Burns? campsite by a lake, bonfire at night
- Day 13, What Happens When a Spider Bites You? dusty attic with old boxes
- Day 14, What Happens When Your Fingernail Gets Ripped Off? climbing gym with colourful walls
- Day 15, What Happens When You Get Hit in the Head? construction site high above the city
- Day 16, What Happens When You Tear a Muscle? running stadium, race day
- Day 17, What Happens When You Break Your Jaw? boxing gym with a ring
- Day 18, What Happens When a Fish Hook Gets Stuck in Your Finger? fishing boat on a misty lake at dawn
- Day 19, What Happens When You Get Bitten by a Shark? tropical beach and coral reef
- Day 20, What Happens When You Accidentally Swallow Glass? fancy restaurant
- Day 21, What Happens When You Get a Deep Puncture Wound? flower garden and greenhouse
- Day 22, What Happens When Your Skin Gets Torn Off? skate park, graffiti
- Day 23, What Happens When You Get Stung by a Scorpion? desert camp under the stars
- Day 24, What Happens When You Crush Your Finger in a Door? old train carriage on the move
- Day 25, What Happens When You Get a Splinter Deep Inside Your Skin? pirate ship deck, wooden planks
- Day 26, What Happens When You Get Struck by Lightning? golf course in a thunderstorm
- Day 27, What Happens When You Tear a Ligament? football pitch, big match
- Day 28, What Happens When an Infection Enters an Open Wound? farm with a muddy pig pen
- Day 29, What Happens Inside Your Body When You Lose a Lot of Blood? space station
- Day 30, How Does Your Body Rebuild Itself After a Serious Injury? hospital garden in spring, all helpers and places return

## Limits
Metricool's free plan publishes at most 20 posts per calendar month, so topics 25-30 are dated February 1-6. Never put more than 20 posts in one month.
Publish only to this channel. No other accounts, no purchases, no settings changes. If a step is refused, do not work around it: report it.
