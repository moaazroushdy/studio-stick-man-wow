# The crew: one prompt and one skill per role

38 roles across 13 departments, written for this repository. Each role directory holds two files:

- `PROMPT.md` - the agent prompt: mission, what it owns, what it refuses, the inputs it requires, the outputs it must produce, the check it passes before handoff, the failure it exists to catch.
- `SKILL.md` - the working skill: when to load it, the procedure, the exact command, the definition of done, and the failure it catches.

A role with no check is not a role. Every entry below names the command that decides whether its work is finished.

## The chain

```
brief -> development-producer -> screenwriter -> treatment-writer
      -> director -> dp / gaffer / first-ac -> storyboard-previz
      -> production-designer -> set-builder / wardrobe-makeup
      -> animation-director -> animator-2d / animator-3d-motion
      -> vfx-supervisor -> compositor / roto-matchmove
      -> modeller -> texture-shader -> lighting-render -> dit
      -> editor -> assistant-editor / motion-graphics
      -> colorist -> colour-pipeline
      -> sound-designer -> composer -> music-supervisor -> mixer
      -> density gate -> gate.py + score.py -> marketing-manager
      -> social-content-maker / key-art-designer
producer and line-producer hold the slate; first-ad holds the order; production-coordinator holds the room.
```

## The roles

### التطوير — Development

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| مطوّر الأفكار | [`development-producer`](development-producer/PROMPT.md) | `build/plans/<film>.plan.json` | `python3 build/plan.py --film <film> --source <id>` |
| كاتب السيناريو | [`screenwriter`](screenwriter/PROMPT.md) | `captions and verdict text inside build/specs/<film>.spec.json` | `python3 skills/build_rules.py` |
| كاتب المعالجة | [`treatment-writer`](treatment-writer/PROMPT.md) | `workflows/studio-pipeline/treatments/<film>.md` | `python3 workflows/studio-pipeline/check_pipeline.py --treatment workflows/studio-pipeline/treatments/<film>.md --spec build/specs/<film>.spec.json` |

### الإخراج — Direction

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| المخرج | [`director`](director/PROMPT.md) | `build/specs/<film>.spec.json` | `python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py` |
| المساعد الأول | [`first-ad`](first-ad/PROMPT.md) | `workflows/studio-pipeline/slate/<date>.json` | `python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json` |
| مصمم ستوري بورد / بريفيز | [`storyboard-previz`](storyboard-previz/PROMPT.md) | `the contact sheet and motion strip, with the three frames that decide the film named` | `python3 build/motion_qa.py out/<film>.mp4 --strip` |

### التصوير — Cinematography

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| مدير التصوير | [`dp`](dp/PROMPT.md) | `spec canvas, panels and layout fields` | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |
| مشغل أول / مساعد تركيز | [`first-ac`](first-ac/PROMPT.md) | `char_scale number for the film, recorded in the gate run` | `python3 build/density_check.py --film out/<film>.mp4 --source <id>` |
| مشرف الإضاءة | [`gaffer`](gaffer/PROMPT.md) | `lighting block of the spec` | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |
| مسؤول البيانات DIT | [`dit`](dit/PROMPT.md) | `out/<film>.mp4 plus its probe record and sha256, tied to the gate verdict` | `python3 studio doctor` |

### تصميم الإنتاج — Production Design

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| مصمم الإنتاج | [`production-designer`](production-designer/PROMPT.md) | `set and prop blocks of the spec` | `python3 build/density_check.py --film out/<film>.mp4 --source <id>` |
| منفذ الديكور / البناء | [`set-builder`](set-builder/PROMPT.md) | `set geometry in the film script` | `python3 build/motion_qa.py out/<film>.mp4 --strip` |
| الأزياء والماكياج | [`wardrobe-makeup`](wardrobe-makeup/PROMPT.md) | `costume and palette block of the spec` | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

### الأنيميشن — Animation

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| مدير الأنيميشن | [`animation-director`](animation-director/PROMPT.md) | `motion curves in the film script` | `python3 build/motion_qa.py out/<film>.mp4 --strip` |
| أنيميتور 2D | [`animator-2d`](animator-2d/PROMPT.md) | `pose keys in the film script` | `python3 build/pose_audit.py out/<film>.mp4 2>/dev/null || python3 build/motion_qa.py out/<film>.mp4 --strip` |
| أنيميتور 3D / موشن | [`animator-3d-motion`](animator-3d-motion/PROMPT.md) | `rotation curves in the film script` | `python3 build/motion_qa.py out/<film>.mp4 --strip` |

### المؤثرات البصرية — VFX

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| مشرف المؤثرات البصرية | [`vfx-supervisor`](vfx-supervisor/PROMPT.md) | `transition and end-card code` | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |
| كومبوزيتور | [`compositor`](compositor/PROMPT.md) | `final frames in out/` | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |
| فنان روتو / تراكينج | [`roto-matchmove`](roto-matchmove/PROMPT.md) | `mask and matte code paths` | `python3 build/motion_qa.py out/<film>.mp4 --strip` |

### CG / 3D — CG and 3D

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| مودلر | [`modeller`](modeller/PROMPT.md) | `geometry code` | `python3 build/motion_qa.py out/<film>.mp4 --strip` |
| تيكستشر / شيدر | [`texture-shader`](texture-shader/PROMPT.md) | `material code` | `python3 build/motion_qa.py out/<film>.mp4 --strip` |
| لايتنج / رندر | [`lighting-render`](lighting-render/PROMPT.md) | `out/<film>.mp4 frames` | `python3 build/<film>.py` |

### المونتاج — Editorial

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| المونتير | [`editor`](editor/PROMPT.md) | `cut structure in the film script` | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |
| مساعد المونتاج / الأرشيف | [`assistant-editor`](assistant-editor/PROMPT.md) | `registry entries per film` | `python3 skills/build_manifest.py --check` |
| مصمم موشن جرافيك | [`motion-graphics`](motion-graphics/PROMPT.md) | `caption and label draw calls` | `python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py` |

### التلوين — Colour

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| الكولوريست | [`colorist`](colorist/PROMPT.md) | `palette and grade code` | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |
| مسؤول سير العمل اللوني | [`colour-pipeline`](colour-pipeline/PROMPT.md) | `encode command and its probe record` | `ffprobe -v error -show_entries stream=pix_fmt,color_range,color_space,color_primaries,color_transfer -of json out/<film>.mp4` |

### الصوت — Sound

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| مصمم الصوت | [`sound-designer`](sound-designer/PROMPT.md) | `audio cue sheet` | `python3 build/audio.py ...` |
| مسجل صوت الموقع | [`location-recordist`](location-recordist/PROMPT.md) | `recorded takes with hash, sample rate, take number` | `python3 workflows/studio-pipeline/check_pipeline.py --take-log <file>` |
| الميكسر | [`mixer`](mixer/PROMPT.md) | `out/<film>.mp4 with the final audio` | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

### الموسيقى — Music

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| الملحن | [`composer`](composer/PROMPT.md) | `the bed file with its licence entry` | `python3 workflows/studio-pipeline/check_pipeline.py --audio-licences LICENCES.md --audio-dir audio-library` |
| مشرف الموسيقى | [`music-supervisor`](music-supervisor/PROMPT.md) | `licence register entries` | `python3 workflows/studio-pipeline/check_pipeline.py --audio-licences LICENCES.md --audio-dir audio-library` |

### إدارة الإنتاج — Production Management

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| المنتج | [`producer`](producer/PROMPT.md) | `approved slate` | `python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json --require-approved` |
| مدير الإنتاج | [`line-producer`](line-producer/PROMPT.md) | `the capacity record: films per day, mean render, mean gate` | `python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json --capacity` |
| منسق الإنتاج / المواقع | [`production-coordinator`](production-coordinator/PROMPT.md) | `the readiness record for the slot` | `python3 studio doctor` |

### التوزيع والتسويق — Distribution and Marketing

| role | slug | owns (first artifact) | gate it owns |
| --- | --- | --- | --- |
| مدير التسويق | [`marketing-manager`](marketing-manager/PROMPT.md) | `title pack: 25 scored candidates, the winner and its score` | `python3 workflows/studio-pipeline/check_pipeline.py --packaging <film>.packaging.json` |
| صانع المحتوى / السوشيال | [`social-content-maker`](social-content-maker/PROMPT.md) | `packaging file: description, tags ar+en, category, cut variants` | `python3 workflows/studio-pipeline/check_pipeline.py --packaging <film>.packaging.json` |
| مصمم الغلاف / الكي آرت | [`key-art-designer`](key-art-designer/PROMPT.md) | `the chosen poster frame with its ink measurement` | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

## Rules that bind every role

- The repository is the only shared layer. If it is not in the repo, it did not happen.
- A check that cannot run is not a pass.
- Never lower a rule to let a film through; change the rule and record why.
- Every claim about a film carries a number, a file path or a command.
- Arabic on screen follows `skills/ar-ai-tells.md`; Arabic in a document is Egyptian, plain and short.
- Audio ships at -14 LUFS integrated, true peak -1.0 dBTP. That is the mixer's number and the gate's rule.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
