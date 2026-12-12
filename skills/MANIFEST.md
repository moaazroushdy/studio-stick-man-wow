# Skills library - one library, one standard

Version: 1.1.12
Changelog: `skills/CHANGELOG.md`

Path: `skills/<name>/SKILL.md`, relative to the repository root. This is the only copy of the skills.
Every lesson inside carries its source video id and view count. A rule with no source is not a rule.

Manifest generated 2026-12-12 04:14 in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.

**Library digest: `8b6b264777a4786b905ebd7905481f9120897a1a09793618527b0127b0523818`**

Digest = sha256 over the sorted `<path> <sha256>` lines of the 89 files below. It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.

Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.

## Skills (35)

| skill | files | lines | skill sha256 | last changed | what it covers |
| --- | --- | --- | --- | --- | --- |
| 2d-documentary | 5 | 879 | `859c59d17533` | 2026-12-12 03:22 | Make a 16:9 stick-figure documentary video in code, start to finish: researched title ideas, length, script, voice-over sync, character sheets, visual |
| agent-design | 1 | 78 | `f5bf1fb86dea` | 2026-12-12 02:55 | Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between st |
| art-direction | 5 | 1148 | `-` | 2026-12-12 02:55 |  |
| audio-synthesis-foley | 1 | 17 | `2926a7c9d828` | 2026-12-12 02:55 | Procedurally synthesize 100% original music beds (pop-funk, synthwave, tense pulse) and material foley (wood creaks, heavy thuds, lightbulb dings, whe |
| auto-reframe | 1 | 47 | `90452efef226` | 2026-12-12 02:55 | Reframe real footage to 9:16 by tracking the largest face with a smoothed window. Real footage only — code-rendered films are already 9:16 and never p |
| camera-angles | 1 | 55 | `f292d18562f9` | 2026-12-12 02:55 | Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a |
| character-design | 2 | 102 | `56fec20abbaf` | 2026-12-12 02:55 | Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it befor |
| cinematography | 3 | 144 | `1187d33aad64` | 2026-12-12 02:55 | Decide where the camera stands, what it sees and how it moves, for every shot of a 2D or code-rendered film. Load it when writing a shot list or when  |
| colour-and-grade | 1 | 70 | `b0db2d5dd528` | 2026-12-12 02:55 | Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks mud |
| competitor-stack | 1 | 66 | `c74a64b97f1e` | 2026-12-12 02:55 | The best-of stack from the heavily starred GitHub repos (verified 2026-12-11) — what to adopt, adapt, and reject — and how each piece plugs into this  |
| costume-and-wardrobe | 1 | 54 | `5f678435e351` | 2026-12-12 02:55 | Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters,  |
| creative-script | 5 | 217 | `fed19a68e356` | 2026-12-12 02:55 | Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same t |
| depth-texture-3d | 1 | 87 | `6fd254ae21dc` | 2026-12-12 02:55 | Make a code-drawn frame read as deep, textured 3D instead of flat vector art. Load it when a frame looks flat, when the background is one gradient, wh |
| drawing-and-colour | 1 | 105 | `0f0efb67af0e` | 2026-12-12 02:55 | Draw the frame itself, before any grade: the layer stack, the single ground band, the cast's colour budget, the staging sizes that survive a muted pho |
| edit-and-rhythm | 4 | 249 | `0b1a7e0fc16b` | 2026-12-12 02:55 | Assemble the cut: where cuts land, how long shots hold, what transitions mean, and how the film breathes. Load it when joining shots, when a film feel |
| frame-layout | 1 | 32 | `840abc06e383` | 2026-12-12 02:55 | Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a  |
| highlight-mining | 1 | 94 | `c17aa3b97d71` | 2026-12-12 02:55 | Mine a long-form video for Shorts candidates. Transcribe it, classify its content type, rank highlights through an eight-signal virality framework, de |
| lighting | 1 | 56 | `7dd7198cb495` | 2026-12-12 02:55 | Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subj |
| marketing-and-distribution | 1 | 37 | `b12ce05c89f4` | 2026-12-12 02:55 | Title, thumbnail frame, description, hashtags, channel handle and posting packaging for a short. Load it after the film is cut and before anything is  |
| movement-and-animation | 4 | 226 | `61b6df094ed0` | 2026-12-12 02:55 | Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy |
| product-3d-modeling | 1 | 142 | `58f235915b25` | 2026-12-12 02:55 | Enterprise 3D product modeling for supplement packaging and rotationally symmetric products: measurement-first, engine selection (CAD lathe vs TRELLIS |
| production-design | 2 | 97 | `c8ac425d6653` | 2026-12-12 02:55 | Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and |
| qa-gate | 4 | 124 | `566706b02d47` | 2026-12-12 02:55 | The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encod |
| references | 1 | 35 | `-` | 2026-12-12 02:55 |  |
| render-pipeline | 1 | 94 | `da0db949324a` | 2026-12-12 02:55 | Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing  |
| scene-description | 1 | 85 | `b7df3fb36256` | 2026-12-12 02:55 | The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the  |
| shorts-playbook | 1 | 61 | `3ac8ce012b0f` | 2026-12-12 02:55 | The six Shorts modules as one connected assembly line — algorithm gate, hook formula, pacing, engagement, titles/thumbnails, upload strategy — and how |
| sound-and-music | 3 | 146 | `6e1417b06dfc` | 2026-12-12 02:55 | Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when  |
| story-and-hook | 4 | 274 | `b50ed7c7000f` | 2026-12-12 02:55 | Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before  |
| studio-standard | 4 | 211 | `6a433ff986a6` | 2026-12-12 02:55 | The house bar for every video this studio makes, for any topic, length or channel. Load it first, before any other studio skill. It holds the clarity  |
| success-factors | 3 | 229 | `6160df84f974` | 2026-12-12 02:55 | The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again befor |
| titan-business-growth | 12 | 2007 | `689604fc43cb` | 2026-12-12 02:55 | Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architec |
| video-deconstruction | 1 | 231 | `798911bf35bc` | 2026-12-12 02:55 | Analyze any uploaded reference video frame-by-frame and extract its complete story architecture, filmmaking telemetry, and two ready-to-execute reprod |
| virality-and-algorithm | 4 | 164 | `0d52d39638dd` | 2026-12-12 02:55 | The critic role. Reads a finished film against measured patterns from videos above 13M views and can fail a film that the technical gate and the grade |
| voice-and-captions-sync | 1 | 18 | `54e8d795528a` | 2026-12-12 02:55 | Generate neural voiceover audio with word-boundary timestamps using edge-tts (Egyptian Arabic and English), auto-duck background music, enforce the 1. |

## Library-level files

| file | lines | sha256 | last changed |
| --- | --- | --- | --- |
| CHANGELOG.md | 314 | `02c223dc04429fc5e728d0a876bef0fcdacd343ea1e46d08ead6a8e6d66f01d6` | 2026-12-12 03:22 |
| build_rules.py | 114 | `a851c77778bfaa0c8768db8135d2e52f27109a35340e46ea7a196cff58cbdc0a` | 2026-12-12 02:55 |
| build_manifest.py | 154 | `14d42e70d9e9662e09f646eb294e884fded0d3f97687402e6dbadd37ab44ef98` | 2026-12-12 02:55 |
| gate_rules.src.json | 377 | `23db6f4e6f4087684ead6e56a2dd297d7f57c091e21e6c8d860fd21408b8db80` | 2026-12-12 04:14 |
| rules.json | 2529 | `e0fd7a1e3642583cab0f420e6b3e983b44a83c85db279fe7cfb1331898d2bf3f` | 2026-12-12 04:14 |

## Every file, with its hash

| file | lines | bytes | sha256 | last changed |
| --- | --- | --- | --- | --- |
| 2d-documentary/SKILL.md | 153 | 9096 | `859c59d1753368beede95f51f7a3c1773381151100721bc389b7a93c49cf37b8` | 2026-12-12 02:59 |
| 2d-documentary/references/beats-and-camera.md | 315 | 19613 | `eebf5cd8eb2432b4faf9b85fcc80b0b60d816f067f9fa26c4a331488adac0b7d` | 2026-12-12 03:00 |
| 2d-documentary/references/render-and-qa.md | 110 | 5572 | `bb813979ff9fafc140523fc8674bc084c03953d527560b34c7a20fd1908962f4` | 2026-12-12 03:22 |
| 2d-documentary/references/script-dna.md | 173 | 9796 | `02a4a9df66790b10d7ca5e0167a4cb519f8f70c49ec27ae64197c346dfd7f772` | 2026-12-12 02:59 |
| 2d-documentary/references/sets-and-characters.md | 128 | 6813 | `164cc59fe570d506d7758719310eb1a9c1cd4debe4dafde4d65784c0509afc64` | 2026-12-12 02:59 |
| CHANGELOG.md | 314 | 33292 | `02c223dc04429fc5e728d0a876bef0fcdacd343ea1e46d08ead6a8e6d66f01d6` | 2026-12-12 03:22 |
| agent-design/SKILL.md | 78 | 4040 | `f5bf1fb86dea0b6ca8c865f8cd8e6bed1b1099d6a777cdcf4b717633dd5b5e31` | 2026-12-12 02:55 |
| art-direction/GAP-STUDY.md | 104 | 6332 | `8dff709da0f097e81a8e51d9b7872f481c2abb726de37c38eb4c7a22ac2060b2` | 2026-12-12 02:55 |
| art-direction/references/proportions.ar.md | 104 | 7387 | `2ec86c2ce03200547b80e6670bdc77903c971a758e2f66431e34da6f148e54fa` | 2026-12-12 02:55 |
| art-direction/references/proportions.json | 590 | 14365 | `cdcf31be6db96d19c9476154175e004d04583d81a22f7db58f88367fedee810d` | 2026-12-12 02:55 |
| art-direction/references/proportions.md | 298 | 18460 | `d7e82929a138cfe6689868d1d24a14a072e3f9a5511125363b8c9c3b667d5b00` | 2026-12-12 02:55 |
| art-direction/references/proportions.svg | 52 | 6437 | `109acc66b022ae6ef9913f40d0f329081a3913fb6528d27be92ebf748d8a0f54` | 2026-12-12 02:55 |
| audio-synthesis-foley/SKILL.md | 17 | 1827 | `2926a7c9d828498bd6dbfd529bcdd6de541cdc7fbb1d2a793f33c8de4f1c7909` | 2026-12-12 02:55 |
| auto-reframe/SKILL.md | 47 | 4219 | `90452efef226ec95eab8a63c132499183238256328c358980e5e2c897c75aa90` | 2026-12-12 02:55 |
| build_manifest.py | 154 | 6386 | `14d42e70d9e9662e09f646eb294e884fded0d3f97687402e6dbadd37ab44ef98` | 2026-12-12 02:55 |
| build_rules.py | 114 | 5086 | `a851c77778bfaa0c8768db8135d2e52f27109a35340e46ea7a196cff58cbdc0a` | 2026-12-12 02:55 |
| camera-angles/SKILL.md | 55 | 6058 | `f292d18562f964c59cfe8aae3473ea33eec4f833099b513f81035108560c66ca` | 2026-12-12 02:55 |
| character-design/SKILL.md | 48 | 4649 | `56fec20abbaf726e4f25d634efba64db4b3072b869834bf8ece0b439fa605703` | 2026-12-12 02:55 |
| character-design/references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-12 02:55 |
| cinematography/SKILL.md | 77 | 7953 | `1187d33aad64123098adb82586bc7aa728f1b8ca3c00780ac4858f24aaf5b922` | 2026-12-12 02:55 |
| cinematography/evals/evals.json | 24 | 1073 | `f74fa3213e1f18459f54a8d1a47534f5c7ba9d2d9a9008c8fac68c5bab254521` | 2026-12-12 02:55 |
| cinematography/references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-12 02:55 |
| colour-and-grade/SKILL.md | 70 | 4175 | `b0db2d5dd528dfe6dbe414e8ce107db05e9b1ab0ef82d06d52431eb48d8f517a` | 2026-12-12 02:55 |
| competitor-stack/SKILL.md | 66 | 11146 | `c74a64b97f1e2e6c7d428a560031422d0a3c9a63e570ee0efd8c2bc1ab2f0fa8` | 2026-12-12 02:55 |
| costume-and-wardrobe/SKILL.md | 54 | 3075 | `5f678435e35152c7a6e51f2a858d6b2cbd45fc0338886eb3c8cc4d07e356a36a` | 2026-12-12 02:55 |
| creative-script/SKILL.md | 65 | 6370 | `fed19a68e3564149c1db72132e31fc6253f38fd25734f2dda7ffb5a4913e3e4b` | 2026-12-12 02:55 |
| creative-script/evals/evals.json | 25 | 1180 | `8710e52166abd5a54555e6ac3b671d3269016abff6bc56bd371cd5469dd66242` | 2026-12-12 02:55 |
| creative-script/references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-12 02:55 |
| creative-script/references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-12 02:55 |
| creative-script/references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-12 02:55 |
| depth-texture-3d/SKILL.md | 87 | 10505 | `6fd254ae21dc0317baa037fa6d0f19c282ee5c346d83af0eaef575cadee5cec2` | 2026-12-12 02:55 |
| drawing-and-colour/SKILL.md | 105 | 9905 | `0f0efb67af0ecc80ddb4821df01a70a99108caac5b0fb6f5d4a912e833c7a045` | 2026-12-12 02:55 |
| edit-and-rhythm/SKILL.md | 119 | 12117 | `0b1a7e0fc16b6b621c442d665735ea3fe5a3318d6a1c60b8e75227e0606727c5` | 2026-12-12 02:55 |
| edit-and-rhythm/evals/evals.json | 24 | 997 | `c439076d36391ead8885a5c050159711e0b72da0ea8a13cb1ec98a3005a8098d` | 2026-12-12 02:55 |
| edit-and-rhythm/references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-12 02:55 |
| edit-and-rhythm/references/dead-air.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-12 02:55 |
| frame-layout/SKILL.md | 32 | 4173 | `840abc06e3834ab4d38579a3da99dd28d1037c07dea40a67f33ff6bdec72dd37` | 2026-12-12 02:55 |
| gate_rules.src.json | 377 | 16577 | `23db6f4e6f4087684ead6e56a2dd297d7f57c091e21e6c8d860fd21408b8db80` | 2026-12-12 04:14 |
| highlight-mining/SKILL.md | 94 | 8812 | `c17aa3b97d712ee2bc1176d15925d304fdba71f11a2238e9976a8ba2148afebc` | 2026-12-12 02:55 |
| lighting/SKILL.md | 56 | 4905 | `7dd7198cb49574b5b07794c16c156b37fe3d7df9cd1f8d3c1fe488be21d0134d` | 2026-12-12 02:55 |
| marketing-and-distribution/SKILL.md | 37 | 7798 | `b12ce05c89f4f14a7f4cf814b6b63d5a6441a5e7d4ebc7b2463aeedf0af81155` | 2026-12-12 02:55 |
| movement-and-animation/SKILL.md | 146 | 14485 | `61b6df094ed0e80d04422f1ea30a99a11dfe9b145dda258bc7c96c366aafc63c` | 2026-12-12 02:55 |
| movement-and-animation/evals/evals.json | 24 | 966 | `bbe248bdbf80effeb3466024437eabcfbd2c15e4053e9cd777ea93f64b8bf3b7` | 2026-12-12 02:55 |
| movement-and-animation/references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-12 02:55 |
| movement-and-animation/references/motion-levers.md | 23 | 1417 | `584e6b07cce74c3016943beb372fb6a2c0ea2093262139b76bab5edb6c360d67` | 2026-12-12 02:55 |
| product-3d-modeling/SKILL.md | 142 | 8078 | `58f235915b25bf9cb13ccbce63c3f6194e9058003646eb191d93d1368fa0a2de` | 2026-12-12 02:55 |
| production-design/SKILL.md | 52 | 5089 | `c8ac425d66531695800ce54451dd288ed810e48b30beae69c082b64ddd83c5f0` | 2026-12-12 02:55 |
| production-design/references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-12 02:55 |
| qa-gate/SKILL.md | 9 | 744 | `566706b02d4782d6a7616c789549146339e55c4abda82bdfdb9b996e938b801e` | 2026-12-12 02:55 |
| qa-gate/check.py | 60 | 2736 | `e8f41e27ab4670d2b9e40d6be82c252d6f38a1e432f78daef2dfe37826fd4d6b` | 2026-12-12 02:55 |
| qa-gate/evals/evals.json | 24 | 890 | `d92e38027c42b4329e77b7b2db85b956605205a233b1dee2ec0df2ac82b90145` | 2026-12-12 02:55 |
| qa-gate/references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-12 02:55 |
| references/README.md | 35 | 2308 | `ba4aea1b8bb1d1476717b1aa0f0321227ae34a9238714c785bdca65d1aae0f40` | 2026-12-12 02:55 |
| render-pipeline/SKILL.md | 94 | 4229 | `da0db949324aa871fdea6f29385424b88e0c5f0574743883f71bcccb4ce3c30c` | 2026-12-12 02:55 |
| rules.json | 2529 | 111178 | `e0fd7a1e3642583cab0f420e6b3e983b44a83c85db279fe7cfb1331898d2bf3f` | 2026-12-12 04:14 |
| scene-description/SKILL.md | 85 | 6938 | `b7df3fb36256584e4cb80b9b78aec67d0a7f6cf27c5255f9501048c0f026e190` | 2026-12-12 02:55 |
| shorts-playbook/SKILL.md | 61 | 11486 | `3ac8ce012b0fbeeda9bf255ed26dc8f5c5c5f3ecd515e05188795c07c1679373` | 2026-12-12 02:55 |
| sound-and-music/SKILL.md | 62 | 5077 | `6e1417b06dfc9e2b07d4b2da28b8fa8e6be3f16591fe4fab39154add6cf7d70d` | 2026-12-12 02:55 |
| sound-and-music/evals/evals.json | 24 | 1002 | `79e1fb1def6d73fc49eeae0244414f7725265439329533146ec74287e53c866e` | 2026-12-12 02:55 |
| sound-and-music/references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-12 02:55 |
| story-and-hook/SKILL.md | 164 | 26317 | `b50ed7c7000fb9f3512e3e3a7b662f89c003bb85389a25707205dafe8dc6e5b6` | 2026-12-12 02:55 |
| story-and-hook/evals/evals.json | 24 | 1028 | `52d8367dca855e70a06e538936b145656ccf2b2cdcd1a0033478ec65fd9d0585` | 2026-12-12 02:55 |
| story-and-hook/references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-12 02:55 |
| story-and-hook/references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-12 02:55 |
| studio-standard/SKILL.md | 115 | 20886 | `6a433ff986a6a15ca77043cf3bfb0e7e362db940d9184906c596e1d265c0a4f9` | 2026-12-12 02:55 |
| studio-standard/evals/evals.json | 24 | 1151 | `34f908a0f877ecf79f3ad88111ea639bcdfffaa86c346c2e3a41e47387135785` | 2026-12-12 02:55 |
| studio-standard/references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-12 02:55 |
| studio-standard/references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-12 02:55 |
| success-factors/SKILL.md | 162 | 11354 | `6160df84f97424ea2095837c64b9cb5a31cc151b165bb24ede0075511b2f9795` | 2026-12-12 02:55 |
| success-factors/evals/evals.json | 24 | 961 | `da1774bf55493f38c744f172e66253817daf457a9abc575e97d4a7bd9f965e6e` | 2026-12-12 02:55 |
| success-factors/references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-12 02:55 |
| titan-business-growth/SKILL.md | 177 | 13733 | `689604fc43cb44c3f2639ac634b60a42457ab85eeb5b702b60d5ab9f14e7d822` | 2026-12-12 02:55 |
| titan-business-growth/briefs/shorts-studio.brief.json | 325 | 16295 | `14a4b916cede2298520c9714d424affb79093abcf5705ea051ea625f6329490b` | 2026-12-12 02:55 |
| titan-business-growth/film_handoff.py | 101 | 4616 | `b019e8a8c4ef08e4bcb143e0c9c7b6c38f2fdc5f11b099436a6df63a5781122c` | 2026-12-12 02:55 |
| titan-business-growth/generate.py | 614 | 27702 | `f22e67e9bcd049900ca470b8c5e4def4ea2ab8503c1933514d530f7fec59b91c` | 2026-12-12 02:55 |
| titan-business-growth/references/attention-and-content.md | 98 | 5946 | `7736bf96db8741ec710a06ee9fe21722d0b9c6e552b900062acb4128c51dd5d7` | 2026-12-12 02:55 |
| titan-business-growth/references/hooks-and-angles.md | 84 | 5232 | `8286608a0bc9920081d5a483cf8bf50538c0cd784b88ae00a51003f0094e8b3a` | 2026-12-12 02:55 |
| titan-business-growth/references/landing-page-copy.md | 81 | 4984 | `86c5e88c6cf2d22c72c2e71f2d0d5e895c6326f14bcfb7340dc81865ffeccc44` | 2026-12-12 02:55 |
| titan-business-growth/references/market-and-competitor-audit.md | 123 | 6167 | `9b0d45be6854914c95249f6c24e0250b0af4457d21eaff7a7822dc6d5f353611` | 2026-12-12 02:55 |
| titan-business-growth/references/objection-handling.md | 71 | 4942 | `c45aafd7ac415e53fedbe61dbbd9bf2a1dfb8a3db9ff6d933beb628c6bf0cad7` | 2026-12-12 02:55 |
| titan-business-growth/references/offer-construction.md | 112 | 6725 | `a0489f257b48d9dc138d960b5f6da365db469a4adf1052927252263bb3ca5ee0` | 2026-12-12 02:55 |
| titan-business-growth/references/output-format.md | 127 | 6303 | `ee6889d50b9c4ddcbde174514d46768d7a7adf3ea9086260dcf179f1ea254cb6` | 2026-12-12 02:55 |
| titan-business-growth/references/pricing-and-guarantees.md | 94 | 6315 | `4fa525b88a78c07040130728fb94574b47b37f24903ba682f5b74d275c85729c` | 2026-12-12 02:55 |
| video-deconstruction/SKILL.md | 231 | 14114 | `798911bf35bcb062f8b73983487f76c1b8a06a2b8ca7d7714a94ec4ab784e586` | 2026-12-12 02:55 |
| virality-and-algorithm/SKILL.md | 52 | 9291 | `0d52d39638dd6cf170d605434f5f2f7e0e302526b54f820f06e5b9568552b565` | 2026-12-12 02:55 |
| virality-and-algorithm/evals/evals.json | 24 | 962 | `539be666c9e41384a3561f810d9affe0df396263761b226d667a9618fb25a147` | 2026-12-12 02:55 |
| virality-and-algorithm/references/shorts-algorithm-2026-12.md | 53 | 3311 | `d437ae19bf9487b36b391e48ca037383b745a6030456fdd0400aa542b46adccc` | 2026-12-12 02:55 |
| virality-and-algorithm/references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-12 02:55 |
| voice-and-captions-sync/SKILL.md | 18 | 2128 | `54e8d795528a8f2dbed9cc18244d2f9b6e39509af6ac279f2f2ab168b19534ba` | 2026-12-12 02:55 |

## Verify

```
cd skills && python3 build_manifest.py --check
```

`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.
