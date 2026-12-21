# Casting Profiles — بروفايلات الشخصيات وخريطة الشخصية للصوت

Companion to `../SKILL.md` §3. Labels: **[measured]** reference/script,
**[rule]** inherited repo law, **[hypothesis]** audition proves it.
No voice has been generated for this skill yet [untested].

## 1. Profile schema (verbatim — copy per character)

```yaml
character: <name as in script>
role_in_story: <one line: what this voice argues in the story>
age_band: child | teen | young-adult | adult | older
gender_presentation: female | male   # matches drawn character [rule]
pitch_st: <semitones re 100 Hz, median F0 target>
rate_wpm: <sustained dialogue pace target>
timbre: <3-5 audible properties a blind judge can score>
accent_dialect: <EN family | Egyptian Cairo | declared other>
energy_range: [<min 1-5>, <max 1-5>]
emotion_range: [<emotions this character may carry>]
treatment: none | thought | phone | chorus | signage-robot
hardest_line: "<verbatim script line with the most traps>"
contrast_line: "<verbatim line, opposite emotion in range>"
separation_vs: [<character +Nst / +Nwpm, ...>]  # pairwise, SKILL §5
measured: {f0_median_st: null, f0_iqr_st: null, rate_wpm: null,
           tool: null, audition_file: null}   # filled at audition
```

Pitch anchors [arithmetic]: st = 12·log2(F0/100).
0 st=100 Hz · +3≈119 · +6≈141 · +9≈168 · +12=200 · +15≈238 ·
+19≈300 · +24=400. Typical bands [hypothesis]: adult male 0…+6 st,
adult female +9…+16 st, child +16…+24 st, older voices drift thinner
and slower more than lower.

## 2. Personality → voice mapping (full table)

Offsets relative to the lead (hero spoken) anchor — dialogue-driven, NO narrator by default [owner law 2026-12-21] unless "abs." All
[hypothesis] starting points; audition moves ±. Energy is the
character's allowed per-line range (1–5) [rule scale].

| # | Trait / role | Pitch | Pace | Timbre | Energy | Casting note |
|---|---|---|---|---|---|---|
| 1 | Lead hero, spoken | base (mid) | ~150–160 wpm dialogue rhythm [measured-anchored] | warm ordinary chest, polite-edited | 2–3 | Anchor: cast first, never moves for minors |
| 1b | Narrator (EXCEPTION, owner order only) | mid | 150–165 wpm | chest, smile-in-voice | 2–4 | Never default; grid re-runs pairwise incl. narrator |
| 2 | Loud inner voice / panic | +3 st | +20 wpm | bright, nasal edge, breath audible | 4–5 | Thought treatment; caps = full-volume thought, not shout |
| 3 | Calm authority (officer, judge) | low end of gender band | −20…−30 wpm | dry, clipped consonants, no breathiness | 1–3 | Anger = quieter+slower, never louder |
| 4 | Dry professional (interviewer, boss) | mid-high of band | −10 wpm | flat affect, precise consonants | 1–2 | Warmth withheld until payoff line |
| 5 | Gruff older man | −3 st | −30 wpm | gravel, chest, short phrases | 2–3 | Age in texture+pace before pitch |
| 6 | Warm mother | high-mid female band | −20 wpm | soft, smile, slight thinness | 2–4 | Phone treatment when remote; audition through filter |
| 7 | Innocent child | +16…+20 st abs. | lead ±10 wpm | clear, unforced, no baby-talk | 2–4 | Never adult pitch-shifted as final [hypothesis] |
| 8 | Comic heckler / neighbour | +3…+6 st | fast bursts | nasal, forward, grin audible | 4–5 | One-liners; reserve profile usually enough |
| 9 | Wise old man | −2…−4 st | −40 wpm | thin, dry, long pauses | 1–2 | Pauses are the character; budget silence |
| 10 | Charming villain | −2 st | −10 wpm, even | smooth, close, smile without warmth | 2–3 | Never raises voice; threat in evenness |
| 11 | Cold bureaucrat | mid of band | metronomic −15 wpm | flat, nasal, form-reading rhythm | 1–2 | Near-robot but human: drift must stay ≥1.5 st [rule] |
| 12 | Shy / edited-polite citizen | +2 st | −15 wpm, hesitant starts | soft, breathy, trailing line-ends | 1–2 | The "edited bubble" voice: contrast vs hero inner |
| 13 | Braggart / loud friend | +4 st | +15 wpm | bright, chest pushed, laugh-ready | 4–5 | Comedy energy; ration screen time |
| 14 | Best friend / confidant | +1…+2 st | lead pace | warm, relaxed, lower smile than lead | 2–3 | Closest to lead allowed — still ≥3 st or ≥20 wpm away [rule] |
| 15 | Robot / signage machine | fixed | even, metronomic | formant-shifted, band-limited | 2 flat | Flat drift declared exception (SKILL §4.4) |
| 16 | Crowd / chorus | spread across grid | anchor pace | layered reserves, 30–120 ms offsets | 3–5 | One clear anchor voice centred (SKILL §4.3) |

## 3. Age / gender / accent rules

- Gender presentation and age band match the drawn character
  [rule — hard gate]. Mismatch = candidate out before scoring.
- Age reads pace → texture → pitch, in that order [hypothesis]:
  older = slower + thinner/drier; younger = faster + brighter.
  Pitch alone makes caricatures.
- English lane: one accent family per film; max one deliberate
  accent contrast, only when outsider-ness is the story [hypothesis].
- Arabic lane: Egyptian Cairo for **every** character [rule —
  EGYPTIAN-ONLY GATE]; contrast via age/pace/register inside
  Egyptian (street vs official-Egyptian), never Gulf for authority.
  Reject markers: hard ق/ga in daily words, ج=/dʒ/ or /j/, fusha
  ذ/ث/ظ, Gulf lexicon (شلون، وايد، الحين، أبغى، زين). Required:
  ق→همزة spoken, ج hard g, ده/كده/تلاتة/كتير, ما…ش negation,
  عايز/دلوقتي/علشان/لسه/برضه/أوي/إزاي, بـ present / هـ future.
  (Full gate: emotional-voice-storytelling, EGYPTIAN-ONLY section.)
- Phonetic spelling two columns for every Arabic line: display text
  (captions) | TTS phonetic text (اكتبوها زي ما بتتنطق), selective
  tashkeel only, numbers as separated spoken words [rule].

## 4. Reserve profiles (one-line minors)

Pre-separated from a typical what-if grid (hero spoken +3 st/155 wpm).
Adjust if the film's grid differs; re-check pairwise before use.
All [hypothesis] targets.

| Reserve | pitch_st | rate_wpm | Timbre | Use |
|---|---|---|---|---|
| Adult M | −1 | 140 | plain chest, neutral | neighbour, trainer, cashier-M |
| Adult F | +14 | 160 | bright, friendly | date, cashier-F, colleague |
| Older M | −4 | 118 | thin, dry, slow | wise old man, grandfather |
| Older F | +10 | 122 | soft, slow, slight tremor | grandmother, older neighbour |

Routes for minors [rule by extension]: cut/signage, reserve
profile, or promoted full profile if payoff line — no narrator to
quote them [owner law]. Never reuse a
named character's voice for another person; never two confusable
minors in one scene (SKILL §3.5).

## 5. Grid design — بناء شبكة الأصوات على الورق

1. Place hero spoken (anchor). 2. Place hero inner opposite the trait
the story argues (loud vs edited). 3. Place payoff characters.
4. Fill minors from reserves. 5. Pairwise paper check: every pair
≥3 st OR ≥20 wpm [rule]; prefer pitch separation — rate separation
collapses under emotion [hypothesis]. 6. Check same-gender pairs
twice: they are where collisions hide (two women, two men).
7. Leave one empty slot (≥3 st from everyone) if a sequel/returning
character is plausible [hypothesis].
