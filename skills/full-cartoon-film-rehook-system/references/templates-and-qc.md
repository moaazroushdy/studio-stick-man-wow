# Templates & QC — قوالب جاهزة للنسخ

Companion to `../SKILL.md` §6. Copy per film into the film package
(e.g. `examples/<film>/BEAT_SHEET.md`). Labels: [measured] reference
`XsGxLAZHxaU`; [rule] owner/repo law; [hypothesis] test, don't claim.

---

## 1. Film beat sheet — hook/rehook slots per minute

Place the slots **before** writing scenes: one rehook slot every
30–45s [rule], rungs fixed (partial payoff ~25%, midpoint 45–55%,
return 75–85%, climax hook ~85%, ending loop final ~5%). Scenes fill
slots; a slot with no scene is a hole to write, not a slot to delete.

```markdown
# BEAT SHEET — <film> (<runtime> min, dialogue-only, NO narrator)
Declared hook: types [<n> <name>, <n> <name>] | source scene <id> |
  open question: "<...>" | stakes: <...> | ending loop: "<line/image>"

| Time | Rung | Channel | Type | Trigger (what just happened) | Dialogue (WHO: "line") | Visual cue | Audio cue | Loop +/- |
|---|---|---|---|---|---|---|---|---|
| 0:00 | Opening hook | word+event | quoted bubble | cold open, mid-conflict | HERO (bubble): "..." / OTHER: "..." | Frame 0 composed, motion running | bubble pop + first sound | +master |
| 0:25 | Premise rehook | colour+word | signage pop | rewind lands, new place | LOCAL: "..." (reads sign wrong) | placard slams in | paper slap | +rule |
| 0:55 | Escalation 1 | event | character entrance | hero comfortable | NEWCOMER: "..." | door entrance, cast turns | bell + line | +block |
| 1:30 | Rehook | word | number/stamp | first violation | SIGN/TICKET: "..." | ticket insert | printer | pay small, +bigger |
| ...  | (slot every 30-45s; rotate colour/word/event) | | | | | | | |
| ~25% | PARTIAL PAYOFF | <channel> | <type> | promise partly paid, stakes raise | WHO: "..." | | | pay part, +sharper |
| ~50% | MIDPOINT REVERSAL | word+event | loophole/twist | authority/elder hands over trick | WHO: "..." | stack 2 channels | | flip |
| ~80% | RETURN + FULL PAYOFF | colour+event | prop payoff / status flip | cold-open scene completed | WHO: "..." | accent colour lands | stamp thud | -master |
| ~85% | CLIMAX HOOK | event | stakes raise to public | private problem = everyone's | WHO: "...?" | widest stage | bed layer + | +climax |
| end  | ENDING LOOP | word (+colour) | callback line | smallest line, answered by cast | WHO: "..." / ALL: "..." | Frame-0 framing, new meaning | chorus, bed out | loop |
```

Shorts cutdown beat sheet (35–60s): same columns, slots every 7–10s
[rule]: 0:00 hook scene → ~0:10 gag rehook → ~0:20 escalation rehook
→ ~0:30 payoff of opening loop → final 2–4s loop line feeding Frame 0.

## 2. Open-loops ledger

Max **3 concurrent** open loops long-form, **2** in Shorts [hypothesis].
Opening a 4th requires closing one first. Every plant paid [rule].

```markdown
# OPEN LOOPS — <film>
| # | Loop (question a stranger can repeat) | Opened at | Paid at | Owner character | Status |
|---|---|---|---|---|---|
| L1 | Will the stamp say HIRED or FIRED? (master) | 0:03 | 5:35 | Interviewer | open |
| L2 | Can he think quietly enough to survive the city? | 0:40 | 6:30 | Hero | open |
| L3 | The grocery song — who else will hum it? (plant) | 3:55 | 4:50 | Officer/crowd | open |
Concurrent check at each rehook slot: count open rows ≤ 3. Unpaid at
credits = QC fail unless declared ending-loop into next episode.
```

## 3. Dialogue script format (NO narrator — every line has a WHO)

```markdown
## SCENE <id> — <place>, <timecode>, <palette family>
[stage: who is where, locked camera, beams; signage text verbatim]

WHO        | line                          | emotion        | mouth/bubble | reaction shot
HERO       | "Morning. Normal morning."    | forced calm    | mouth        | neighbour's wall thumps
HERO       | "Five more minutes."          | sleepy honest  | bubble       | bubble pops, small
NEIGHBOUR  | "NO." (through wall)          | flat, final    | mouth (off)  | hero sits up, eyes O
SIGN       | THINK QUIETLY. ORDINANCE 12.  | —              | signage      | hero reads it, mouths it wrong
```

Rules [rule]:
- `WHO` is a character, SIGN, STAMP, TICKET, or PHONE (a character on
  the phone) — never NARRATOR, never "VOICEOVER" unless the owner
  ordered that exception in writing for this film.
- `bubble` = the character's own inner voice (distinct treatment per
  `story-voice-casting`); `mouth` = spoken aloud. A bubble nobody
  reacts to within the scene is narration in a balloon — add a listener
  or cut the line.
- Mean line ≤7 words; setup line → 1–4 word reaction/verdict line
  [measured rhythm]. Emotion is a direction a voice can act
  ("forced calm"), not a mood adjective for the picture.
- Signage/stamp text is a line: verbatim text, placement, who reads it.
- Every scene ends on a reaction or a verdict, not on exposition.

## 4. Rehook audit QC checklist (hard-fail items marked ✗)

```markdown
# REHOOK AUDIT — <film> / <version>
## Ladder
- [ ] Declared hook complete (types, source scene, Frame 0, text,
      first line + speaker, first sound, question, stakes, payoff times) ✗
- [ ] Opening = most exciting scene, outcome withheld, rewind marked,
      return-to-scene payoff present ✗
- [ ] Partial payoff at ~25% (actual: ___) ✗
- [ ] Midpoint reversal at 40-60% (actual: ___) ✗
- [ ] Climax hook ~85% + ending loop hook in final ~5% ✗
## Cadence
- [ ] Longest stretch without a declared rehook: ___s (≤45 long / ≤10 Shorts) ✗
- [ ] Every rehook declared in shot list: channel, type, trigger,
      visual cue, audio cue (SFX or deliberate silence + reason) ✗
- [ ] Channel rotation: no 3 same-channel rehooks in a row; midpoint
      and climax stack 2 channels
- [ ] Joke beat sampled: gag every 8-10s; emotional low undercut ≤~10s
- [ ] Mean shot 2.6-3.2s; no still >3s without declared insert hold
## Dialogue law
- [ ] ZERO narrator/voiceover lines in script + shot list ✗
- [ ] Every line: WHO / line / emotion / mouth-or-bubble / reaction ✗
- [ ] Every bubble gets a listener reaction in-scene
- [ ] Each character's lines are speakable in their cast voice
      (story-voice-casting sheet attached)
## Loops & plants
- [ ] Open-loops ledger attached; max concurrent ≤3 (≤2 Shorts)
- [ ] Every plant paid; every promised loop closed or declared
      ending-loop ✗
- [ ] Escalation: one axis per block (place/relationship/cost)
## Craft gates (owned elsewhere, checked here)
- [ ] Muted 2s: topic + stakes + open question; signage readable 168px
- [ ] Palette/HEX lock respected; colour rehooks use locked families
      (palette-and-costume-casting)
- [ ] Entrances read at phone size (character-design); beauty gate
      avg ≥8 / no axis <7 where it applies
- [ ] No garbled text/Arabic anywhere ✗ (veto at any score)
- [ ] Ladder tournament ledger + virality BEFORE/AFTER recorded
      (score report-only until calibrated)
Verdict: PASS / FAIL (<first failing item>) — auditor ≠ author where feasible.
```

## 5. Hook-ladder tournament ledger (bounded hill-climbing)

```markdown
# LADDER TOURNAMENT — <film>
Objective (frozen): opening stop 20 / ladder no-sag 25 / payoff honesty
20 / joke density 15 / share-save-comment 10 / craft-beauty 10.
Hard gates: declared hook+ladder, zero narrator lines, originality,
every plant paid, no 45s gap, no garbled text, start-frame approval.
| Candidate | Cold-open scene | Midpoint flip | Channel pattern | Ending loop | Score | Decision |
|---|---|---|---|---|---|---|
| A | interview stamp | officer loophole | W-E-C rotation | "Goodnight" chorus | | beam/reject + why |
| B | ... (different mechanism, not rewording) | | | | | |
Beam 3 -> blind pairwise -> refine ONE rung/lever, max 2 rounds/stage,
3 final-whole. Keep only gains above noise. Log predicted vs realised
(stayed/VVSA, APV/completion, share/save) after publish, 24/48h.
```
