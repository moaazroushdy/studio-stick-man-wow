---
name: assistant-editor
description: Keep the record: names, versions, hashes and the registry that lets a verdict be tied to an artefact months later.
---

# Assistant Editor — working skill

## Load it when
You are about to touch any of these: registry entries per film, the manifest check run. Load it before the first command, not after the render.

## What must exist on disk first
- skills/MANIFEST.md and build_manifest.py
- build/plans, build/specs, out/
- gate verdict files

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: registry entries per film.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 skills/build_manifest.py --check && python3 skills/build_rules.py
```
Pass: manifest digest unchanged or deliberately updated, every artefact named and hashed.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a gate verdict that cites a different library digest than the one that ran, which makes every pass unauditable. | the measured check above | `python3 skills/build_manifest.py --check` |

## What you refuse
- a verdict with no artefact hash
- two different films under one name
- a registry that disagrees with the manifest

## Escalate when
when an artefact is missing and its verdict exists.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (render-pipeline, qa-gate). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
