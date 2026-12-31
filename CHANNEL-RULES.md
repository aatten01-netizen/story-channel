# Channel Rules (every video follows these)

Topic (Andy, Nov 24, 2026): **true home and life stories - money mistakes, scams, home disasters.**
Channel promise in one line: *"Real stories of everyday disasters, and the 5-minute habit that would have stopped them."*
Every video ends with the matching printable from the store (see the shopify-store repo's PRODUCT-IDEAS.md).

`python3 check_script.py scripts/<story>.json` checks the measurable rules below (marked **[checked]**).
Fix every ERROR before rendering; WARNINGs need a reason.

---

## 1. Story structure (long video, 6-10 minutes)

| Part | Share | What happens | Scene types that fit |
|---|---|---|---|
| 1. Hook | first 10 s | The cost + the tiny mistake + a promise. | title |
| 2. Stakes | ~10% | Who this person is (no private full names), why the money/home mattered. | text, number |
| 3. Build-up | ~35% | 3-5 beats where it goes wrong, each beat a small "should have noticed". | text, timeline, quote |
| 4. The turn | ~10% | The moment it all lands. One big number. | number |
| 5. Fallout | ~15% | What it really cost: money, time, stress. Real figures from sources. | bars, number |
| 6. Don't be next | ~20% | 2-3 plain habits that stop this. General tips, not financial/legal advice. | text, bars |
| 7. Product + next | last 20 s | One soft line about the printable, then a tease of the next story. | text |

Shorts (30-55 s): hook, 3-4 beats, the number, one habit, "full story on the channel". No product pitch in Shorts beyond the pinned comment.

## 2. Hook formula (first scene) **[checked: 35 words max]**

`[Specific cost or loss] + [the small everyday mistake] + [why you should keep watching].`

Patterns to rotate (never the same pattern two uploads in a row):
- **Cost first:** "One missed letter cost this family their house. It took eleven months, and every warning was in their mailbox."
- **Mistake first:** "He answered one phone call from his 'bank'. Forty minutes later, his savings were gone."
- **Ordinary first:** "It started with a drip under the sink. Nine days later, the kitchen floor was in the basement."
- **Question:** "What does a forgotten $9 subscription cost over ten years? For one couple, more than a used car."

The hook's numbers must appear in the sources. No "you won't believe".

## 3. Pacing and length

- Narration speed ~150 words/minute. Long video: **900-1,600 words** total **[checked]**. Short: 75-140 words.
- One scene = one idea. Narration per scene **40 words max** (about 15 s) **[checked: error over 45]**, so the picture changes at least every 15 s.
- On-screen text: **14 words max** per scene **[checked]**; title cards 12. The screen shows the key phrase, the voice tells the story. Never put the full narration on screen (captions already do that).
- No more than 2 scenes of the same type in a row **[checked as warning]**.
- Pause (`"pause"`) 0.45 s normal, 1.0-1.5 s only right after the turn.

## 4. Look

Pipeline defaults (make_video.py): DejaVu Sans Bold, dark background, slow push-in, light grain, vignette, burned-in captions (7 words at a time; 4 in Shorts).

| Series | bg | fg | accent | muted |
|---|---|---|---|---|
| Money mistakes | `#0E0F12` | `#F4F1EA` | `#3FAE6A` (money green) | `#9A958C` |
| Scams | `#0E0F12` | `#F4F1EA` | `#D9483B` (warning red) | `#9A958C` |
| Home disasters | `#0E0F12` | `#F4F1EA` | `#E8A33D` (hazard amber) | `#9A958C` |

- Put the series colors in the script's `"style"` block. Same series = same colors, so viewers recognise it.
- Thumbnail: `thumb_text` **6 words max** **[checked]**, all caps (the pipeline does this), one number or object in it ("$41,000 PHONE CALL").
- Captions always on (`"captions": true`). Many viewers watch muted.

## 5. Voice

- Best: Andy's own voice (drop 01.wav, 02.wav... in `out/<story>/voice/`). Calm, plain, like telling a neighbour.
- Piper (free) is OK for uploads if marked as synthetic in YouTube Studio. espeak is for drafts only, never uploads.
- Second person in the lesson part ("check your..."), third person in the story part.

## 6. Truth and safety rules (non-negotiable)

- **Real cases only**, from at least **2 sources** with links **[checked]**: news reports, court records, FTC, CFPB, BBB Scam Tracker, insurance-industry reports, government sites.
- Private people: first name only or "a homeowner in Ohio". Never full names, addresses or photos of private people. Public court cases may use the names in the record, but default to first names anyway.
- Never write Andy's town, farm town or school town; say "southwest Wisconsin" if it ever comes up.
- Any number on screen must be in a source. If a source gives a range, say the range. Estimates are said out loud as estimates.
- Dramatised lines (things nobody recorded) are not shown as `quote` scenes. `quote` = real, sourced words only.
- **Scam videos explain how to spot and stop a scam, never how to run one.** No scripts a scammer could reuse, no step-by-step of the money-moving part.
- Lessons are general tips, not financial, legal or insurance advice. Say "talk to your bank / insurer / a licensed pro" where it matters.
- Never blame or mock the victim. The tone is "this could be any of us".
- No fake numbers, reviews, testimonials or income claims, ever.
- YouTube's inauthentic/mass-produced content policy: every video is its own researched story with its own script. No re-voiced copies of other channels, no templated "Top 10" fillers.

## 7. Product mention (the money part) **[checked]**

- Each script has `meta.product` with `name` and `url` (the store link Andy fills in once the store is live; use `"url": "STORE-LINK"` until then).
- The product name is said once, in the last scene, softly. Template:
  "If you want to make sure this never happens in your house, I made a simple [printable name]. It's linked in the description." 
- Description line 1 = the product link. Pinned comment = the same link.
- One product per video. Never link Andy's four companies (Bedrock Ag/Commodity Wire, Keel, the discipline company, the small business company).

## 8. Titles, descriptions, tags **[checked]**

- Title **60 characters or less** (warning) / 70 (error). Pattern: `[Person] + [small mistake] + [big cost]`, e.g. "He Ignored One Letter From the Bank. It Cost Him His House".
- Title and thumbnail say different things that add up (thumbnail = the number, title = the story).
- Description: line 1 product link, then 2-3 sentences of story, then "Sources:" (the pipeline adds them to upload.md; paste them in), then "General information, not financial or legal advice."
- 5-15 tags: the case, the type of mistake, "true story", "scam story"/"home disaster"/"money mistakes", the product type.

## 9. Banned habits **[checked phrases]**

- "Hey guys, welcome back", "before we start, smash that like button", any intro longer than the hook.
- "You won't believe", "shocking", "insane", "gone wrong" as filler, ALL-CAPS titles.
- Promising something in the title the video doesn't show.
- Fake urgency ("watch before it's deleted").
- Sad music over a real victim's photo. Real photos of private people at all.
- Income, savings or "this printable will save you $X" claims.
- Targeting or mentioning FFA, schools, colleges or students as an audience.

## 10. Before every upload (Andy)

1. `python3 check_script.py scripts/<story>.json` shows no ERRORs.
2. `python3 make_video.py scripts/<story>.json` and `--short`, then watch the whole thing once.
3. Check every number against the sources in upload.md.
4. Mark "altered or synthetic content" if the voice is AI.
5. Product link in description line 1 and the pinned comment.

## WHAT WORKS FOR STICK-FIGURE STORY VIDEOS (research, Dec 14, 2026; every script must follow)
1. HOOK IN 5-10 SECONDS. No intro, no "welcome back", no logo. Scene 1 says the most shocking true fact or the
   payoff question. Most viewers who leave do it in the first 30 seconds.
2. PROMISE MATCH. Scene 1 must say exactly what the title and thumbnail promised. A click-y title the opening
   doesn't back up kills retention.
3. CHANGE THE PICTURE EVERY 4-6 SECONDS. Keep each "say" to 1-2 short sentences and split long beats into more
   scenes (video 1 averaged ~11 s a scene: too slow). No long static scenes.
4. OPEN LOOPS + RE-HOOKS. Every ~60 s raise a new question ("but that wasn't the worst part") and answer it later.
   Don't save every good moment for the end: few viewers are left there. Put a small payoff every minute.
5. TARGET: 60-70% average view percentage on videos under 5 minutes. Andy/the bot checks the retention graph each
   week; a cliff in the first 30 s = fix the hook, a dip mid-video = cut that part next time.
6. THUMBNAILS: one clear emotion or object (shock, money, danger), high contrast, 2-4 big words. No horror bait,
   no giant red arrows.
7. TITLES: curiosity or a big number + plain words ("She Put $50,000 in a Shoebox for a Stranger").
8. SHORTS FEED THE LONG VIDEOS: under 60 s, hook in the first 2 s, the end line points to the full story or the
   series ("Full story on the channel"). Stay in the channel's lane so YouTube learns who to show it to.
9. STORY OVER VISUALS: simple stick art is fine; what wins is a relatable, emotional true story told fast.

## FORMAT TO STUDY: "Your Life at Every Level of ___" (Andy, Dec 14, 2026, from Arnie Finance, 166K subs)
What their channel does: one recurring character, second-person POV ("you"), a ladder of levels that escalates
(Level 1 small -> Level 10 extreme), cozy detailed scenes, ~28-30 minute videos (long = more mid-roll ads),
money-themed topics (winning the lottery, living on an island, surviving a blackout).
OUR VERSION (never copy their character, art, titles word for word or scripts):
- Our own recurring stick MASCOT (one named stick guy who stars in every video), our own Piper voice.
- Money Gone Wrong ladder series, grounded in REAL stories and real numbers at each level, e.g.
  "Every Level of Getting Scammed (from a $5 gift card to $50,000 in a shoebox)",
  "Every Level of Going Broke", "Every Level of Winning Money and Losing It All" (real lottery-winner cases),
  "Every Level of Debt". Each level = one real, sourced case or real statistic.
- Length: start at 8-12 min (8+ min allows mid-roll ads). Go longer only after retention holds 50%+.
- Alternate: one ladder video, then one single true story, so we learn which one the audience wants.

## ANIMATED SCENES (anim.py, Dec 14, 2026; Andy approved the test clip direction)
Any scene can carry an "anim" key instead of a static stick beat:
{"set": "room|street|bank", "time": "day|night", "camera": {"zoom": [1.0, 1.15], "pan": [0, 80]},
 "actors": [{"who": "her|him|scammer|mascot", "x": 700 or [300, 760], "act": "walk|talk|phone|shock|sad|point|wave|idle",
             "then": "<act after walking>", "flip": true}], "props": [{"art": "phone", "x": 840, "y": 560, "size": 160}]}
Use it for most story scenes: characters walk in, talk, react; camera slowly pushes in. Vary sets and day/night.
New sets get added to anim.SETS as stories need them (kitchen, car, office...).

## SOUND + THUMBNAILS (Dec 14, 2026)
- Sound: sfx.py adds rain (night room), city hum (street), footsteps (walking actors), a phone ring (phone prop),
  a whoosh on cuts and a soft music bed, mixed under the voice automatically. Turn off with "sfx": false.
- Thumbnails: put "thumb_anim" (an anim scene, zoomed in 1.4-1.6 on the key moment, one clear emotion like shock)
  and "thumb_text" (2-4 huge words, e.g. "$50,000 GONE") in meta. Optional "thumb_color". Every video and Short
  gets one.

## TOON LOOK (Dec 17, 2026; USE THIS FOR EVERY NEW VIDEO AND SHORT. Replaces stick.py, anim.py and the "stick" look)
Engine: toon.py (sets, people, props), toon_video.py (voice, sound, fast render), sfx.toon_track (sound + music).
Model to copy for structure and quality: scripts/every-level-scammed.json (117 shots, 9:14). Read it before writing.
- Script: "style": {"look": "toon"}, "captions": false. Each scene: "type": "text", "text": "", "say", "pause", "toon".
  toon = {"set", "night", "cam": [x, y, zoom, x2, y2, zoom2], "cast": [...], "fx": [...], "hud": ["LEVEL 4", "$70,000"]}.
  All sets, acts, faces, items and fx are listed at the top and in SETS / POSE / ITEMS / FX in toon.py.
- ONE SHOT = ONE IDEA, 1-2 short sentences, about 4-5 seconds. 100+ shots for a 9-minute video. Never the same set and
  framing twice in a row. Show the line being said (he sends money -> money flies), don't just park a person there.
- BUCK (green beanie) is our mascot. He opens the video, plays the everyday victim, and comes back at the end.
- Cold open, first 15 seconds: the two wildest true facts in the video, then the promise. No intro.
- A level card ("level" fx) for every chapter in ladder videos. Chapters go into upload.md by themselves.
- Punch words ("words", "stamp", "count") on the key number or twist only, about one shot in three.
- Sound is automatic: pops, dings, stamps, cash, footsteps, music that drops out on level cards. Don't add your own.
- People in dark sets get a light outline by themselves. Standing people: x 300-1600, ground is automatic.
- Shorts (--short): keep people at x 760-1160, one or two at a time; "phone" at x 1250 or leave it out; put "words" at y -420 (above the heads).
- Thumbnail: meta.thumb_toon (a toon scene, people at size 2.0, y 1370, words top and bottom, faces uncovered).
- Until the printables store is live: "no_product": true in meta, and no product line. Never publish "STORE-LINK".
- VOICE (Andy, Dec 17, "make it sound human"; he picked Voice A): Kokoro am_michael, free. Install: pip install kokoro-onnx; toon_video.py
  downloads the model by itself. This replaces Piper ryan-medium everywhere. Recording takes about 8 minutes for a 10-minute
  video, so run `python3 toon_video.py scripts/x.json --voice-only` first, then `python3 make_video.py scripts/x.json`.
  Write like people talk: contractions, short and long sentences mixed, so the voice has something to act.
- Say it out loud: if the voice gets a name wrong, add it to SAY in toon_video.py (Madoff -> Maydoff).
- Check before shipping: render stills of every shot (python3 toon.py scripts/x.json <n> out.png) and LOOK at them.
- A new story may need a new set or prop: add it to toon.py in the same flat style (that keeps videos from looking alike).

## SHORTS (Dec 18, 2026; Andy: one a day, high quality, something people would watch). THESE WIN OVER OLDER SHORTS RULES
Models to copy: scripts/shorts/make_scripts.py (three finished Shorts). Build: python3 toon_video.py scripts/shorts/<x>.json --short
- SUBJECT: wild TRUE stories where money goes wrong (company blunders, lost fortunes, contests that backfired, strange bets).
  Not the same scams as the full videos. Same lane as the channel, so a Short viewer has a reason to watch a full video.
- LENGTH 35-50 s, 110-150 words, 14-18 shots, about 3 s each. Shot 1 is the wildest fact, said in under 5 s. No intro.
  Something new every 3 s. The last line loops back to the first. No "follow for more", no pitch.
- Captions are automatic (1-3 big words, the spoken one in yellow) at leg height. Use "cap" when the voice needs numbers
  spelled out ("say": "eighteen dollars", "cap": "$18"). "words", "count" and "stamp" go at y -380 to -440 (the top of the screen).
- Counts need "rate": .5 so they reach the real number before the cut. Never let a wrong number be the last one seen.
- The punchline must not show before the voice says it: give the reveal its own shot.
- People at x 760-1160, size 1.15 (two people) or 1.3 (one). Tags above props (y 440-500), never at leg height.
- Every Short needs at least one new prop, set or gag drawn for that story in toon.py. No two Shorts in a row in the same sets.
- If people were hurt, say it plainly and drop the jokes for that shot. Living people: only public, reported facts, no names needed.
- Check EVERY shot in the finished video, not 3 frames. Fix covered faces, cut-off words, empty shots, then ship.

## PACE (Andy, Dec 18, 2026; wins over older pace notes)
One Short every day plus two long videos a week (Tuesday and Friday). He liked the first three Shorts: keep that quality.

## UPLOADING SHORTS (how it worked, Dec 18, 2026; only from a chat with Andy, after his OK)
YouTube Studio in his Chrome. Files must be under 3.8 MB for that uploader: re-encode a copy with libx265 two-pass, about
400-550 kb/s plus 112k AAC (looks the same). List sources by name in the description: links are not clickable yet and flag red.
Settings: not made for kids, AI use Yes, tags, schedule 5:00 PM Central.

## VOICE + ANIMATION UPGRADE (Andy, Dec 21, 2026; newest rules, win over older ones)
Andy wants the voice and the animation clearly better. Every run spends real time on both until LOG.md says "VOICE UPGRADE DONE" and "ANIMATION UPGRADE DONE".
VOICE (free, local only):
- Keep Kokoro, but make it sound like a real storyteller: write scripts for the ear (short sentences, contractions, questions, a beat of silence before punchlines and numbers).
- Vary speed per line (slower for big numbers and twists, faster for setup), add 150-400 ms pauses at commas/beats, light room tone, gentle compression and EQ so it sounds full, not thin. Loudness about -14 LUFS.
- Test other free Kokoro voices and blends against am_michael on the same 20-second line; save samples in docs/voice-upgrade/. Only switch if clearly better; otherwise keep am_michael with the new pacing.
ANIMATION: follow the ANIMATION UPGRADE list in the bot prompt: real cartoon people (bodies, clothes, hair, faces with expressions, lip-flap to the audio, blinks), smooth eased motion, camera moves, full colored sets, money that looks like money. Side-by-side stills in docs/animation-upgrade/ before switching.
PUBLISHING: the free vidIQ plan uploads only 3 YouTube videos a day. Create every post as a vidIQ draft with its publishAt; a separate daily task publishes up to 3 pending drafts each night. Never upgrade or pay.

YEARS (Andy, Dec 21): years must be spoken the way people say them ("nineteen ninety-nine", "two thousand five", "twenty twenty-one", "the nineteen nineties"). toon_video.py speak_years() does this for the voice automatically; never write years as words in captions, and listen to every year in a finished video.

## FIRST 3 SECONDS (Dec 28, 2026; newest, wins over older Shorts rules)
The Shorts feed is a swipe test, so the opening decides most of it. Looked at frame by frame, our first shot sits almost
still for about 3 seconds in most Shorts, and the number often shows up a second or more late. Fix both:
- Something big moves in the first half second (object drops in, person runs in, money flies off, door slams). No standing still.
- The famous name OR the money number is on screen in frame 1. Counts that start at zero hide it: show the final number at once.
- First cut by 2.0 seconds. First sentence is 10 words or fewer and holds the brand and the mistake. Don't open on a year.
- The first frame must make sense with the sound off.
- Make two openings for each Short, compare stills at 0.0, 0.5, 1.0 and 2.0 seconds, keep the better one, and log which style won
  (A = person reacting, B = object or money moving).
- Long videos: YouTube recommends Shorts and long videos separately, so a Short doing well won't lift a long video by itself.
  Mention the longer story in the Short's last line. Andy can add the "related video" link in YouTube Studio.
- JUDGE BY: engaged views / views (best three so far: 52-60%), average percent watched, and views at the same age.
  Under 45% engaged = the opening failed. Under 65% watched = the middle dragged. Write one line in LOG.md each Sunday.

## PUBLISH QUEUE (Dec 28, 2026)
Every vidIQ draft you create gets a WAITING row in PUBLISH-QUEUE.md (time with offset, type, title, full postId) in the same run,
and DONE plus the link once it is published. The nightly task reads only that file. A draft with no row never goes up.

## VOICE v2 + BUG FIXES (Andy, Dec 31, 2026: "the voice sounds too much AI", "fix little bugs"; newest, wins over older voice rules)
- voice.py makes the voice now (install: pip install kokoro-onnx==0.7.0 onnx cairocffi scipy). It reads lines together as paragraphs, so
  write scripts as talk that runs on: contractions ("Yahoo's", "that'd"), short answers ("No. Too low."), a question now and then.
  Don't write every line as its own headline. "beat": .5 on a scene holds the silence after it. A Short over 55 s: VOICE_SPEED=1.08.
- Never go back to single-line recording, speed over 1.1, or a moving loudness filter (dynamic loudnorm): that was the robot sound.
- Voice stays am_michael until Andy picks from docs/voice-upgrade/ (A michael, B puck, C fenrir, D blend).
- Fixed in toon.py: ear was drawn on the cheek, pants came out under the shoes, broken outlines in dark sets, the bitcoin B, charts over
  faces and cut off before they finished, wrong numbers while counting, wall signs behind big words, checklists over people, empty first
  frames. "back": true on a prop draws it behind the person: use it for big things (cars, crates) at size 95+, not toy size in front.
- Look at two frames of EVERY shot (25% and 85%) before shipping.

## FROM A VIDEO ANDY SENT (Dec 31, 2026; "AI cartoon niche", made by a company selling its own tool)
Use: something goes wrong in the first second; Buck stars in every Short (same character, new story each time); a real twist near the end;
one a day; AI label on; not made for kids. Under 70% "viewed" in YouTube Studio = the opening failed; people leaving halfway = the story did.
Same story with a new coat of paint gets channels demonetized as repetitive: never reuse a script shape two days running.
Don't use: fake "real photo" endings or made-up stories passed off as true. This channel's promise is that every story is real.

## NARRATOR: ROGER (Andy picked him Dec 31, 2026; replaces every Kokoro voice, he says those all sound AI)
- Roger is an ElevenLabs voice in vidIQ, voiceId CwhRBWXzGAHq8TQ4Fs17. One Short = 14 credits. Bots: don't spend credits on your own; Andy approves the plan first.
- Record with vidiq_voiceover_generate scriptLines (one per shot), copy each durationSeconds into meta.line_seconds, build with
  toon_video.py --short: the video then carries only effects and music, cut to Roger's lines. Then his recording gets mixed on top.
- Mixing is free once assets.vidiq.com is on Andy's allowed domains; through vidiq_compose it costs about 15 more credits a Short.
- ready/shorts/2027-01-06-new-coke-roger/ has NO narration yet. Don't upload it. Recording: job_b44185fd-912f-4871-bd76-82b7360e827a.
