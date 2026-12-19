# Sources — verified 2026-12-19 (GitHub API, live)

Stars/license/last-push read from api.github.com on 2026-12-19.
Mechanics synthesised in own words; no code/text/assets copied.
Proprietary/AGPL sources contribute concepts only, never code.

## Editing / production systems & runtimes
| Repo | Stars | License | Last push | Mechanic adopted |
|---|---:|---|---|---|
| heygen-com/hyperframes | 110,505 | Apache-2.0 | 2026-12-19 | HTML→MP4 deterministic edit/render, agent-skill packaging |
| calesthio/OpenMontage | 89,707 | AGPL-3.0 | 2026-12-18 | pipeline-of-stages production thinking (concepts only, AGPL) |
| remotion-dev/remotion | 80,376 | custom (NOASSERTION) | 2026-12-19 | frame = function of time, programmatic composition; licence check before company use |
| FFmpeg/FFmpeg | 69,918 | LGPL/GPL parts | 2026-12-19 | filtergraph craft: trim/concat/xfade/sidechain duck/loudnorm, QC filters |
| mifi/lossless-cut | 47,290 | GPL-2.0 | 2026-12-16 | lossless trim/segment thinking, keyframe awareness |
| Zulko/moviepy | 15,354 | MIT | 2026-08-26 | clip algebra (subclip/concat/composite) as EDL mental model |
| mltframework/shotcut | 15,989 | GPL-3.0 | 2026-12-19 | MLT timeline/filter model |
| olive-editor/olive | 9,171 | GPL-3.0 | 2024-12-05 | node/timeline NLE concepts (stale — concepts only) |
| remotion-dev/skills | 9,803 | none declared | 2026-12-14 | agent-skill format for editing workflows |
| OpenShot/openshot-qt | 6,953 | NOASSERTION | 2026-12-12 | keyframed transitions/titles model |
| WyattBlue/auto-editor | 6,506 | Unlicense | 2026-12-19 | silence/dead-air detection → rough-cut tightening (never amputate breath) |
| KDE/kdenlive | 6,349 | GPL-3.0 | 2026-12-19 | MLT XML timeline, effects stack |
| Breakthrough/PySceneDetect | 5,856 | BSD-3 | 2026-12-05 | measure reference pacing: scene list → shot-length histogram |
| mifi/editly | 5,683 | MIT | 2025-05-12 | declarative JSON edit spec = EDL-as-data |
| AcademySoftwareFoundation/OpenTimelineIO | 2,173 | Apache-2.0 | 2026-12-18 | editorial timeline interchange model (tracks/clips/transitions/markers) |
| mltframework/mlt | 1,898 | LGPL-2.1 | 2026-12-19 | headless timeline render (melt), filter graph |
| KyaniteLabs/kinocut | 316 | Apache-2.0 | 2026-12-19 | guardrailed agent editing: dry-run, QC before render |

## Transcript / audio editing
| Repo | Stars | License | Last push | Mechanic adopted |
|---|---:|---|---|---|
| openai/whisper | 115,144 | MIT | 2026-08-31 | transcript-first editing (Descript-style: edit text = edit timeline) |
| ggml-org/whisper.cpp | 56,265 | MIT | 2026-12-11 | local word timestamps, caption timing |
| guillaumekln/faster-whisper | 27,621 | MIT | 2026-12-17 | fast word-level alignment for J/L trims |
| m-bain/whisperX | 26,954 | BSD-2 | 2026-11-21 | forced alignment + diarization for dialogue cuts |
| facebookresearch/demucs | 10,454 | MIT | 2024-04-24 | stem separation when voice/music arrive baked |
| DanielSWolf/rhubarb-lip-sync | 2,921 | NOASSERTION | 2026-12-12 | mouth-shape timing from voice (concepts) |

## Craft canon (books/theory, summarised in own words)
- Walter Murch, *In the Blink of an Eye* (1995/2001) — Rule of Six
  priority stack, blink-point cutting, eye-trace, sound-image relations.
- Sergei Eisenstein, "Methods of Montage" (1929) — metric, rhythmic,
  tonal, overtonal, intellectual montage.
- Continuity grammar — 180° line, eyeline match, match on action,
  J/L cuts, cutaway/insert (standard film-editing canon).
- Lev Kuleshov effect — meaning from juxtaposition; reaction shot
  carries emotion the face alone does not.

## Local house skills merged (not duplicated)
narration-measured-cuts, beat-sync-editing, closa-sync,
edit-and-rhythm (wow), sound-library-sfx, transition-sounds,
captions-artistry, bounded-hill-climbing. This skill conducts the
edit stage; specialists keep ownership (see SKILL.md table).
