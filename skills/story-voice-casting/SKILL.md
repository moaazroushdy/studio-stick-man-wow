---
name: story-voice-casting
description: "اختيار الصوت المناسب للقصة ولكل شخصية (owner order 2026-12-21: «ازاى تختار الصوت المناسب للقصة اللى يعجب» + هل نقدر نحدد الصوت الصح لكل شخصية؟) — dialogue-driven casting (NO narrator by default — owner rejected narrator voice 2026-12-21; characters speak with own distinct voices), narrator casting only as declared owner-ordered exception, per-character voice profiles (pitch_st/rate_wpm/timbre/accent/age-gender/personality mapping), special treatments (thought/inner, phone, crowd chorus, signage/robot), numeric separation gates + F0 measurement, hardest-line audition tournament (bounded hill-climbing micro), emotion/energy per line + voice-direction sheet, step-by-step decision procedure for a new story, and a worked dialogue-driven casting table for thoughts-city (hero spoken + inner voice, no narrator). Builds on voice-casting-and-narration + emotional-voice-storytelling + notanextra-whatif-story-engine; lowers no rule. Specs+protocol deliverable — NO voice has been generated or auditioned yet (untested)."
---

# Story Voice Casting — إزاي تختار الصوت المناسب للقصة ولكل شخصية

Owner order 2026-12-21: «ازاى تختار الصوت المناسب للقصة اللى يعجب» —
and: can we determine the right voice for each character?

**Answer: yes — but "determine" means a spec + a tournament + a
measurement, never a guess at a TTS voice name.** The right voice is
determined in three moves: (1) write the character's voice profile
from who they are (this skill §3), (2) audition 3 candidates on the
character's hardest line and pick blind (§6), (3) measure the winner
against the separation gates (§5). A voice chosen by name/description
alone, unheard, is a hypothesis. A voice that passed the hardest-line
audition + F0 separation + transcribe-back is determined.

**Honest status [untested]:** no voice was generated for this skill —
no local TTS route was verified for multi-character casting in this
session. This is a specs + protocol deliverable. Every number below is
labelled **[measured]** (from the reference teardown / script),
**[rule]** (existing repo law, inherited unlowered), or
**[hypothesis]** (starting point to prove at audition / on publish
metrics). The existing `build/voice.py` (edge-tts route) is a
*candidate* audition route to verify when voices are actually cast —
not a verified casting route yet.

**PRODUCTION LAW (owner verdict 2026-12-21, after the 48s sample):
NO narrator by default.** The owner rejected the sample's narrator
voice and ordered a **dialogue-driven cartoon film: characters speak
with their own distinct voices**. This overrides the reference's
narration grammar as a *delivery* choice (the reference pacing/gag
grammar in §2.1 still informs scene rhythm). A narrator exists only
as a declared exception when the owner explicitly orders one for a
specific film — §2.2 keeps that casting spec ready, §2.3 is the
decision rule, and §2.4 is how narration lines convert to dialogue.
Every default below (grid anchor, cast order, worked table) assumes
dialogue-driven full cast.

Companions, loaded together, none replaced:
- `skills/voice-casting-and-narration/SKILL.md` — base casting law
  (≥2 voices, separation, per-line emotion/energy, F0 check). This
  skill specialises it for story/what-if casts.
- `skills/emotional-voice-storytelling/SKILL.md` — emotion arc,
  character-emotion-while-speaking, voice-direction sheet, 7/7 QC,
  Egyptian-only dialect veto. This skill adds *who* speaks; that one
  owns *what the voice feels* beat by beat.
- `skills/notanextra-whatif-story-engine/SKILL.md` — the what-if lane
  grammar this casting serves (reference XsGxLAZHxaU).
- `skills/egyptian-golden-announcer-voice/` +
  `skills/arabic-ai-voice-pronunciation/` — Arabic/Egyptian delivery
  law when the story is voiced in Arabic (§3.4, §6 dialect veto).

References in this folder:
- `references/casting-profiles.md` — profile schema, personality→voice
  mapping table (full), age/gender/accent rules, reserve profiles.
- `references/audition-and-measurement.md` — audition protocol detail,
  F0 measurement method, scoring sheet, loudness/peak checks.
- `references/thoughts-city-casting.md` — worked casting table for
  "What If Everyone Could Hear Your Thoughts?" + direction-sheet rows.

---

## 1. The failure this prevents — الفشل اللي بنمنعه

1. **One flat narrator for everything** [rule — the rejected failure in
   voice-casting-and-narration §1]: the listener cannot tell who is
   speaking, the joke lands flat, the emotion never arrives.
2. **Narrator by default** [owner verdict 2026-12-21]: the sample
   narrator voice was rejected; dialogue-driven characters speaking
   in distinct voices is the production law (§2.0). Reaching for a
   narrator to carry exposition is this failure returning.
3. **Cast by voice-name shopping**: picking "a warm male voice" from a
   TTS catalogue with no profile, no hardest line, no separation
   check — then discovering at mix time that the officer and the
   interviewer are the same woman.
4. **Characters who sound like their description, not their trait**:
   a "calm authority" cast fast and high; a "loud inner voice" cast at
   narrator pitch. Personality must map to pitch/pace/timbre/energy
   *before* any candidate is heard (§3.3).
5. **Treatment as decoration**: thought/phone/robot processing added
   at mix time to rescue two voices that were never separated. 
   Treatment is a declared profile field, and it never substitutes
   for the numeric separation gate (§4, §5).

## 2. Dialogue-driven default + narrator as declared exception

### 2.0 The default: characters speak [owner law 2026-12-21]
Every named character speaks their own lines in their own distinct
voice (§3 profiles, §5 separation). Exposition the reference gave a
narrator is carried by dialogue, thought bubbles/inner voice,
signage placards, and action (§2.4 conversion). The hero therefore
has TWO registers where the story needs them: spoken voice (to the
world, edited, polite) and inner/thought voice (loud, unedited) —
separated by §5 like any two characters, same voice family.
Second-person "You…" narration becomes first-person hero dialogue +
other characters addressing him; the viewer identification the
reference got from "You" is rebuilt with direct-to-camera hero lines
and reaction beats [hypothesis — measure stayed/APV vs narration
sample].

### 2.1 The reference grammar (pacing law; delivery converted) [measured]

Reference XsGxLAZHxaU (teardown in notanextra-whatif-story-engine):
**159.6 wpm** narration, mean sentence **6.63 words** (57.3% ≤6
words), second person **6.0/100 words** ("You wake up… You sit up…"),
near-gapless (mean gap 0.07s), one gag every ~8–10s, setup line →
1–4 word verdict line, −14.10 LUFS integrated / −1.31 dBTP, zero
silences ≥0.5s. One shot ≈ one short sentence (~7.8 words, mean shot
2.94s). In the reference the narrator is the engine; in our lane the
same numbers become the *dialogue* rhythm: short spoken sentences,
one gag beat every 8–10s, setup line → verdict line spoken by a
character or shown on signage, near-gapless exchanges. Picture stays
locked-camera flat stage, emotion = eye-shape swap + voice.

### 2.2 Narrator profile spec — ONLY if owner orders a narrator [rule + hypothesis]

Kept ready for the declared-exception lane; never the default. If a
narrator is ordered, the whole grid re-runs pairwise with the
narrator included (§5) — a narrator is never simply added on top of
a dialogue cast.

| Field | Spec | Label |
|---|---|---|
| Role | The viewer's inner tour guide: tells *you* what *you* do; never a newsreader, never a lecturer | [rule: warm, not announcer — voice-casting §3.4] |
| Warmth | Smile-in-voice, chest resonance, conversational volume; amusement audible on verdict lines, never laughing at the joke | [hypothesis — prove at audition] |
| Pace | **150–165 wpm** sustained (target ~158–160), verdict lines may drop to ~130 wpm for weight, gag setups may push 170 | [measured 159.6; band = hypothesis] |
| Sentence shape | Short sentences as written (mean ≤7 words); narrator must not glue sentences into paragraphs — each sentence is one breath unit / one shot | [measured] |
| Pitch | Mid register, room above for panic and below for verdicts; pitch *moves* within the line (setup rises, verdict falls) | [rule: pitch drift <1.5 st = flat = reject] |
| Emotion arc | Carries the film's arc (emotional-voice-storytelling §4): curiosity → amusement → embarrassment → dread → warmth; one peak, afterglow close; intensity contrast between adjacent beats | [rule] |
| Gag timing | Deadpan setup, tiny beat (0.2–0.4s [hypothesis]) before the verdict word; never rush the punchline word, never milk it | [hypothesis] |
| Second person | "You…" lines delivered *to* the viewer (direct address, slight lean-in), not reported about a third person | [measured grammar] |

### 2.3 Lane decision — dialogue-driven is the default [owner law]

**Default: dialogue-driven full cast.** Characters speak with own
distinct voices; no narrator. This is the owner's 2026-12-21 verdict
after rejecting the sample narrator voice — it is not re-litigated
per film.

**Narrator lane (exception):** only on explicit owner order for that
film, declared in the plan with the reason. Then §2.2 spec applies
and the grid re-runs pairwise including the narrator.

**Narrator-only** (one voice quoting everyone): not a lane in this
studio anymore. Even a 35–60s Shorts cutdown is dialogue-driven:
hero spoken + inner voice already gives ≥2 registers [rule], plus
one payoff character voice where the gag needs it.

**One-line minors** in dialogue lane: reserve profile or promoted
profile (SKILL §3.5) — there is no narrator to quote them, so a
minor who speaks gets a voice or the line is cut/shown on signage.

### 2.4 Converting narration lines to dialogue

When adapting a narration-shaped script (incl. thoughts-city):
1. **Hero action lines** ("You wake up at seven") → hero spoken
   self-talk, alarm/signage insert, or another character's line.
2. **Rule/exposition lines** ("Rule one. Every thought appears…") →
   signage placard + a character reading/reacting, officer/boss
   explaining in character, or hero discovering it aloud.
3. **Verdict lines** ("That stamp decides your whole life") → the
   character who owns the moment speaks it (interviewer, officer)
   or it lands as signage + reaction beat + silence.
4. **Thought-bubble lines** stay inner voice (§4.1) — they were
   always the hero's own voice.
5. **Emotion narration** ("It is the quietest you have ever been")
   → hero spoken line, breath, held frame; never a narrator rescue.
Conversion is a script decision (story engine owns words); casting
supplies the voices and flags lines no character can believably say.

## 3. Per-character voice profile system

### 3.1 The profile — every character, before any audition

One profile per character in the film spec/plan. No profile = not
cast = the line is cut, shown on signage, or reassigned by script decision — there is no narrator to absorb it.

```yaml
character: thought-police officer
role_in_story: calm authority; the city's edited voice made flesh
age_band: 30-40        # child / teen / young-adult / adult / older
gender_presentation: female   # must match the drawn character [rule: gender/character match]
pitch_st: +9           # semitones re 100 Hz; median F0 target
rate_wpm: 130          # sustained dialogue pace target
timbre: low-female, dry, clipped consonants, zero breathiness
accent_dialect: neutral EN (or Egyptian Cairo if AR lane — §3.4)
energy_range: [1, 3]   # 1-5 per-line energy this character may use
emotion_range: [calm, dry-amusement, quiet-warning]
treatment: none        # none | thought | phone | chorus | signage-robot (§4)
hardest_line: "We think in music. Or we count. Counting is quiet."
separation_vs: [interviewer +3st, hero-spoken +6st]  # checked pairwise, §5
```

Field rules:
- `pitch_st` = 12·log2(F0/100 Hz) [rule — voice-casting §3.3].
  Anchors: 100 Hz = 0 st, 119 Hz ≈ +3, 141 Hz ≈ +6, 168 Hz ≈ +9,
  200 Hz = +12, 238 Hz ≈ +15, 300 Hz ≈ +19. Typical adult male
  100–140 Hz (0 to +6 st), adult female 165–255 Hz (+9 to +16 st),
  child 250–400 Hz (+16 to +24 st) [hypothesis ranges — audition
  proves the individual voice].
- `rate_wpm` is the character's *sustained* pace; per-line pace moves
  ±15% around it for emotion [hypothesis], never so far that two
  characters' pace bands merge (§5).
- `timbre` is a *casting instruction*, not poetry: 3–5 audible
  properties (resonance chest/head/nasal, breathiness, consonant
  hardness, smile, gravel, brightness) a judge can score blind.
- `energy_range` / `emotion_range` bound the direction sheet (§7):
  a calm officer never gets energy 5; if the script needs it, the
  script or the profile changes — declared, not improvised at synth.

### 3.2 Age / gender match [rule]

Voice age band and gender presentation must match the drawn
character (hill-climb hard gate in voice-casting-and-narration:
"gender/character match"). A child character is never an adult
pitch-shifted up as final art [hypothesis — chipmunk artefacts fail
transcribe-back and believability]; cast a child-like voice or
give the line to signage/another character by script decision. Older characters: slower rate and thinner/
drier timbre before lower pitch — age reads in pace and texture more
than in F0 [hypothesis].

### 3.3 Personality → voice mapping (summary; full table in references)

Trait is cast first, voice second. Starting offsets are relative to
the lead (hero spoken) unless stated [all hypothesis — audition adjusts ±]:

| Trait | Pitch | Pace | Timbre | Energy |
|---|---|---|---|---|
| Lead hero, spoken (grid anchor) | mid (base) | 150–165 wpm | chest, smile | 2–4 |
| Loud inner voice / panic | +3 st vs hero spoken | +20 wpm vs hero spoken | bright, nasal edge, breath audible | 4–5 |
| Calm authority | low for gender band | −20–30 wpm vs lead | dry, clipped, no breathiness | 1–3 |
| Dry professional (interviewer/boss) | mid-high for band | −10 wpm vs lead | flat affect, precise consonants | 1–2 |
| Gruff older man | −3 st vs lead | −30 wpm vs lead | gravel, chest | 2–3 |
| Warm mother (phone) | high-mid female band | −20 wpm vs lead | soft, smile, slight thinness of age | 2–4 |
| Innocent child | +16–20 st abs. | lead pace ±10 | clear, unforced, no baby-talk | 2–4 |
| Comic neighbour / heckler | +3–6 st vs lead | fast bursts | nasal, forward | 4–5 |
| Wise old man | −2–4 st vs lead | −40 wpm vs lead | thin, dry, long pauses | 1–2 |
| Robot / signage | fixed, monotone declared | even, metronomic | formant-shifted, band-limited | 2 flat |

Full table (14 traits incl. villain-charming, shy, braggart,
bureaucrat, best-friend, villain-cold) in
`references/casting-profiles.md`.

### 3.4 Accent / dialect

- **English lane** (what-if default): one consistent accent family
  per film [hypothesis]; characters differ by pitch/pace/timbre, not
  by random accents — accent-as-costume reads as mockery and breaks
  the flat-stage world. One deliberate accent contrast maximum, and
  only if the story is *about* an outsider (declared in profile).
- **Arabic lane**: Egyptian Cairo as spoken, full stop
  [rule — emotional-voice-storytelling EGYPTIAN-ONLY GATE]. Gulf/
  fusha/pan-Arab neutral = veto, for every character, not only the
  narrator. Character contrast inside Egyptian: age, pace, register
  (street vs official-Egyptian), never dialect-switching to Gulf for
  "authority". Phonetic spelling two-column rule (display | TTS
  phonetic) applies to every character's lines.
- Mixed-language films declare per character which language they
  speak and why; code-switching is auditioned on the hardest line.

### 3.5 Reserve profiles for one-line minors

Minor one-liners (neighbour, trainer, cashier…) get one of three
declared routes: (a) cut/signage, (b) a reserve profile from
`references/casting-profiles.md` (4 reserves: adult-M, adult-F,
older-M, older-F — each pre-separated from the main cast grid), or
(c) promoted to full profile if the line is a payoff. Never reuse a
named character's voice for a different person in the same film
[rule by extension of separation: same voice = same person to the
ear], and never two minors with confusable profiles in one scene.

## 4. Special treatments — معالجات خاصة

Treatment is declared in the profile, applied identically every time
the character speaks, and **never counts toward the §5 separation
gate** (two voices separated only by EQ are one voice). All numeric
settings are [hypothesis] starting points for the mix, to be proven
by ear + transcribe-back.

### 4.1 Thought / inner voice — صوت الفكرة الداخلي
The hero's thoughts (thought bubbles) are the same person as the
hero, heard from inside:
- **Casting**: same voice family as the hero's spoken voice if he has
  one; vs the hero's spoken voice it must still pass §5 (thoughts-city: +3 st
  and +25 wpm vs hero spoken — louder, faster, higher = a brain with a
  broken volume knob).
- **Close-mic intimacy**: dry, present, breath and mouth detail
  audible; presence lift ~+3 dB at 3–5 kHz [hypothesis]; high-pass
  ~80 Hz.
- **Space**: short plate/room reverb, wet ~12–18%, decay ~0.5–0.8s
  [hypothesis] — inside-the-head, not cathedral. Slight stereo
  widening allowed; mono fold-down must stay intelligible.
- **Level**: thoughts sit ~+1–2 LU above dialogue at their loudest
  (they are *loud* thoughts — the tax joke depends on it), ducking
  the dialogue bed, never clipping the −1.5 dBTP ceiling [rule].
- **Performance**: caps-lock lines are *thought at full volume*, not
  shouted — energy 4–5 with clipped, urgent delivery; the comedy is
  that he cannot turn it down.

### 4.2 Phone / filtered — صوت التليفون
- Band-pass ~300–3400 Hz [hypothesis, classic telephony band],
  gentle compression, slight saturation; keep consonants — 
  transcribe-back must still pass word-exact.
- The *person* is cast first (mom = warm older female profile);
  filter is the last 10%, never the characterisation.
- Far-away warmth trick: smile and pace carry the emotion the
  band-pass strips out; audition the hardest line *through* the
  filter, not clean.

### 4.3 Crowd / bubble chorus — كورس الفقاعات
For ten-thousand-thoughts storms, street humming, GOODNIGHT answers:
- Layer 5–9 voices [hypothesis] from reserve profiles + cast,
  pitch spread across the grid, timing offsets 30–120 ms, no two
  layers identical.
- **One anchor voice** stays clear and centred (the hero's calm
  sentence, the little girl repeating it); chorus supports, never
  buries the anchor line.
- Chorus intelligibility target: the *words* of the anchor line
  transcribe-back clean; chorus words may blur into texture after
  their first clear statement [hypothesis].
- Build chorus from separately cast lines, never one voice
  copy-pasted with detune only — the ear hears the clone.

### 4.4 Signage / robot — صوت اللافتات والروبوت
Signage jokes (THINK QUIETLY. CITY ORDINANCE TWELVE.) are
**placard + character reaction** in dialogue lane: a character reads
it aloud in character, or it lands silent with a reaction beat
[measured grammar converted per §2.4]. A literal signage/robot voice is used only when the
machine is a character (ticket printer, alarm, translator pill):
- Monotone by design: pitch drift intentionally <1.5 st — this is a
  **declared exception** to the flat-voice rejection, written in the
  profile (`treatment: signage-robot, flat: declared`), never a
  silent pass for a human character [rule + declared exception].
- Formant shift / light ring modulation / band-limit [hypothesis
  settings in references]; metronomic pace; numbers spoken digit-
  clear (ordinance numbers, fines: "80… then 160" must transcribe
  exact).
- Robot lines stay short; a robot narrating paragraphs is a
  retention leak [hypothesis].

## 5. Separation gates — numeric, pairwise, measured

Inherited law, unlowered [rule — voice-casting-and-narration §3, §5]:

1. **≥2 voices/registers** per film. Fewer = refusal.
2. **Pairwise separation**: every pair of speaking characters (and
   hero spoken vs hero inner, each character vs each) differs by **≥3 semitones median F0
   OR ≥20 wpm sustained rate** — in profile targets *and* in the
   measured audition/final audio. Design to pass on pitch where
   possible; rate-only separation is fragile under emotion (a calm
   character speeds up when angry and merges) [hypothesis].
3. **Flat check**: any human voice with pitch drift (IQR of F0 over
   voiced frames) **<1.5 st = flat = reject**. Signage/robot exempt
   only as declared in §4.4.
4. **Median-difference check**: with per-line speaker labels, median
   F0 difference between any two speakers **<2 st AND rate difference
   <20 wpm = "sounds like one voice" = reject** (the measured-audio
   form of gate 2; profile targets use the stricter 3 st so
   performance wobble still passes).
5. **Emotion/energy spread** [rule]: script declares ≥3 different
   emotions and energy range ≥2 across the film; no more than 2
   consecutive lines with same speaker+emotion+energy.
6. **Loudness/peak** [rule]: final mix −14 LUFS integrated
   (acceptance band −16…−12), true peak ≤−1.5 dBTP. Audition files
   normalised to the same loudness before judging — louder ≠ better.
7. **Dialect veto** [rule, Arabic lane]: Gulf/fusha = reject at any
   score, every character. Owner ear is final judge; ASR cannot
   pass dialect identity.

**F0 measurement method** (full protocol in
`references/audition-and-measurement.md`): per speaker, take ≥3
lines (or the hardest line + 2 more), voiced frames only (energy +
periodicity gate), autocorrelation/YIN F0 per 25 ms frame, median +
IQR in semitones re 100 Hz; rate = words / voiced-line duration
including intra-line pauses, median across lines. The old skill
names `tools/voice_check.py`; that file was **not found in this repo**
at writing time — until it exists here, measure with any
autocorrelation F0 tool and record tool + settings in the casting
ledger. A check that cannot run is not a pass [repo law].

## 6. Audition protocol — بروتوكول الأوديشن

Bounded hill-climbing **micro** per character [rule — bounded-
hill-climbing contract]: 3 candidates, beam 2, 1 refinement round +
1 final round. Full scoring sheet in references.

1. **Hardest line first.** Each character auditions on their hardest
   line — the line with the most traps: emotion peak, dialect traps,
   numbers, names, the payoff word. Never audition on "hello".
   (Thoughts-city hardest lines: §8 table.)
2. **3 diverse candidates** per character, differing by a real lever
   (different voice/performer, or pitch/pace direction ±), all
   reading the *same* hardest line + one contrast line (opposite
   emotion in their range). Same text, same loudness (−14 LUFS),
   same treatment chain.
3. **Blind pairwise**: candidates labelled A/B/C, order randomised,
   proposer ≠ judge where feasible. Judge scores the frozen
   objective: intelligibility 30, emotion/trait fit 25,
   dialect/pronunciation 20, rhythm/pace-fit 15, timbre-vs-profile
   10 [rule — voice-casting hill-climb objective, timbre swapped in
   for mix at casting stage; hypothesis weights].
4. **Hard gates before scores**: dialect veto, gender/age match,
   meaning-changing pronunciation error, separation vs already-cast
   voices (§5 measured on the audition files). A candidate failing a
   hard gate is out however charming.
5. **Transcribe-back**: ASR (or a listener who has not seen the
   script) transcribes the hardest line; word-exact on names,
   numbers, payoff words. Failure = candidate out or line rewritten
   phonetically and re-auditioned (Arabic two-column rule).
6. **Refine one lever**: beam 2 → adjust ONE lever (pace ±10%,
   pitch direction, energy, treatment wetness) → re-audition hardest
   line → keep only improvement above judge noise. Max 1 refinement
   + 1 final round (micro budget); stop on 2 no-keep rounds.
7. **Cast in order**: hero spoken first (the grid's anchor), then
   hero inner voice, then payoff-line characters, then minors — each new
   voice checked pairwise against everyone already cast. If a winner
   collides with an earlier cast, the *later* character moves
   (profile offset ±3 st / ±20 wpm) or the runner-up is cast;
   the hero anchor never moves to accommodate a minor.
8. **Ledger**: candidate, lever, scores, gates, F0/rate measured,
   keep/revert, cost — in the film's casting file beside the plan.
   Owner ear breaks ties and owns the dialect verdict.

## 7. Emotion/energy per line + voice-direction sheet

Per emotional-voice-storytelling §5–§6 [rule]: every spoken line
gets emotion (one primary), intensity (arc 0–10 per beat), energy
(1–5 per line), inner state, body/breath, pace/pitch/volume
direction, pause, ONE emphasis word. Casting adds two columns:
`character (profile id)` and `treatment`. Verbatim template:

```
beat | t_s | character | line (display | spoken) | emotion int. | energy 1-5 |
inner state | body/breath | pace | pitch | volume | pause | emphasis | treatment | music/foley cue
```

Rules that bind casting to the sheet:
- A line's energy must sit inside the character's `energy_range`;
  outside = profile or script change, declared (§3.1).
- Adjacent beats differ in valence or arousal [rule]; two characters
  in one scene must not share emotion+energy+pace direction — if
  they do, the scene is one voice arguing with itself.
- Emotion→voice defaults from emotional-voice-storytelling §5
  (fear faster/higher, shame quieter/slower, controlled anger beats
  shouting…) apply *within* the character's profile band: the calm
  officer's anger is quieter and slower, never the hero's panic.
- TTS/human recording is per line/row, never one flat whole-script
  pass [rule]; each row is one synthesis unit with its direction.

Worked rows for thoughts-city: `references/thoughts-city-casting.md`.

## 8. Worked casting — thoughts-city (summary)

Full table + pairwise separation matrix + direction rows in
`references/thoughts-city-casting.md`. Script:
`~/workspace/your_files/stickman-wow-notanextra-style/SCRIPT.md`
("What If Everyone Could Hear Your Thoughts?"). All values are
**profile targets [hypothesis], untested** — no voice generated yet.

| Character | pitch_st | ≈F0 | rate_wpm | Timbre | Energy | Treatment |
|---|---|---|---|---|---|---|
| Hero, spoken (anchor) | +3 | 119 Hz | 155 | warm ordinary chest, polite-edited register | 2–3 | none |
| Hero thoughts / inner | +6 | 141 Hz | 180 | bright, nasal edge, urgent | 4–5 | thought |
| Interviewer (F) | +12 | 200 Hz | 148 | dry, precise, flat affect | 1–2 | none |
| Thought-police officer (F) | +9 | 168 Hz | 130 | low-female, clipped, calm | 1–3 | none |
| Bus cone-hat man (M) | 0 | 100 Hz | 126 | gravel, chest, older | 2–3 | none |
| Mom on phone (F) | +15 | 238 Hz | 136 | soft, smile, thin warmth | 2–4 | phone |
| Little girl | +19 | 300 Hz | 165 | clear, unforced, innocent | 2–4 | none |

No narrator [owner law 2026-12-21]: the hero speaks to the world in
his polite register and thinks in his loud one. Pairwise: every
pair ≥3 st apart (closest: hero-spoken↔hero-inner +3 st and
+25 wpm; hero-spoken↔cone-man +3 st; interviewer↔officer +3 st;
interviewer↔mom +3 st; mom↔girl +4 st) — §5 gate 2 passes on
profile targets for all 21 pairs. Hardest audition lines (verbatim
from script; cone-hat man has no spoken line in the current script —
his audition line is a labelled placeholder, cast-ready if a line is
added, otherwise he stays a silent reaction):

- Hero spoken: [proposed dialogue conversion, script decision]
  "Okay. Job interview. Brain — please behave." Traps: polite
  register that the inner voice then betrays.
- Hero inner: "SHE IS FORTY MINUTES LATE." / "I LIED ON MY RESUME."
- Interviewer: "Ten years. You are the first honest applicant in ten
  years."
- Officer: "We think in music. Or we count. Counting is quiet."
- Cone-hat man: [placeholder, not in script] "Nice hat. Thanks for
  noticing." — thought-bubble register.
- Mom: "There you are. Still my honest kid." (through phone filter)
- Little girl: "Why do you think so loud?"

## 9. Decision procedure for a new story — خطوة بخطوة

1. **Stage 0 first** [rule]: seed viewer, promise, packaging, hook —
   no casting before the story passes its front gate.
2. **Read the script for voices**: list every speaker incl. quoted
   minors, signage, machines, chorus moments. Count dialogue share.
3. **Lane = dialogue-driven full cast** (§2.3) [owner law]; narrator only on explicit owner order, declared.
   Declare it in the plan (`voice.lane` per emotional-voice-
   storytelling §9: vo | silent | mixed).
4. **Cast the lead (hero spoken) profile**: ordinary warm register,
   pace ~150–160 wpm dialogue rhythm [measured-anchored to reference
   159.6 wpm]. Hero spoken is the grid anchor: pitch_st and rate_wpm
   fixed first; hero inner placed opposite (+3 st / +20 wpm).
5. **Profile each character** (§3): trait → mapping table → pitch/
   pace/timbre/energy offsets → age/gender/accent → treatment →
   hardest line. Fill the whole grid on paper before hearing anyone.
6. **Pairwise paper check** (§5 gates 1–2, 5): every pair ≥3 st or
   ≥20 wpm on targets; emotion/energy spread across the script.
   Fix collisions on paper — cheapest round there is.
7. **Audition in cast order** (§6): hero spoken → hero inner → payoff
   characters → minors/reserves. 3 candidates, hardest line, blind
   pairwise, transcribe-back, dialect veto, F0/rate measured per
   candidate, ledger kept.
8. **Lock profiles** with measured winner values (median F0 st, rate)
   replacing targets; re-run pairwise check on measured numbers.
9. **Direction sheet** (§7) for every line; emotion arc declared
   (`voice.emotion_arc`, `voice.sheet`, `voice.peak` per emotional-
   voice-storytelling §9).
10. **Record/synthesise per row**, treatment chains per profile,
    chorus/phone/thought built as declared.
11. **Mix + measure**: −14 LUFS / ≤−1.5 dBTP [rule]; F0 flat check +
    median-separation check on the final labelled audio (§5 gates
    3–4); first-listen stranger test (retells feeling arc + who
    spoke, emotional-voice-storytelling §8.7).
12. **Publish-measure loop**: stayed/APV/completion vs comparable
    film; voice lever changed one at a time in the next film
    (hero pace/register gap, cast size, treatment wetness) — keep/kill by
    numbers, never by theory alone [owner law].

## 10. Gate checklist — قبل ما تقول خلصنا

- [ ] Dialogue-driven lane, NO narrator (or owner-ordered narrator declared with reason) + `voice.lane`
- [ ] Hero spoken profile (anchor) + hero inner separated ≥3 st / ≥20 wpm
- [ ] Every speaker has a profile (pitch_st/rate_wpm/timbre/accent/
      age/gender/energy+emotion range/treatment/hardest line)
- [ ] ≥2 registers; pairwise ≥3 st OR ≥20 wpm on targets AND measured
- [ ] No human voice flat (F0 drift ≥1.5 st); robot flat = declared
- [ ] ≥3 emotions, energy range ≥2, no 3-in-a-row same
      speaker+emotion+energy
- [ ] Auditions: 3 candidates/character, hardest line, blind
      pairwise, transcribe-back word-exact, dialect veto passed,
      loudness-matched (−14 LUFS) judging
- [ ] Treatments declared + auditioned through the chain (thought/
      phone/chorus/robot); treatment not counted as separation
- [ ] Direction sheet complete per line (template §7), one emphasis
      word per line, energy inside character range
- [ ] Final mix −14 LUFS / ≤−1.5 dBTP; F0 + separation re-measured
      on final audio; stranger first-listen test passed
- [ ] Casting ledger saved (candidates, levers, scores, measured
      F0/rate, keep/revert, cost); untested items labelled untested

## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md).
Apply them to **story-voice-casting** — choosing the right voice for
the story and for each character.
- **Candidates:** per character, 3 diverse voice candidates (voice/
  performer, pitch/pace direction, energy) on the same hardest line;
  hero spoken cast first as grid anchor; no narrator by default [owner law].
- **Objective (frozen before scoring):** intelligibility 30,
  emotion/trait fit 25, dialect/pronunciation 20, rhythm/pace-fit 15,
  timbre-vs-profile 10.
- **Hard gates:** pairwise separation ≥3 st or ≥20 wpm (measured);
  no flat human voice (drift <1.5 st); gender/age match; Egyptian
  dialect where Arabic (Gulf/fusha veto); transcribe-back word-exact
  on names/numbers/payoff; final −14 LUFS / ≤−1.5 dBTP.
- **Evidence:** hardest-line audition files loudness-matched, blind
  randomised pairwise scores, F0 median/IQR + rate per candidate,
  transcribe-back result, casting ledger.
- **Budget:** micro per character = 3 candidates, beam 2, 1 refinement
  + 1 final round; standard for hero spoken/inner pair = 5–8 screened to beam 3,
  max 2 refinement rounds + max 3 final-whole rounds; deep only by
  explicit owner order with a written cap.
- **Refinement:** one lever at a time (pace, pitch direction, energy,
  treatment), keep only improvement above judge noise, no hard-gate
  regression, revert losers; later characters move around earlier
  casts, never the reverse.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside
  noise, evaluator disagreement dominates, or cost cap reached.
- **Final whole:** cast judged together in scene order (who-is-who
  test muted-picture-off), then repo final-whole climb before
  publish; publish metrics (stayed/APV) arbitrate voice levers
  one variable per film.
- **Ledger:** candidate, lever, evidence, score, gates, measured
  F0/rate, cost, keep/revert/beam decision, next hypothesis.
- **Viral Front Gate:** inherits Stage 0 seed/persona, demand, one
  promise, packaging/opening, retention, share/save, emotion arc and
  score/gate; no script/render/casting spend before pass or logged
  owner override.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the incomplete-list
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on poses/beats, strongest/verdict
row last, completed table held at the end. Adaptation here: casting
grid / separation matrix fills character by character; strongest
(payoff-line) character last.
Declare row count + fill times in the brief/plan; every promised row
paid off, no fake/padded rows, Arabic RTL words-only shaping, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rehooked, share/save
  vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
  (8.3M -> 43.9M creator-reported repost example, not controlled proof).
