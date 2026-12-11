---
name: mixer
description: Deliver the mix: -14 LUFS integrated, true peak -1.0 dBTP, no clipping, and a balance that survives a phone speaker.
---

# Re-recording Mixer — working skill

## Load it when
You are about to touch any of these: out/<film>.mp4 with the final audio, the loudness record: input LUFS, output LUFS, peak. Load it before the first command, not after the render.

## What must exist on disk first
- build/audio.py
- ffmpeg loudnorm measurement
- gate.lufs, gate.peak_dbfs, gate.clipped_share_max

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: out/<film>.mp4 with the final audio.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: integrated loudness at -14 LUFS within the rule's tolerance, true peak at or below -1.0 dBTP, clipped share under the limit.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| audio that is quiet, loud or distorted on a phone speaker - the three ways a good picture gets scrolled past. | the measured check above | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

## What you refuse
- a mix outside the loudness band
- a peak above -1.0 dBTP
- a mix that clips on any sample

## Escalate when
when a cue cannot reach the loudness band without clipping.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (sound-and-music). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
