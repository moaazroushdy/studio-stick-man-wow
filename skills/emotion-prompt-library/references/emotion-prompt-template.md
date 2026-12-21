# Emotion prompt template — fill it, do not improvise it

Fill: `EMOTION` = [ ] · `INTENSITY` = [1-10] · `CHARACTER` = [ref] · `ACTION` = [ ] · `LOCATION` = [plate]

Then expand from `references/emotions/<emotion>.md`:

> "[CHARACTER ref] [ACTION], emotion [EMOTION] intensity [x]: facial [from sheet], body [from sheet],
> voice [from sheet, line: '...'], lighting [from sheet], colour [from sheet], camera [from sheet,
> size/angle/move], sound [foley and ambience from the sheet; music only if a score is ordered],
> location [plate, continuity], information order [tension -> context -> payoff], duration [s],
> aspect [ ], negative: face change, outfit change, text, watermark, emotion mismatch."

Pipeline: declare the emotion per beat in the brief -> load the sheet -> fill the prompt -> muted still
test -> voice-only test -> peak and end check.

## Lane lines to add before pasting

- Music-free lane: append "no music, ambience and foley only".
- سر الإشراق lane, any shot with a woman: "woman wearing a hijab, modest loose clothing" in the positive
  line, and "no bare hair" in the negative line. A still that comes back without it is rejected, not
  edited around.
- Character lock in force: paste the approved character sheet's own description, not a paraphrase of it.

## What to keep with the shot

The filled prompt, the still, the muted read and the voice-only pass. A shot whose prompt was not saved
cannot be re-rendered when the owner asks for one change.
