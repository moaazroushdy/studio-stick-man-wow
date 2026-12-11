---
name: animator-2d
description: Make the body correct: pose to pose, contacts, IK, weight. The figure must stand on the ground it is drawn on.
---

# 2D Animator — working skill

## Load it when
You are about to touch any of these: pose keys in the film script, a clean pose audit. Load it before the first command, not after the render.

## What must exist on disk first
- spec pose and contact fields
- build/motion.py and studio.py IK
- gate pose_tolerance, foot_slip_max_px, knee clearance

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: pose keys in the film script.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/pose_audit.py out/<film>.mp4 2>/dev/null || python3 build/motion_qa.py out/<film>.mp4 --strip
```
Pass: zero knee, slip and reach errors.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| the kneeling pusher and the skating foot: physical errors that make an audience distrust the whole film. | the measured check above | `python3 build/pose_audit.py out/<film>.mp4 2>/dev/null || python3 build/motion_qa.py out/<film>.mp4 --strip` |

## What you refuse
- a pose outside the joint tolerance
- a foot that slides on a moving ground
- a hand that does not reach the prop it holds

## Escalate when
when a required pose cannot be solved by the rig.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (movement-and-animation, character-design). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
