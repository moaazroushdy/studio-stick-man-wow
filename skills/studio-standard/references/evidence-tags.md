# Evidence tags

Every rule in this studio says where it came from. One of three marks, on the rule itself:

| Mark | Means | What it costs to write |
| --- | --- | --- |
| **[مصدر]** source | A named document states it, and the rule gives the name, the link and the date it was read. | You opened it. An abstract, a publisher page or a search snippet is `[مصدر: مرجع]` and you say so. |
| **[ممارسة]** practice | A working rule: it shipped a film and was measured on the encoded file, or the owner asked for it, or it was read off one torn-down video. | You can name the film, the video id, the number and the date. |
| **[فرضية]** hypothesis | A guess, written down so it can be tested. | It never reaches the owner as fact and never becomes a gate threshold. |

A rule with no mark is not ready. It stays out of a skill until it has one.

## How it sits on the marks this studio already uses

`attention-and-curiosity` already marks its rules **[measured]** and **[folklore]**, and that file is the
model for the rest: it calls "you have 3 seconds / 1.7 seconds / 0.5 seconds" folklore and says to quote
no magic number. The mapping is direct and the existing text does not need rewriting:

- **[measured]** becomes **[مصدر]** when the thing measured is a named study or a platform's own statement,
  and **[ممارسة]** when what was counted is one of our films or one torn-down video.
- **[folklore]** becomes **[فرضية]**.
- What the two marks lack is the middle: a rule that is ours, works, and is not a study. That is
  **[ممارسة]**, and it is the mark most of this library will carry.

## The four things this changes

1. **A hypothesis is not a threshold.** `virality-and-algorithm/references/shorts-metrics.md` already
   says this for retention bands. It holds for every number a gate reads: a gate may only refuse a film
   on a `[مصدر]` or a `[ممارسة]` measured here. A `[فرضية]` threshold is a printed note.
2. **One claim, one mark.** A paragraph that cites a study and then adds a guess is two paragraphs.
   Most of the damage comes from a true sentence standing next to an invented one.
3. **A borrowed number keeps its borrow.** Measured on another channel, on adults, or on news articles
   is `[ممارسة]` at best, and it names what it was measured on.
4. **What is not proven is registered, not deleted.** Unproven claims live in `/UNVERIFIED.md`, one line
   each: the claim, the file it appears in, what would settle it.

## A rule also names what it is a rule about

**A rule can lose the thing it is a rule about.** Three times in two nights (11-12 Dec 2026): a pace
constant quoted without the lane it was measured in, a 3.5 s shot floor stated without the population it
was measured on, and a generated stats file edited by hand without its generator. Each sentence was true
where it was written and false where it was read. So a rule names its subject in the same sentence as its
number, and a file that is generated says so at the top and is never written by hand.

## Where each file carries its marks

- **A skill:** every rule that a person would otherwise take as fact.
- **A gate rule (`skills/gate_rules.src.json`):** an `evidence` field per rule, with the mark and, for
  `[مصدر]`, the name. `build_rules.py` writes it into `rules.json` and prints the counts every build.
- **`UNVERIFIED.md`:** the register itself. Nothing in it may be quoted to the owner as fact.

## Origin

Adapted from `Roushdy-Hegazy/animation-studio` (MIT, forked to `moaazroushdy/animation-studio` on
13 Dec 2026), where every rule is tagged `[مصدر]` / `[ممارسة]` / `[فرضية]` and the unproven claims are
collected in `research/UNVERIFIED.md`. Rewritten here to sit on the `[measured]` / `[folklore]` marks
`attention-and-curiosity` already uses.
