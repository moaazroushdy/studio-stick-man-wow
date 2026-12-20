---
name: viral-probability-gate
description: Pre-publish viral probability gate with precise timing/camera/edit measurement. Scores every Short/ad BEFORE upload (hook, VVSA proxy, retention design, share trigger, fingerprint, persona fit, packaging, measured pacing), outputs an honest probability RANGE calibrated to the channel base rate (never fake certainty), pass/fix/reject verdict, and a diagnosis tree naming the exact failing sentence/persona/beat. MANDATORY Gate 24 in ads-legendary pipeline and every video repo; runs with audience-persona-per-video, legendary-viral-shorts, shorts-stuck-diagnosis, platform-text-safe-zones, arabic-video-typography, arabic-ai-voice-pronunciation. Evidence-labelled (a) platform/academic, (b) large-sample industry data, (c) practitioner heuristic, (d) folklore — rejected.
---

# Viral Probability Gate — بوابة احتمال الفيرال قبل النشر

User order 2026-12-15: measure precisely (camera-angle change every 1s or
1.25s — exactly), prove effectiveness, prepare for a huge ad campaign,
maximum research, gate in the pipeline and Git before upload: "الفيديو ده
احتمال فيرال كذا، ولو ما فيرلش تعرف الغلط فين: الجملة؟ المستهدفة؟
البرسونا؟" — and measure everything so next time we fix from numbers.

## 0. The honest headline (a)

**No evidence proves cutting every 1.00s beats 1.25s or 2s.** The famous
"change the picture every 1.4s" is folklore (d): reverse-engineered from
fast winners, never a controlled comparison. Salganik/Dodds/Watts
(Science 2006, 14,341 people): social influence makes outcomes more
unequal AND less predictable; the best rarely fails completely, the worst
rarely succeeds, anything else can happen. Anyone claiming "92% viral"
before publish is lying mathematically. What quality does: raises the
probability and builds a floor. This gate therefore outputs a **range**,
calibrated to the channel's own base rate, and is itself calibrated over
time (Brier score) — a model never checked against outcomes is an opinion
wearing numbers.

What IS proven, narrower and stronger:
1. First 1–3s decide stay/swipe; platforms measure exactly that (a).
2. **State/meaning change** beats cutting: new information, escalation, a
   question opened, a result foreshadowed (a/b). A 10% zoom on a static
   image is not a new event for the brain.
3. Distribution signals are retention + satisfaction + sends to a named
   person (a: YouTube satisfaction matching; Meta sends-per-reach), not
   edit speed.
4. Rhythm should **vary** (1/f pattern in film, Cutting et al. a):
   metronome pacing suffocates; measure median + longest static stretch +
   coefficient of variation (CV), never the mean alone.

## 1. Precise measurement spec (the numbers, with tolerances)

Operational gates built from the evidence; recalibrate on own data after
30–50 videos. Fail an (a) row = reject. Fail one (c) row = documented
warning. Fail three (c) rows = re-edit. Heuristics never become religion.

| Parameter | Stickman story 25–45s | Direct ad 15–30s | Explainer/medical 30–60s | Ev |
|---|---|---|---|---|
| Frame 0 topic readable muted, ≤3 elements | mandatory | mandatory (product/problem) | mandatory | a/c |
| Proposition complete | ≤2.5s | ≤3s | ≤3s | a |
| Hook + foreshadow complete | ≤3.5s | ≤6s | ≤5s | a/c |
| First meaningful state change | ≤1.0s | ≤0.8s | ≤1.5s | c |
| Shot-length median | 1.2–2.8s | 0.8–1.8s | 2.0–4.0s | c |
| Shot-length P90 | ≤4.5s | ≤3.5s | ≤6s | c |
| Longest stretch, no state change | ≤3s (documented climax/silence ≤4s) | ≤2.5s | ≤4s | c |
| Meaningful pattern interrupt | every 2–4s | every 1.5–3s | every 3–5s | b/c |
| Camera angle/size/direction change | every 2–4s or per beat | every 1.5–3s | per point | c |
| Dead air | >0.4s reject unless documented dramatic silence | >0.3s reject | >0.5s reject | c |
| Shot-length CV (rhythm variance) | 0.35–0.9 | 0.3–0.8 | 0.35–0.9 | b/c |
| Caption reading speed | ≤17 CPS target, 20 hard cap | same | ≤15–17 older audience | a/b |
| Caption chars/line, lines, min display | ≤42, ≤2, ≥0.83s | same | same | a |
| Caption–audio sync | ±120ms | ±120ms | ±150ms | c |
| Hook alignment visual/spoken/text | 3/3 mandatory | 3/3 | 3/3 | c |
| Payoff position | after 70% of duration, tail ≤1s | CTA in last 20% | summary before end | c |
| Share trigger | ≥1 explicit named-recipient/identity/practical trigger | send or save reason | saveable practical value | a/b |
| Title/Frame-0 promise | delivered literally inside | same | same | a |

Context numbers (do not mix denominators): Meta paid hook rate (3s views ÷
impressions) median ≈20.9%, top decile 45%+ (b, 479 ads) — NOT comparable
to organic VVSA 70%. Creative ≈47% of ad-driven sales lift in ~500 CPG
campaigns (Nielsen Catalina, b): creative is the biggest lever we own.
MrBeast counted cut rate slowed 1.6s→2.6s/cut in 2024 by his own choice
for story (b/c): "faster = better" broke at its own author. OpusClip:
pattern interrupts ~every 4s associated with 58% vs 41% retention (b,
correlational). TikTok descriptive catalog: median scene 6.5s, 1–2-scene
and 11+-scene videos both outperformed the middle (U-shape, b, biased
sample — description, not causation).

### Measure the rendered file, not the plan
`scripts/measure_video.py VIDEO [--plan plan.json]` (ffmpeg+stdlib, no
deps): duration/fps/resolution, cut times + shot lengths + median/P90/CV,
visual-change events (frame-diff peaks, caption band excluded so caption
flips cannot fake visual changes), change-interval median/min/max, first
change, longest static stretch, loudness LUFS/true-peak, silence gaps,
spec verdicts, and plan-vs-actual hit rate within ±0.25s. A plan that the
render does not execute is a failed gate, however beautiful the plan.

Caption timing is measured from the approved voice track (word timings),
never guessed; Arabic captions follow arabic-video-typography +
platform-text-safe-zones (caption y990–1240 on 1080×1920 master box).

## 2. Scoring rubric (100 pts) → probability range

Score each factor 0–10, weighted. Every score needs one line of evidence
(frame/second/line quoted), never a bare number.

| Factor | Weight | What 10 looks like |
|---|---|---|
| Hook / VVSA proxy (Frame 0 + first 2s) | 20 | Tension/result readable muted <1s, ≤3 elements, foreshadowed payoff, proposition ≤3s |
| Retention design (But/Therefore, open loops, payoff >70%) | 15 | Every beat escalates or answers-and-reopens; no dead stretch > spec |
| Measured pacing (script output vs §1) | 10 | All spec verdicts pass; CV in range; plan-vs-actual ≥80% |
| Share trigger (named recipient / identity / practical) | 15 | Viewer can name WHO to send it to and why, unprompted |
| Persona fit (audience-persona-per-video sheet) | 15 | Sentence, dialect, generation, pain all match the sheet; wrong viewer leaves early by design (Kallaway) |
| Fingerprint / recognisable in 2s | 10 | Stranger describes the channel/format in 5 words |
| Packaging (title + Frame 0 promise, honest) | 10 | Promise delivered literally; searchable words; no clickbait debt |
| Loop / rewatch / save design | 5 | End feeds Frame 0, or saveable utility, declared lever |

### Calibration (mandatory honesty)
1. Define "viral" BEFORE scoring, per channel (e.g. >10× own median of
   last 50, or >1M engaged views/14 days). No definition, no probability.
2. Base rate from own history: k viral of last n → Beta(k+1, n−k+1).
   Example: 3/60 → base ≈5%, wide interval, honestly.
3. Rubric score acts ONLY as a bounded multiplier on the base rate:
   score <50 → 0.3×; 50–64 → 0.7×; 65–74 → 1×; 75–84 → 1.8×; 85+ → 3×.
   Hard cap: pre-publish probability never exceeds 35%, whatever the score.
4. Report as range + expected median outcome:
   "P(viral) 8–18%, expected 40–120K engaged views" — never a point.
5. Log prediction + score + persona + measured pacing for EVERY upload;
   after 30–50, compute Brier score and recalibrate multipliers. Update
   with real VVSA/APV/sends-per-1k/subs-per-1k vs own distribution once
   seed data lands (shorts-stuck-diagnosis takes over post-publish).

### Verdict thresholds
- **≥75 and no (a) failure → PUBLISH** (probability range stated).
- **60–74 → FIX ONE VARIABLE** (the lowest factor), re-measure, re-score.
- **<60 or any (a) failure → REJECT / rework hook or persona first.**
Paid campaign rule: no ad enters spend below 75; scale only winners by
measured hook/hold/CPA, one variable per iteration (PDCA).

## 3. Diagnosis tree — if it fails, exactly where

| Symptom in gate/post data | Root cause | Fix (one variable) |
|---|---|---|
| Frame 0 not readable muted in 1s | Hook visual failure | Tension/result in Frame 0, ≤3 elements, kill logo/fade/lead-in |
| Hook sentence generic ("في الفيديو ده هنتكلم…") | Sentence failure: delay/confusion/irrelevance/disinterest (Kallaway's 4) | Power word + action verb + foreshadow; proposition ≤3s |
| Right video, wrong people staying/leaving | Persona failure | Rewrite to persona sheet: dialect, generation words, pain; let wrong viewer leave early |
| VVSA ok, APV low, cliff at second X | Beat X bores/confuses | Rework beat X only; check static stretch at X in measurement |
| Pacing spec fails (static >3s / CV <0.35) | Metronome or dead stretch | State change (meaning, not zoom) every 2–4s; vary rhythm fast–medium–peak–medium–fast (Hoyos) |
| Good retention, no shares/subs | No named recipient / no fingerprint | Share line to a named person + recognisable assets + series promise |
| Title CTR high, retention collapses | Promise debt | Deliver title literally or retitle honestly |
| Everything passes, still stalls ~1K | Seed exhausted / niche door too narrow | shorts-stuck-diagnosis; widen Frame-0 entry, same format |

## 4. Per-video gate sheet (filed with every upload)
Persona sheet link · rubric scores with evidence lines · measure_video.py
JSON · probability range + definition + base rate · verdict · one-variable
fix if any · post-publish: VVSA/APV/sends-per-1k at 48h + 14d · outcome
vs prediction (feeds Brier calibration). No sheet = not published.

## Sources (essence, own words)
Academic/official (a): Salganik/Dodds/Watts Science 2006; Berger &
Milkman / Contagious STEPPS (awe strongest sharing predictor); Cutting
film-pacing 1/f; TikTok Ads creative best practices (proposition ≤3s,
hook ≤6s); YouTube satisfaction/VVSA definitions, no official threshold;
Meta Mosseri Jan 2025 (watch time, likes/reach, sends/reach); Netflix/BBC
subtitle CPS. Industry data (b): Nielsen Catalina creative 47% of sales
lift; Meta hook-rate benchmarks 479 ads; OpusClip interrupts; FYPNow
TikTok anatomy (descriptive). Practitioners (c): Jenny Hoyos (hook ≤3s,
foreshadowing, roller-coaster pacing, ~90% retention target hers not
universal); MrBeast memo + 2024 slowdown; Kallaway (clarity 1–2s, 4 hook
mistakes); Paddy Galloway packaging. Books: Contagious (Berger), Made to
Stick (Heath), The Long and the Short of It (Binet & Field), How Brands
Grow (Sharp — against narrow-targeting illusion in paid).

### Continuous-scene formats (stickman/animation, tested 2026-12-15)
A single unbroken animated scene has zero cuts by design — shot-length rows
are N/A, judge instead: visual-change interval median, longest static
stretch, first change, and camera move/angle events in the plan. Tested:
Film9 Boss 14s — 0 cuts, change median 0.5s, static max 1.25s, first
change 1.25s (late: hook reset missing, matches VVSA 64.5% with APV 125%:
loop strong, swipe-stop weak). Film10 33s — change median 0.625s, static
max 3.625s (one dead stretch to fix). Ads (direct): shot median
1.52s/1.97s, change median 0.875s, static max 1.13s/1.25s, spec 5/5.

## 5. Word power — قوة الكلام (v2, user order 2026-12-15 05:31)

User: "قوة الكلام وتأثيره على الجمهور… السكور يبقى دقيق وواقعي،
ماينفعش تقول فيرال 100% ومايفيرلش… حط كل المتغيرات اللي في الدنيا اللي
تخلي الفيديو يفيرل أو لأ، اللي يخلي الناس تحب تشوفه للآخر ويوتيوب
يدفعه." Words are now scored explicitly, not folded into "hook".

### Evidence for word power (labelled)
- **Emotion arousal (a, with caveat):** Berger & Milkman 2012 (JMR, ~7k
  NYT articles): awe/anger/anxiety shared more, sadness less; practical
  value and interest also positive. Caveat: the 2011 incidental-arousal
  experiment failed two larger 2024 replications — score the emotion the
  CONTENT evokes, never assume any excitement transfers.
- **Curiosity gap (a, right-size only):** Loewenstein 1994 information-gap;
  Kang et al. 2009 curiosity peaks at ~50% confidence (inverted-U);
  Upworthy 8,977 headline tests (Aubin Le Quéré & Matias 2025): too vague
  and too concrete both lose — the gap must be the right size, topic named,
  one wanted fact withheld, payoff delivered. Clickbait debt kills
  satisfaction (below).
- **Specificity/concreteness (a/b):** concrete numbers and named details
  process fluently and feel measured/trustworthy vs vague quantifiers;
  but words framing a number persuade too (MIT/AER "Numbers Tell, Words
  Sell") — pair the number with its human meaning, never inflate either.
- **Identity/self-recognition (a/b):** sharing signals who I am and helps a
  named person (STEPPS social currency + practical value); "ابعتها لأبوك
  اللي بيقول أنا تمام وهو ماسك ركبته" works because the recipient is
  recognisable in one clause.
- **Clarity/fluency (a/c):** proposition understood in ≤3s; Kallaway's 4
  hook deaths (delay, confusion, irrelevance, disinterest) are mostly
  word failures. Dialect spelling as spoken (arabic-ai-voice-pronunciation)
  is a clarity variable, not decoration.
- **Spoken rhythm/quotability (c):** short breaths 6–10 words, a line a
  viewer can repeat in comments («لسه فيّا حيل يا ولاد») = comment fuel
  and fingerprint in words.

### Word-power sub-rubric (15 pts, every line quoted as evidence)
| Sub-factor | Pts | 10/10 looks like | Kill signal |
|---|---|---|---|
| Hook sentence | 3 | Tension + stakes + foreshadow in one spoken line ≤3s | "في الفيديو ده هنتكلم عن…" delay |
| Specificity | 2.5 | Named person/place/number/price, concrete image | "حاجة هتغير حياتك" vague |
| Emotion (content-evoked) | 2.5 | Awe/pride/anger-at-problem/relief arc, not flat sadness | Low-arousal pity with no turn |
| Curiosity, right-size | 2 | Topic clear, ONE wanted fact withheld, paid off | Vague tease or full spoiler |
| Identity | 2 | Viewer/recipient recognises self in one clause | "للجميع" nobody |
| Clarity/fluency | 1.5 | Dialect as spoken, zero jargon, ≤3s proposition | Formal MSA to village persona |
| Rhythm/quotability | 1.5 | Breath lines, one repeatable fingerprint line | Long written sentences read aloud |

## 6. Complete variable map — كل المتغيرات (audit before scoring)

Score only what the map lists; anything not listed is a missing-variable
bug to add here first. Mark each: controllable / influenceable / luck.

| Domain | Variables | Control |
|---|---|---|
| Words/copy | hook sentence, specificity, emotion, curiosity size, identity, clarity, rhythm, CTA wording, title words | controllable |
| Story/content | stakes, escalation But/Therefore, novelty of angle, payoff size & timing, honesty of promise, series potential | controllable |
| Persona/audience | persona fit, generation/dialect, pain intensity, market size of niche, wrong-viewer early exit | controllable |
| Packaging | Frame 0 readability, title promise, thumbnail/cover, first caption line | controllable |
| Production | measured pacing, state-change interval, audio quality/voice emotion, caption safe zones/typography, product fidelity | controllable |
| Platform signals (predicted) | VVSA proxy, APV/retention shape, satisfaction (valued watch time, surveys — YouTube official), likes/reach, sends/reach (Meta official), saves, comment quality (named-recipient, debate, repeat-line), subs/follows per 1k | influenceable |
| Engagement quality | share to named person > generic share; save for utility; comment contest with two camps; reply engine by creator in first hours | influenceable |
| Distribution/context | seed audience match, upload time vs persona, trend/sound relevance, competition that day, channel history/niche consistency, reused-content risk, paid seed budget & targeting (ads) | influenceable/luck |
| Luck/residual | which seed viewers, competing viral that hour, algorithm wave variance (Salganik) | luck — this is why probability is a range with a 35% cap |

YouTube push logic (official): Shorts ranked by chose-to-view vs swipe,
then avg view duration / % viewed, then likes + post-watch surveys;
satisfaction/valued watch time over raw watch time. People loving it to
the end = retention shape + payoff honesty + satisfaction; YouTube pushing
= those signals relative to similar videos for similar viewers. No weight
is published — anyone quoting exact weights is inventing.

### Revised rubric v2 (100, supersedes §2 weights)
Hook visual/VVSA proxy 15 · **Word power 15** · Retention design 12 ·
Persona fit 12 · Share/save/comment quality 12 · Satisfaction & payoff
honesty 8 · Novelty/fingerprint 8 · Packaging 8 · Measured pacing &
production 5 · Distribution/context 5. Verdicts unchanged (≥75 publish,
60–74 fix one, <60 reject, no paid spend <75). Distribution/context can
never rescue a <60 content score — context multiplies, it does not create.

### Calibration honesty v2
- Never 100%, never a point estimate: range + base rate + definition.
- Wider range when: new niche/persona, no channel history, paid seed
  untested, trend-dependent. Narrower only with own logged outcomes.
- Validate: log prediction BEFORE publish; at 48h/14d record VVSA, APV,
  sends/1k, saves/1k, comment quality, subs/1k, outcome vs range; Brier
  score after 30–50; if ranges miss systematically, widen — do not
  quietly move thresholds.
- Missing-variable audit each month: compare top/bottom decile outcomes,
  name any variable that separated them but is not in §6, add it with
  evidence label, re-score last 10 videos to check it would have helped.

### Rescore 2026-12-15 under v2 (explains change vs v1)
- **Mepatendo 80 → 78:** word power strong (identity line + contest +
  quotable fingerprint ≈13/15) but first-half emotion is low-arousal
  sadness until the turn, and distribution/context (cold page, no seed
  audience yet) now counted honestly at 2/5. Still ≥75 publish/test.
- **Mepapple 79 → 77:** identity/specificity strong (130ج, formula),
  curiosity right-size; deduction: symptom list risks medical-claim
  reading (satisfaction/honesty watch), context 2/5. Still ≥75.
- **Boss vs Leader 67 → 63:** identity contrast strong in title/visual,
  but word power thin (no quotable line, no named-recipient share line),
  comment quality un-designed; matches real data (VVSA 64.5%, APV 125%):
  loop/satisfaction fine, swipe-stop + share weak. Fix one variable:
  Frame-0 state change ≤1s + repeatable line.
Probability ranges unchanged in kind: ads 5–15% viral (cold distribution),
Boss already published — outcome inside its honest band, not a failure of
the gate. A gate that sometimes says 63 and the video stalls is WORKING;
a gate that says 100% is marketing.

## 7. Emotion system — نظام المشاعر (v2.1, user order 2026-12-15 05:31)

User: all variables, not just words — colors, contrast, lighting, speech
style, emotions in the video are very important; dedicated emotion system:
color–emotion matching + voice emotion changing with the emotion arc.

### Evidence (labelled, honest effect sizes)
- **Color–emotion (a, association not magic):** systematic review of 132
  studies 1895–2022 (Jonauskaite & Mohr, Psychonomic Bulletin & Review):
  light = positive, dark = negative; red = high-arousal power (love AND
  anger); yellow/orange = positive high arousal; blue/green/white =
  positive low arousal (calm/trust); grey = negative low arousal; black =
  negative high arousal. Saturation ↑ arousal/power, desaturation ↓.
  Caveat: mostly association studies, many-to-many, culture moderates —
  color supports the beat, it never carries it alone. Small-to-medium
  effects; anyone promising "red = +40% sales" is folklore (d).
- **Voice prosody (a):** high arousal = higher pitch mean/variability,
  intensity, speech rate, vocal effort; valence is harder (joy and fear
  both raise pitch) — direction comes from words+face+music together.
  Older listeners weight pitch differently (Frontiers 2016) — relevant
  for Haj Mahmoud persona: clear intensity/rate changes beat subtle pitch.
- **Contrast/lighting (a/c):** hook contrast ≥7:1 for Frame-0 readability
  is an accessibility/legibility floor; lighting temperature/brightness
  shift is the visual emotion arc (dim/desaturated pain → bright/warm
  payoff) — measurable in mean luma/saturation per beat, not vibes.
- **Speech style (c, persona-bound):** dialect, formality, sentence
  length, direct address («ابعتها لأبوك») — scored under word power +
  persona, and its delivery under voice emotion here. Links:
  emotional-voice-storytelling (voice-direction sheet),
  arabic-ai-voice-pronunciation (spoken spelling), visual-neuroscience-
  framing (60/30/10, safe zones).

### Emotion arc sheet (mandatory per video, per beat)
For every beat (2–5s): target emotion · valence (−5..+5) · arousal
(0..10) · color palette/light (hue family, saturation, luma direction) ·
voice direction (pitch/rate/intensity/pause vs baseline) · face/body ·
music (tempo/mode/instrument entry-exit) · caption emphasis.
Arc law: start in recognisable pain/tension, ONE clear turn, end higher
valence than start (relief/pride/awe) unless declared tragedy/comedy
lever; arousal peaks at hook, turn, and payoff — flat arousal = flat
retention. Emotion must CHANGE at the turn in at least 3 channels
(color/light, voice, music, face) within ±0.5s of each other.

### Color–emotion matching table (starting point, culture-check)
| Beat emotion | Color/light | Voice | Music |
|---|---|---|---|
| Pain, stuck, shame | desaturated, dim, grey/blue-grey, low contrast on subject | slow, low intensity, longer pauses | sparse single instrument, minor, low |
| Anger at problem/injustice | red accent (10% rule), hard contrast | faster, louder, clipped | percussive entry |
| Curiosity/tension | dark bg + one saturated accent | whisper→rise, pause before reveal | held note, silence gap |
| Hope/turn | saturation/luma rising, warm light enters | rate/intensity rising, smile audible | instrument added, tempo up |
| Pride/awe/payoff | bright warm, orange/gold accent, full saturation | full voice, quotable line slow-clear | resolve major, fingerprint sting |
| Calm trust (pharmacy/doctor) | blue/green/white, soft even light | steady, warm, unhurried | soft bed under dialogue |
Brand/product color is the 10% accent that survives every beat
(fingerprint), emotion colors move around it — never recolor the product.

### Measurable emotion-alignment score (12 pts in rubric v2.1)
Per beat, 0–2 each channel aligned with target emotion: color/light,
voice prosody, face/body, music, words/caption, arc position (change at
turn). Beat score /12 → video score = mean weighted by beat duration,
hook+turn+payoff beats ×1.5. Measure from render: mean luma/saturation
per beat (ffmpeg signalstats), voice pitch/rate/intensity per line
(relative to speaker baseline, never pitch-shifted fake voices), music
entry/exit times; face/words judged with frame+line evidence.
Misalignment examples that lose points: sad words + cheerful music;
payoff line in flat voice; bright saturated pain beat; red everywhere
(no accent hierarchy); emotion change in picture but voice unchanged.
Threshold: emotion score <6/12 = fix before publish even if total ≥75;
<4/12 = reject (audience feels the lie before they name it).

### Rubric v2.1 weights (supersede v2, total 100)
Hook visual/VVSA 15 · Word power 12 · **Emotion alignment 12** ·
Retention design 10 · Persona fit 10 · Share/save/comment quality 12 ·
Satisfaction/payoff honesty 8 · Novelty/fingerprint 6 · Packaging 7 ·
Measured pacing/production 4 · Distribution/context 4.

### Rescore under v2.1
- **Mepatendo 78 → 76:** arc designed strong (dim stairs → warm market,
  cane-tap fingerprint, pride line) but rendered Flow voice emotion is
  unverified per line and first-half sadness is low-arousal long; emotion
  ≈8/12 planned, pending listen-check of final render. Still ≥75.
- **Mepapple 77 → 75:** red-apple accent + pale→bright arc strong;
  deduction: symptom-list beat emotion flat/clinical, voice turn must be
  verified. Borderline publish — fix-one-variable candidate: voice lift
  at «طاقتي رجعت لعيالي».
- **Boss vs Leader 63 → 64:** visual emotion (red aura anger vs calm
  discipline) is its strongest channel; no voice/words channel to align,
  so ceiling is structural. Fix remains Frame-0 change + quotable line.

## 8. Arabic speech correctness — HARD GATE (user order 2026-12-15 05:32)

User: tashkeel/voice Arabic must be exact; distorted letters or broken
Arabic close the viewer. This is not points — it is a veto, linked to
arabic-ai-voice-pronunciation + arabic-video-typography.

- **Zero meaning-changing errors** in spoken Arabic: wrong tashkeel that
  changes word/meaning, distorted/missing letters, wrong dialect word,
  garbled brand/person name (ميباتندو/ميبابل/الحاج محمود), numbers/prices
  misread — any one = **REJECT regardless of total score**, fix and
  re-listen before publish or spend. A 90-point video with one broken
  sentence is a rejected video; the viewer hears the error, not the score.
- Method (from arabic-ai-voice-pronunciation): selective tashkeel on
  ambiguous words/names/shadda only (full tashkeel robotises and forces
  MSA); voice.txt spoken spelling separate from captions.srt correct
  spelling; repair ladder per wrong word; pronunciation lexicon for
  brands/names; verification = transcribe generated audio back and diff
  against intended text + human listen to first 3s, hook line, payoff
  line, brand/price line, last line.
- On-screen Arabic same veto: broken ligatures, □ glyph boxes, reversed
  or letter-spaced Arabic, unreadable disclaimer = reject
  (arabic-video-typography + platform-text-safe-zones).
- Non-Arabic videos: equivalent veto = mispronounced names/claims in the
  target language.
- Rescore note: Mepatendo 76 / Mepapple 75 stand ONLY if final render
  passes this listen gate; Flow-generated dialogue not yet
  transcription-verified = verdict "publish pending Arabic gate", never
  unconditional publish. Boss (no Arabic speech) unaffected.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **viral-probability-gate** — Pre-publish viral probability gate with precise timing/camera/edit measurement. Scores every Short/ad BEFORE upload hook, VVSA proxy, retention design, share trigger, fingerprint, persona fit, packaging, measured pacing,
- **Candidates:** generate diverse production/QC candidates differing by workflow, check order, evidence capture, threshold, and repair lever; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** defect detection 35, false-alarm control 20, speed/cost 15, evidence quality 15, learning value 15.
- **Hard gates:** hard gates cannot be averaged away; no fake scores; calibrated probability only; final artifact verified in real environment.
- **Evidence:** frame/evidence strip, gate ledger, before/after metrics, calibration log; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify the shipped/published whole and feed measured outcomes into the next climb; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
