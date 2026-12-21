---
name: viral-skill-taxonomy
description: The 110 viral mechanisms on one page with the owner of each in this repo, seed and audience, idea and trend, packaging, hook, story, retention, psychology, visual, audio, editing, publish and measure. Load when you need to know which mechanism applies to a beat, or whether a mechanism has an owner here at all. It routes; it does not own the rules it points at.
---

# The 110 mechanisms (بوّابة التوجيه)

`references/110-mechanisms.md` holds the whole taxonomy: 110 mechanisms in 11 domains, each with the rule
it imposes, the gate or metric it is checked by, and **the skill in this repo that owns it now**. Nineteen
of them have no owner here, and the file says which: that list is the honest measure of what this studio
does not yet do, and it is the shopping list when a film keeps failing the same way.

## How to use it

1. **Find the beat you are stuck on** (a hook that does not stop, a middle that sags, a payoff nobody
   shares), then find the mechanism that addresses it in the table.
2. **Go to the owner.** The owner's numbers win; this page never restates a threshold. If two owners seem
   to claim the same rule, the overlap note in `INDEX.json` says which wins.
3. **If the row says gap, say gap.** Do not invent a rule for it mid-film and do not quietly import a
   number from the source library. A gap is either accepted for this film (and written down in the brief)
   or closed by building the skill properly.
4. **Declare what you used** in the brief: the mechanism, the owner skill, and the gate that proves it.

## The eleven domains, and what each is for

| domain | what it decides | the question it answers |
|---|---|---|
| 01 seed and audience | who is tested first, and what they must feel | who is this film for, exactly? |
| 02 idea and trend | whether the idea deserves production | is there demand, and is it ours? |
| 03 packaging | title, thumbnail, Frame 0, one promise | will a stranger click and stay? |
| 04 hook | the first 1.5 seconds and the re-hook | why would anyone not swipe? |
| 05 story | causality, want/need, escalation, verdict | why does this hold together? |
| 06 retention | resets, drip, rhythm, dead air | where would they leave? |
| 07 psychology | share, save, comment, identity, proof | why would they pass it on? |
| 08 visual | fingerprint, depth, colour, type, camera | does it look like us and read at 120px? |
| 09 audio | voice, Arabic, SFX, silence, mix | does it sound like a channel or a demo? |
| 10 editing | beats, cuts, B-roll, QC, determinism | is every frame earning its place? |
| 11 publish and measure | slot, score, funnel, calibration | what did we learn, and what changes? |

## What this page is not

- **Not a second rulebook.** Every number lives in its owner, and the owner's file is the authority.
- **Not evidence of virality.** The taxonomy came from catalogues of 200 videos, 200 books and 200
  courses at catalogue level (evidence label b). Nothing in it guarantees anything; the measured claims
  in this repo are the ones with a number read off an encoded file or a channel's own analytics.
- **Not a checklist to run all of at once.** A film that tries all 110 is a film with no idea. Pick the
  mechanisms that fit the category and the goal, that choice is `skills/viral-mechanism-router/`.

## Overlaps, and who wins

- `skills/viral-mechanism-router/`, chooses *which* mechanisms a given film uses, with contraindications.
  It wins on the choice; this page is the index behind it.
- `skills/studio-standard/`, the house bar and the crew table. It wins on everything.
- `skills/hook-taxonomy-mandatory/`, the 36 hook types and their declaration fields. It wins on hooks.
- Every other row's owner wins on its own row. Where a row's owner here and the source library disagree
  on a number, the owner here wins; that is what the owner column means.

## Keeping it honest

When a mechanism gets an owner (a new skill, or an existing skill that absorbs it), change that row's
owner cell and drop it from the gap list in the same commit. When a study or a film's data contradicts a
row, write the contradiction in the row rather than deleting it: the gap list is a record, not a to-do
list to be emptied by wishful editing.
