# Video brief: fill it before scripting, one per film

Copy this file to `build/briefs/<film>.md` and fill every line. **An empty field is a gate fail**, not a
detail for later: each line names the skill that owns it, and the skill's own threshold is the authority,
not this page. If a line genuinely does not apply, write why, in one line, and keep it.

```
film:                       lane (values/stickman · Closa sales · explainer · cartoon/what-if · kids · roblox · presentation):
date:                       owner order that started it:

SOURCE
measured source video id:              profile: profiles/<id>.json      views:
 or a written-spec exemption:       build/exemptions/<film>.exemption.json   (verdict EXEMPTED, never a parity pass)

AUDIENCE  [audience-persona-per-video]
seed viewer, exact person:
last 5 videos they completed:
their own words for the pain:
language / dialect:
length neighbourhood:

DEMAND  [search-demand]
phrase:                    pull: build/search-demand/<film>-<date>.json     pulled_at:
check: PASS / why not:

IDEA  [viral-mechanism-router · creative-script]
category / goal / duration / platform:
primary outcome of the category:
mechanisms chosen (opening + retention engine + payoff):
contraindication checked for each:
genuine difference from the source's formulation:

PACKAGING  [viral-thumbnail-design · hook-taxonomy-mandatory]
one promise, in one line:
title variants (3) + which won and why:
thumbnail words (<=4):
Frame 0 description:
stranger silent test (<1s, 5 people, how many got it):
stamp tests: 168px __ 120px __ grayscale __
zero title/thumbnail duplication: yes / no

HOOK  [hook-taxonomy-mandatory]
types:                     source scene:              most-exciting-scene cold open: yes
Frame 0 text (0-4 words):  first line:                first sound:
open question:             stakes:
partial payoff at:         full payoff at:            re-hook at:

STORY  [story-and-hook · hollywood-story-craft]
want / need:               antagonist force:
escalation (3 attempts, rising cost):
twist clue planted at:     verdict line:              loop back to Frame 0:

RETENTION  [retention-by-action · edit-and-rhythm]
unfinished task / contest that visibly resolves:
progress counter or board:
reveals, one per beat:
longest still, declared:            longest still, measured:

EMOTION  [emotion-prompt-library · emotional-voice-storytelling]
per-beat emotion + intensity:
sheets loaded:                      peak beat:                 end beat:

LOOK  [character-design · costume-and-wardrobe · production-design · lighting · colour-and-grade]
fingerprint (palette, figure, frame):
cast and wardrobe locks:            lane modesty rule applied where it applies:
colour script per beat:

ARABIC  [arabic-video-typography · arabic-ai-voice-pronunciation]
glyph check on every caption string (font, PASS):
safe-zone check:
voice lane:                         transcribe-back read: yes

SOUND  [sound-and-music · sound-library-sfx]
music: none (lane rule) / ordered by the owner on <date>
SFX ledger rows:                    deliberate silences, with reasons:
loudness measured (LUFS / dBTP):

SCORE  [virality-score-gate]
BEFORE score / interval:            exact title scored:         platform:
levers changed, one at a time, with re-scores:
AFTER score / interval / verdict:   AFTER title/thumbnail/transcript used:

VERDICT  [qa-gate]
gate.py: exit __ verdict __         motion QA: __   density: __
exemptions used, with reason:

PUBLISH  [marketing-and-distribution]
channel / account verified:         slot:
description first line + tags:
pinned comment:
link (no link = not published):

AFTER PUBLISH  [virality-score-gate calibration]
48h: views __ stayed/VVSA __ APV __ subs __ shares __
7d:
decision: SEQUEL (one variable) / REWORK / KILL / INCONCLUSIVE, and the lesson appended to:
```
