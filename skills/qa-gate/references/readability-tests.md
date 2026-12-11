# Readability tests this studio can actually run

The game pack's two hard gates end in tests that need five outside people. This studio cannot run
those, and a gate that says `pass` without them is lying. So each test is split into what is
measured here and what stays `unproven` until a person does it.

| Test | Measured here | Needs a person |
|---|---|---|
| Trait readability | silhouette overlap between two figures at 64 px; whether the label can be removed and the read survives | the five-person two-second test |
| Layer read | number of distinct value bands in a blurred frame; subject-versus-background contrast | "where is this, which way would you go" |
| Character pop | subject contrast against the stage, blurred and unblurred | whether the eye goes there first |
| Contact | planted-foot displacement between frames; hand-to-prop pin drift | whether it looks weighted |
| Motion alive | motion series with grain suppressed, longest still, first motion | whether it feels alive |

Record `unproven` in the scorecard rather than `pass`. A film can ship with `unproven` items when
the user is told which ones they are; it cannot ship with a `pass` nobody earned.

## Calibration note: a dark stage is not a white paper (kept deliberately)

Measured 2026-12-11 with the same motion series (270x480, area scale, 1 px box blur, grain
suppressed):

| Film | Stage | motion energy | longest still | first motion |
|---|---|---|---|---|
| stick1 | white paper, black ink | 2.43 | none over 2 s | 0.0 s |
| film7 | dark spotlight stage | 0.78 | 2.77 s | 0.0 s |

Both pass. They are not equally alive. A dark stage with small figures moves far fewer pixels than a
white paper film, so the same threshold means two different things. This note exists so that a
passing dark film is never read later as equal to a passing light one, and so the next threshold that
gets set is set per stage type rather than once for everything.
