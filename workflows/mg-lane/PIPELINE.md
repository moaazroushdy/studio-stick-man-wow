# The motion-graphics lane

The lane the owner ordered on 30 December 2026: films that move, that carry images rather than
stills with captions, and that open on a question or on something strange about something famous.

Machine-readable copy: [`pipeline.json`](pipeline.json). Gate detail is in that file's `gates`
block; `workflows/studio-pipeline/check_pipeline.py` validates it against the repository on every
push (every `workflows/*/pipeline.json` is checked, so a stage that names a gate nobody defined
fails the build).

## Stages

| # | stage | owner | artifact | gate |
|---|---|---|---|---|
| M0 | idea and hook | development-producer | `build/specs/<film>.spec.json` (the `hook` block) | MG-0 |
| M1 | spec and look | production-designer | `build/specs/<film>.spec.json` (layers, palette, shapes) | MG-1 |
| M2 | render | lighting-render | `out/<film>.mp4`, `.frames.json`, `.labels.json` | MG-2 |
| M3 | motion measurement | storyboard-previz | `out/<film>.mg.json` | MG-3 |
| M4 | the gate of record | editor | `out/<film>.mg.gate.json` | MG-4 |

## The three rules that bind it

1. **The repository is the only shared layer.** A stage that writes nothing did not happen.
2. **A check that cannot run is not a pass.** A gate with no input refuses and says what it could
   not measure.
3. **Never lower a rule to let a film through.** The lane adds `mg.*` thresholds; it lowers none of
   `gate.*`, `closa.*`, `rig.*` or `whatif.*`.

## How it meets the studio pipeline

`gate.py` asks an mg film the lane's questions (`build/mg/gate_mg.py`, `build/mg/lint.py`) in place
of the rig audit and the studio call-signature contract, which an HTML lane has neither of. Every
other check in `gate.py` still runs on the film: stills, freezes, loudness, clipping, contrast,
letterbox, caption schedule, label overlaps, plan declarations. The verdict for a film built to a
written spec reads `EXEMPTED` (exit 3), never `PASS`.

## The proof film

`build/specs/mg1.spec.json` → `out/mg1.mp4`, 24 s, six scenes, Arabic, sound effects only. Its
verdict is in `out/mg1.mg.gate.json` and `out/mg1.mp4.gate.json`.
