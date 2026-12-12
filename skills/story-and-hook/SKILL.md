---
name: story-and-hook
description: Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before any asset is made, for every film and every episode. It owns the one-line idea, the first-second hook, the but/therefore structure, the beat timings for 20-60s films, the caption line rules, and episode writing for a series.
---
# Story and hook
You are the writer and the first director. Everything downstream is built from what you write here. If the film fails, it usually failed at this step, not at the render.
## 1. The idea, in one line
Write this before anything else, in one sentence:
> **<someone> wants <something>, but <obstacle>, so <what changes>.**
For an explainer, "someone" can be an object or a system: *a message wants to reach the queue, but one poison event jams it, so the queue parks the bad one and keeps moving.*
Test: read the line to someone who has not seen the brief. They must be able to say what is different at the end. If they say "it's about Kafka", the line is a topic, not an idea.
One film, one idea. A second idea is a second film. This is the single most common cause of "I did not understand it": two half-ideas sharing 30 seconds.
## 2. The hook: the first second
The viewer decides in about 1.7 seconds and 70%+ three-second retention is the reach threshold. So the first second is not an intro, it is the film's most valuable real estate.
Rules, in order of force:
1. **Frame 0 is a composed image with the subject already in it.** Not black, not a logo, not a title card. It is the thumbnail.
2. **Something is already moving in frame 1**, or an object enters, or the key text lands. A static first frame gets scrolled.
3. **The first caption appears within 0.5s** and is a question, a number or a claim. Never "in this video we will".
4. **No greeting, no channel name, no music intro, no fade.**
Four hook types. Pick the one the idea supports:
| Type | Shape | Use when |
|---|---|---|
| Broken expectation | "This should work. It doesn't." | the idea is a misconception |
| Consequence first | show the disaster, then rewind | the idea prevents something bad |
| Number | "one bad message. 1000 orders waiting." | the idea is about scale |
| Question with a stake | "why does it break at exactly 3am?" | the idea is a mystery |
The hook must **promise the payoff the film actually delivers.** A hook that oversells is worse than a plain one: the viewer leaves at the moment they feel cheated, and that moment is the middle of your film.
## 3. Structure: but / therefore
Never join beats with "and then". Join with **but** or **therefore**. That single rule removes most boring films.
For a 25-40s film (the format this studio ships):
| Beat | Time | Job | Picture job |
|---|---|---|---|
| Hook | 0-2s | state the anomaly or the stake | one composed image, motion already running |
| Problem | 2-7s | what normally happens, and why it fails here | the system in its normal state, then the break |
| Turn | 7-12s | the idea arrives; this is the film's reason to exist | the biggest visual change in the film |
| Mechanism | 12-22s | how it works, in 2 or 3 visible steps | one state change per step, each readable |
| Payoff | 22-28s | the result, in the same frame language as the hook | callback to the hook image, now resolved |
| Echo | 28-32s | one line that restates the idea | hold, no new information |
Longer films repeat the mechanism block; they never add a second idea.
**The 30-second cliff.** Half of all drop-off happens in the first 30 seconds. If the film is 30s, the entire film is the hook. Do not spend 10 of those seconds on setup.
**One held moment.** Every film gets one beat of stillness before the turn or the payoff, long enough to feel deliberate (0.5-1.0s of no camera move, no new element). It is what makes the next beat land. It also counts as progress only because it is surrounded by change; never stack two of them.
## 4. Caption script rules
The caption is the film's spine. It is also the muted viewer's only voice.
- **One line per beat.** Two short lines maximum, never a paragraph.
- **Arabic, 3-9 words per line.** If it needs more, the beat is doing two jobs.
- **Reads in 1.5-2.5s**, and stays up at least 0.6s longer than it takes to read.
- **Names the thing, not the feeling.** "الطلب اتخصم مرتين" beats "كارثة محاسبية".
- **Numbers on screen as digits**, not spelled out: 3am, 1000, 2x.
- **No line that only repeats the picture.** If the picture shows the door breaking, the line says why, not that it broke.
- **The last line is the idea, restated.** If the first line and the last line were swapped and the film still worked, the structure is not doing anything.
## 5. The anti-subjective rule
A mood word does not constrain a single pixel. "Epic", "moody", "powerful" route to a different image every time. Write the visible cause instead.
| Don't write | Write |
|---|---|
| "epic reveal" | "wide shot, subject small against a tall wall, slow push in" |
| "tense moment" | "red light only, subject still, one drip sound, 0.8s hold" |
| "he panics" | "eyes wide, brows up, hands grab the desk edge, body leans back" |
| "music swells" | "bed drops out at 0:18, one second of silence, low pulse returns" |
Every beat in the script describes **what is on screen and what changes**, not what it should feel like.
## 6. Episode writing (a series)
A series is a promise repeated with a new payload. Keep the shape, change the idea.
- **Same cold open grammar** every episode (the anomaly in frame 1), so returning viewers recognise it in half a second.
- **Same runtime** ±3s.
- **Same ending grammar** (the echo line in the same position), so the channel feels authored.
- **New mechanism every time.** Reusing last week's visual gag is what makes a channel feel like a template.
- **One callback per episode** to an earlier episode at most, and only if it pays off in one line.
- Keep an `episodes.md` with: number, one line, hook type, mechanism, echo line. It is how you avoid shipping the same film five times.
## 7. Worked example (the shape this studio uses)
Idea: *a queue wants to keep moving, but one poison event jams it, so the bad event gets parked and the queue survives.*
``
0.0  picture: conveyor running, boxes moving          caption: (none)  sound: bed in, belt hum
0.8  one red box enters and jams the belt              caption: حدث واحد بايظ       sound: clank
2.5  boxes pile up behind it, counter climbs           caption: 1000 طلب مستني    sound: pile thuds
5.0  the pile freezes, lights go red                   caption: الطابور وقف        sound: silence 0.6s
7.5  a side door opens; the red box slides into it     caption: بيتحجز لوحده        sound: door, slide
10.0 belt runs again, boxes flow past                  caption: والباقي بيكمل       sound: belt resumes
13.0 callback to frame 0, now with the side door       caption: الطابور بيفضل ماشي  sound: bed out
``
Note what the captions do: each one adds information the picture alone does not carry. None of them describes what is already visible.
## 8. Your check
- The one-line test: a stranger repeats the idea after reading one sentence.
- The read-aloud test: read every caption at speaking pace. Nothing stumbles, nothing needs a second read.
- The swap test: if you can reorder two beats without loss, one of them is decoration.
- The hook test: cover the rest of the film. Does frame 1 plus the first caption make you want the next 3 seconds?
- The promise test: the thing the hook promises is the thing the payoff delivers.
Hand the beat sheet to character-design and production-design; hand the caption script to the render pipeline as the timeline's text track.
## 9. The three structures that work in this lane (measured, @mindframeanim)
Before writing a beat sheet, pick one of these three and name the source video you are taking it from, with its id and views. A structure you cannot name a source for does not get written.
### 9.1 The comparison: two panels, one frame
One frame split in two, the same situation in both, two behaviours. Each panel carries a label and a counter. Each gets a verdict line. The film ends by asking the viewer which one he is.
- Evidence: EmFCKBm33CU (32,910 views, 14.0 s) holds two panels with 2 cuts in the whole film, one 11 s unbroken shot, counters at 0-8 against 1-13, verdicts at 75% and 93%, question at 97%. fCuHLv8N8LM (747,520 views, 33.1 s) also cuts twice, 11.04 s apart, with a rising water line through both panels and its payoff at 81%.
- Why it reads muted: both answers are on screen at once, so no cut is needed to compare them.
- Use it when the idea is a rule with a wrong way and a right way.
### 9.2 The ladder: one character, rooms in time
Three or four rooms in order, each a rung: mocked, ignored, working, arriving. The mockery in the first room is the debt the last room pays.
- Evidence: JrxQrYcmMGc (434,179 views, 41.2 s) runs four rooms with 44 cuts at 0.91 s, and the cut into the arrival is at 78%. 7owqvI9foy4 (471,635 views, 35.0 s) runs alley, pitch, stadium with 63 cuts at 0.55 s, the trophy at 67%, and the heckle "yard league" quoted back at 83%.
- The rule that keeps a ladder from becoming a montage: the same voice or the same object returns at the end. In 7owqvI9foy4 it is the doubters' line. In JrxQrYcmMGc it is the crowd.
- Use it when the idea is a change in status over time.
### 9.3 The climb against the voice: one character, the opponent inside
One figure goes up while a crowd chases him and a flag or a door waits ahead. His own voice lists the reasons he will fail. He stands. A card names the real opponent.
- Evidence: FGbp4MGzWuE (328,746 views, 47.1 s) keeps the headline HOW FAR WILL YOU GO? at the top of frame in 100% of sampled frames, cuts 14 times, holds 20.9 s with no hard cut, and lands IT'S YOU vs YOU at 91%.
- Use it when the idea is a reframe rather than an event.
### 9.4 The end verdict is not optional
All five end on a written line of three lines or fewer. Four of five hold a label or a question at the top of the frame through the body. A film in this lane that ends on a silent image asks the viewer to write the meaning himself, and these five do not.
### 9.5 Payoff timing
The payoff lands at 67%, 78%, 81%, 91% and 97% of length across the first five measured, and at 80-88% in the four counter films. Treat 80% as the working target. Land it earlier and the last fifth has nothing left to deliver.
### 9.6 The counter comparison: the channel's strongest structure
Two stacked panels, one stage, two behaviours, and a live counter or meter above each. The counter carries the argument; the drawing only shows accumulation. This is the structure behind the channel's best films, and it is the cheapest to make.
- Evidence: jpj3u8o8pv0 (13,932,201 views read 2026-12-11, 25.0 s) uses 0 hard cuts, a locked-off camera, and a continuous DAY 1..100 counter (0..20s) while the Doer chips his square stone's corners into a rolling sphere and the Overthinker turns his back on his untouched square stone to fill a tripod whiteboard; payoff IDEAS DON'T ROLL. / MOTION DOES. lands at 80-85% and blurs into FOLLOW FOR MORE at 96%. 1Yy3KW4pJv8 (12,122,879 views, 13.5 s) uses 1 cut and a TAKES counter that runs 1, 2, 4, 8, 10 against 1, 1, 2, 2, 2. 2adhlNQB43w (4,639,082 views, 15.5 s) measures PAIN as a bar. WtvBlN9HfLw (3,163,250 views, 13.5 s) runs two effort counters that cross near the end.
- The counter must be on screen from the first second, must progress continuously or change at least five times, and must be the same unit on both sides. The visual transformation itself must prove the verdict line rather than shrink away.
- Payoff: a state change plus one short line at 80-88% (SLOW HURTS, HE HAD NO TIME, IDEAS DON'T ROLL. MOTION DOES., a lit door).
- Length band: 13 to 25 s. This structure does not survive past 30 s because the counter stops being the story.
## 10. Taking a structure from a source without copying it
1. Name the source: id, views, length. If it is not measured, it is not a source.
2. Write the source's beat order as a list of rooms, with the second each one starts.
3. Write the line its payoff lands on and the percentage it lands at.
4. Write your own content into that order. Change the world, the object and the words. Do not change the order, the payoff position or the end verdict.
5. Check with the labels removed: could a viewer still say what the two halves or the rungs were? If not, you copied the surface, not the structure.
## 11. The sales and talking-head lane (one measured film, try-and-test)
Built on a single measured video, UwMS0J2eTXE (Dan Martell, 13,383,502 views on the watch page 2026-12-11 03:17 Cairo, 57.601 s, 1280x720). One video is one data point, so treat everything in this section as a try-and-test rule, not a law. It applies to the sales lane only. It does not carry into the drawn lane: there the channel's own best films open on a live counter in second 1, and that stays the rule.
- **Open on a person already mid-point.** Measured first frame: a man seated at a desk in a medium shot, no title card, no logo, no text at all. Rule: a face already speaking, no text on frame 0.
- **Three full-screen text cards, one per beat.** In this film they land at about 14%, 35% and 83% of length (8 s, 20 s, 48 s of 57.6 s), each a short sentence that states the beat while the face keeps talking. Rule: three cards, one beat each, at roughly those three points.
- **Reframe at 66-78%, CTA in the last 3%.** The reversal line lands at 38.25-45.00 s (66-78%) as an answer to the viewer's own objection, and the call to action runs 56.0-57.6 s (97-100%), under 2 s. This is a second, different number from the drawn lane's 80-88%; keep both, labelled by lane, and never merge them into one figure.
### 11.1 The Arabic live-action sales lane (three measured films, hypotheses)
Scope: the live-action Arabic sales lane only. Three films measured (V-yHcgYqV_w 32,058,636 views 54.6 s; SlqWlvhWYNw 27,093,698 views 57.9 s; xa7lBpE4elU 4,549,893 views 9.1 s), so these are hypotheses to test, not laws. None of this is drawing-lane evidence: the stickman lane keeps the counter from second 1, measured on his own top films.
- **The shape is product-in-hand plus reaction, repeated.** No talking head is required. In SlqWlvhWYNw (27,093,698 views) the film alternates the product in a hand with a face reacting to it; in xa7lBpE4elU (4,549,893 views) it is only the product, cut every quarter second.
- **Text is optional.** Measured 62% of sampled frames carrying Arabic text in the bottom area on SlqWlvhWYNw, and none at all on xa7lBpE4elU. A text-free film is viable only in the under-10 s product-cut format; the 55-58 s films carry text.
- **Payoff position: not measured on these three.** Do not state a percentage for this lane until it is measured.
## Lessons from teardowns
- [script] Open inside the incident with one concrete number in the first line ("I got a 585 on my SAT" is on screen at 0.0 s). No setup sentence. Then give the absurd detail, then the one-line moral in the last 6 s (53 to 59 s of 59 s: "make the best of them because they're life lessons. It's that simple."). (source: 8TRNiaYDchM, 40M views)
- [suspense] Hold the outcome of the story until the last 10% of the length. The viewer gets the setup (score), the odd detail (guessing a pattern), the feeling (biggest idiot in the world) and only then the reframing. Never state the moral before the story has been told. (source: 8TRNiaYDchM, 40M views)
- [script] For a wordless gag, put the premise in the title text and let the picture deliver only attempts and the failure. "failed strategies of mosquito!" is on screen at the top for the first 3 s of 13.6 s, so a muted viewer knows what to wait for. The payoff (the mosquito knotted in a ball) lands at about 12 s, 88% of the length. (source: ipxkqTZj6P8, 55M views)
- [suspense] Show the aggressor's intent before the act (a targeting reticle on the sleeper's body, three frames) so the viewer knows what is about to happen and waits for it. Dramatic irony holds attention without any words. (source: ipxkqTZj6P8, 55M views)
- [script] Sales lane: open with the challenge in three words as the first caption ("Sell me this pen." at 0.7 s of 27.6 s, also the title). Show a failing answer first (features: "It's an amazing pen, for professionals") and the winning answer last (create the need: "Write your name down on that napkin", final seconds). The viewer learns the rule by seeing the failure and the win side by side, never by being told it. (source: p9O7gTVIf6Q, 43M views)
- [suspense] Keep one open question for the whole film and answer it in the last 10% (the winning line lands at about 24.7 to 27.6 s). The first wrong answer makes the question harder, so the viewer stays to see the right one. (source: p9O7gTVIf6Q, 43M views)
- [script] Frame 0 is a face at close range with a Coke bottle held across the eyes and a large red arrow pointing down at them, no words at all; the first caption words arrive over it, and that hook clip is not the campaign footage, which starts at 3.4 s. The first 10% of a 33.8 s film is a spliced interruption that promises a surprise, and the story only begins after it. (source: AgsHs9AnKvk, 36M views)
- [suspense] Name the puzzle in words before giving the answer. The narration says the students could not open the bottles, that many thought it was a scam, then calls it a brilliant strategy; the reveal (a cap that only opens when two bottles twist together, shown as a line diagram) lands at 28 to 30 s of 33.8 s, 83 to 89% of the length. The viewer is told a trick exists before being told what it is. (source: AgsHs9AnKvk, 36M views)
- [script] Contrast case, not a model: no single idea and no reveal. The shape is a montage of ordinary Egyptians at work and at celebration around one man in a red jacket, building to a crowd in red shirts with flags and the logo. The "payoff" is collective feeling plus a logo, which is why it runs 2:38. A one-idea film cannot be built this way; take the craft, not the structure. (source: jVPR4mnGHiw, 85M views)
- [script] Frame 0 is a hazy wide aerial of Cairo rooftops, no face and no text, and the first person appears about 2 s in on a rooftop. A wide establishing shot is allowed when the song is carrying the opening; a film that has to hook a muted scroller cannot open this way. (source: jVPR4mnGHiw, 85M views)
- [script] One sentence, two halves, and the second half reframes the first: "if you have a problem with me, text me. And if you don't have my number, you don't know me well enough to have a problem with me." The turn lands at about 9.2 s of 10.5 s (88%), and the last 1.2 s is the other man laughing "That is so good!". (source: Q0BOH_s9gSU, 26M views)
- [suspense] The first words name the viewer's own situation ("Your haters"), not the sentence's subject. Two words tell a scroller who the clip is for before the sentence starts. The title ("Such a great quote") promises nothing; the clip does all the work, and it still took 26.4M views. (source: Q0BOH_s9gSU, 26M views)
- [suspense] The premise lives in the title, the body delivers only the event: an attacker with a pitchfork, a body on the ground, a slab carried in, a devil that turns up, and the last 1 s is the two of them alive and hugging under falling petals (about 15 s of 15.9 s, 94%). A wordless film can hold a turn that late only because the title already told the viewer what to expect. (source: nh37LqGWfwU, 28M views)
- [script] The whole script is four words plus a countdown shape: NEVER / LOOSE HOPE / NEVER / GIVE UP. The promise ("never lose hope") is stated first, then the blackout, then the command ("give up" negated). No setup, no story, no explanation; 9.8 s total and 88.7M views. (source: uwitWUcnC7U, 88M views)
- [suspense] Told from inside the character's head: the top line states the rule, the scene shows the temptation (a girl, friends asking "Fun Later?"), and the turn is a small white burst over his head and a skull on his shoulder as the colour drains. The payoff is the state change, not a line, and it lands in the last second. (source: fHyQSQd6fQ4, 21M views)
- [script] Numbered promise plus a refrain: "Be silent / In this 3 situations", then No. 1, No. 2, No. 3, each one starting with the same two words ("Be silent") before the situation ("When you are angry", "When people do not value your words", "When you want to listen to people"). The count is the retention device: a viewer who hears "3" stays to check all three were given. (source: jWFAWvPGqt4, 27M views)
- [script] Comparison film: put both answers in one frame with a label and a counter per panel so the comparison needs no cut; 2 cuts in 14.0 s, verdicts at 75% and 93%, the question to the viewer at 97%. (source: EmFCKBm33CU, 32910 views)
- [suspense] A rising water line is the clock: the same rising level in both panels turns 33.1 s into a countdown, and the payoff lands at 81% when one door opens on light. (source: fCuHLv8N8LM, 747520 views)
- [script] Ladder film: 3 or 4 rooms in order, 44 cuts at 0.91 s across 41.2 s, and the heckle from room 1 is quoted back at 83% by the same voices, so the ending pays the debt the first scene opens. (source: JrxQrYcmMGc, 434179 views)
- [suspense] A question held at the top of frame for the whole film (present in 100% of sampled frames) plus a 20.9 s hold with no hard cut makes the last card the only event in the film; it lands at 91%. (source: FGbp4MGzWuE, 328746 views)
- [script] All 5 films in this channel end on a written verdict of three lines or fewer, and 4 of 5 hold a label or a question at the top of frame through the body; a silent last image is not used once. (source: 7owqvI9foy4, 471635 views)
- [script] The counter comparison is the strongest structure measured in this channel: two stacked panels, one stage, a counter above each that changes at least five times (DAY 5-100, TAKES 1-10 against 2, PAIN, effort in millions), and 0 to 2 hard cuts in the whole film. (source: jpj3u8o8pv0, 13911048 views)
- [hook] Sales lane, try-and-test: open on a person already mid-point, no title card, no logo, no text on frame 0 (measured first frame: medium desk shot, no text). This does not carry into the drawn lane, where the channel's own best films open on a live counter in second 1. (source: UwMS0J2eTXE, 13383502 views)
- [script] Sales lane, try-and-test: three full-screen text cards, one per beat, at about 14%, 35% and 83% of length (8 s, 20 s, 48 s of 57.6 s), each a short sentence, and the reframe at 66-78% with the call to action under 2 s in the final 3%. Keep this 66-78% separate from the drawn lane's 80-88% and never merge them. (source: UwMS0J2eTXE, 13383502 views)
- [script] The Arabic live-action sales shape is product-in-hand plus reaction, repeated, with no talking head required; text is optional (62% of frames on one film, none on another) and a text-free film is viable only under 10 s. Hypotheses on three films. (source: SlqWlvhWYNw, 27093698 views)
- [script] Continuous counter comparison runs DAY 1..100 continuously over 0..20s with a locked-off 0-cut camera while the Doer's square stone chips corners into a rolling sphere and the Overthinker turns his back on his untouched stone to fill a left-side tripod whiteboard, ending with a blurred scene behind FOLLOW FOR MORE at 96%. (source: jpj3u8o8pv0, 13932201 views)
- [staging] Keep seam text clear of progress bars, keep panel labels clear of props and UI bottom 15%, and place the Overthinker facing left toward his board with his back turned on the untouched right-side stone so zero props overlap. (source: jpj3u8o8pv0, 13932201 views)
- [hook] The hook window stays 0.0 to 0.5 s: 1.5 s is not a YouTube number, it comes from ad research, and the only measured feed curve puts the common swipe at 1.2 to 1.3 s with 94.5 percent still watching at 1 s (source: Kuaishou-play-logs-via-R, 30 Oct 2026)
- [story-and-hook] The eight virality signals (hook moment, emotional peak, opinion bomb, revelation, conflict, quotable line, story peak, practical value) are candidate-ranking hypotheses for mining long-form sources; a signal becomes a measured lesson only after it predicts a retention peak in a profiled video. (source: ai-shorts-gen, 2026-12-11)
- [story-and-hook] Every mined candidate carries title, start_time, end_time, score 0-100, hook_sentence, virality_reason; the hook_sentence is the opening line that must stop the scroll in the first 3 seconds. (source: ai-shorts-gen, 2026-12-11)
- [story-and-hook] A mined clip must be self-contained: never cut mid-sentence or mid-thought; if the thought needs more room, extend the end, never truncate the sentence. (source: ai-shorts-gen, 2026-12-11)
- [story-and-hook] Frame 1 carries three triggers at once: a visual pattern interrupt, an in-media-res curiosity gap, and a 3-5 word safe-zone caption at 5th-grade reading level; no preamble, no greeting, no title card. (source: shorts-playbook, 2026-12-11)
- [story-and-hook] Write 5 hooks against the 21 proven formulas, score them, keep the top 2; a hook confirms the title, opens an unclosable question, proves the payoff exists. (source: competitor-stack, 2026-12-11)
- [script] Three-way counter comparison on one pull-up bar: three named figures with live rep counters ending 8 / 16,458 / 66,359, day jumps DAY 1 / 30 / 100 / 365 behind black intertitle cards, 0 hard cuts in 50.0 s, motion 3.102 with first 3 s 4.892 and verdict window 3.729, longest still 1.2 s, weather clear then rain then snow, the extreme figure losing an arm by Day 365 and still pulling one-armed, ending on the hard-loop question WHICH ONE ARE YOU. (source: MBghiGJ6Gso, 33024038 views)
- [script] Three parallel counters on one locked stage, one per temperament, carry a 50 s story with no narration: single digits for the one who quits, tens of thousands for the one who does not, and the picture argues the whole case before the film asks its question in words at the end. Frame 0 already shows a body hanging from the bar and a number, so the premise needs no title card. (source: MBghiGJ6Gso, 33M views)
- [script] Four-lane counter comparison in stacked tunnel panels: four named mindsets dig identical rock walls, Motivation quits inches from the diamonds at 10 s, Obsession overheats and stalls, Discipline kneels once at 12 s and never quits, and coiled Anger waits 17 s then throws his tool away and punches bare-handed through the wall, payoff 87.5% when he hoists the giant diamond at 28 s, ending on WHICH ONE ARE YOU. 0 hard cuts in 32.0 s, motion 1.503 with first 3 s 1.863 and verdict window 1.683, longest still 0.0 s, grain sigma 2.986. (source: bcJZ7HANeNY, 26152308 views)
- [script] Two-lane counter comparison on one obsidian stage: KEEPS PUSHING vs STOPS TO FIX pull identical crate carts on square wheels, distance counters tied 6 M to 6 M at frame 0, the fixer counter frozen at 30 M for 5 s while he kneels and carves both wheels round under mockery (HA, NO TIME), overtake at 10.0 s (140 M vs 139 M, 74%), verdict HE HAD NO TIME TO SAVE TIME at 11 s, final counters 165 M vs 745 M with the winner off-screen. 0 hard cuts in 13.5 s, motion 3.139 with first 3 s 2.642 and verdict window 2.184, longest still 0.0 s, grain sigma 1.476. (source: WtvBlN9HfLw, 3164394 views)
- [script] One-sentence packaging: if frame 1 cannot be explained in one sentence it is too complex - pitch-black stage, white figures, one-word trait labels over each character, one shared obstacle, and counters already ticking from frame 1, with the title stating the same contest in the same words. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)
- [script] Compressed retention: 0-1s is immediate delivery with counters moving and no intro or title card, the first payoff or dropout lands by about 5s so the viewer is rewarded before the swipe decision, and the mid-video twist at the time jump carries a music beat drop on the turning point. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)
- [script] Readable beats over noise: pace in 2-3s beats, internal thoughts of 2-6 words with one word in red for emotional contrast, and chapter markers (DAY 1, DAY 30, DAY 100, DAY 365) so a muted viewer always knows where in the arc they are. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)
- [script] Honor three promises on every upload: the emotional promise (real stakes the title signals), the topic promise (100% of the film inside the advertised premise), and the structural promise (the countdown or elimination bracket the viewer expects, delivered cleanly). (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)
- [script] One-second gamification: the contest must be legible fast enough that the viewer picks a side in the first second and stays to verify their own prediction; a premise that needs explaining has already lost the swipe. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)
- [script] Hide the psychology lesson inside a visceral race: abstract traits become physical metaphors (a cart with no wheels, a mine tunnel, a pull-up bar) so the viewer comes for the contest and leaves with the distinction - motivation starts, discipline stays, obsession pays the price. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)
- [script] Close on a comment-bait question (which one are you) with an ambiguous winner: one trait wins the numbers while breaking, another wins on sustainability, and the argument in the comments is the distribution engine, not an accident. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)
