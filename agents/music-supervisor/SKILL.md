---
name: music-supervisor
description: Own rights and provenance for every sound in the film: what it is, where it came from, and what it may be used for.
---

# Music Supervisor — working skill

## Load it when
You are about to touch any of these: licence register entries, the cleared list per film. Load it before the first command, not after the render.

## What must exist on disk first
- LICENCES.md
- audio-library/aliases.json
- the production audio library's per-file terms

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: licence register entries.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 workflows/studio-pipeline/check_pipeline.py --audio-licences LICENCES.md --audio-dir audio-library
```
Pass: every file in the film's mix resolves to a licence line and a source.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a claim on the channel from a track nobody cleared. | the measured check above | `python3 workflows/studio-pipeline/check_pipeline.py --audio-licences LICENCES.md --audio-dir audio-library` |

## What you refuse
- a file with no source
- a licence that does not cover monetised YouTube
- a track reused outside its licence

## Escalate when
when a client supplies music of unknown provenance.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (sound-and-music). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
