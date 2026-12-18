# Skills library - one library, one standard

Version: 1.1.12
Changelog: `skills/CHANGELOG.md`

Path: `skills/<name>/SKILL.md`, relative to the repository root. This is the only copy of the skills.
Every lesson inside carries its source video id and view count. A rule with no source is not a rule.

Manifest generated 2026-12-18 19:12 in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.

**Library digest: `b6661265a59f3c3cf4b7cfb6136f08960980ff638a690929478ccb4e91f65c8f`**

Digest = sha256 over the sorted `<path> <sha256>` lines of the 151 files below. It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.

Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.

## Skills (80)

| skill | files | lines | skill sha256 | last changed | what it covers |
| --- | --- | --- | --- | --- | --- |
| 2d-documentary | 5 | 882 | `288c42e5d91b` | 2026-12-18 19:11 | Make a 16:9 stick-figure documentary video in code, start to finish: researched title ideas, length, script, voice-over sync, character sheets, visual |
| 31-file-level-audit-upgrades | 1 | 39 | `2cdb5f2c1510` | 2026-12-18 19:11 | Upgrades from file-level audit of 713 video-skill repos (42,038 skill/pipeline/QC files read) — texture/lighting, sound mix/master, acting, approval + |
| 3d-to-ai-pipeline | 1 | 53 | `d8f9a0064d8f` | 2026-12-18 19:11 | "خطوة الـ 3D-to-AI زي ما Reallusion AI Studio بتعملها: تثبيت الشخصية والوضعية والكاميرا والإضاءة في 3D أولاً، بعدين توليد موجّه بالـ block-out. مع تشي |
| accessibility-provenance-incremental | 1 | 13 | `dea38cfa0dbb` | 2026-12-18 19:11 |  |
| agent-design | 1 | 78 | `f5bf1fb86dea` | 2026-12-18 19:11 | Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between st |
| agent-storyboard-gate | 1 | 87 | `31f5b9f56929` | 2026-12-18 19:11 | Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per |
| animated-story-studio | 4 | 796 | `1d2ea08f37c6` | 2026-12-18 19:11 | "Money Degree Animated Story Studio: makes viral flat cel caricature cartoon true-story Shorts in one Claude chat with Higgsfield only (Nano Banana 3  |
| anime-dance-route | 1 | 77 | `83a4abb25562` | 2026-12-18 19:11 | Anime dance Shorts production route - original character sheet lock, greenscreen/transparent dance generation or code-built beat stage, beat-grid chor |
| arabic-ai-voice-pronunciation | 2 | 249 | `d6f740cccbbf` | 2026-12-18 19:11 | Make Arabic AI voice (Egyptian dialect first, MSA when chosen) pronounce correctly and naturally — selective tashkeel, dialect-as-spoken spelling, num |
| arabic-video-typography | 1 | 89 | `6519284fff28` | 2026-12-18 19:11 | Arabic on-screen text for video done right — full-glyph fonts, RTL shaping, caption size/safe zones, disclaimer placement, glyph-box QC. Use for any A |
| art-direction | 5 | 1148 | `-` | 2026-12-18 19:11 |  |
| attention-and-curiosity | 1 | 308 | `00d565868b97` | 2026-12-18 19:11 | Why a stranger stops, stays, and finishes a stickman Short: the science of curiosity (information gap), attention mechanics, Frame 0 / first-1.5s hook |
| audience-persona-per-video | 2 | 131 | `b62341455530` | 2026-12-18 19:11 | One audience persona sheet per video/ad BEFORE scripting — who exactly, generation, dialect/language that works with them, pain/desire/objections, wor |
| audio-synthesis-foley | 1 | 27 | `a84ec97ef753` | 2026-12-18 19:11 | Procedurally synthesize 100% original music beds (pop-funk, synthwave, tense pulse) and material foley (wood creaks, heavy thuds, lightbulb dings, whe |
| auto-reframe | 1 | 47 | `90452efef226` | 2026-12-18 19:11 | Reframe real footage to 9:16 by tracking the largest face with a smoothed window. Real footage only — code-rendered films are already 9:16 and never p |
| beat-sync-editing | 1 | 82 | `be6097ecbf40` | 2026-12-18 19:11 | Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spo |
| camera-angles | 1 | 55 | `f292d18562f9` | 2026-12-18 19:11 | Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a |
| character-design | 2 | 103 | `d3da87efb284` | 2026-12-18 19:11 | Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it befor |
| cinematography | 3 | 144 | `1187d33aad64` | 2026-12-18 19:11 | Decide where the camera stands, what it sees and how it moves, for every shot of a 2D or code-rendered film. Load it when writing a shot list or when  |
| closa-animation-only | 1 | 39 | `af475c73dd29` | 2026-12-18 19:11 |  |
| closa-layers-character-motion | 1 | 75 | `95409e411342` | 2026-12-18 19:11 |  |
| colour-and-grade | 1 | 70 | `b0db2d5dd528` | 2026-12-18 19:11 | Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks mud |
| competitor-stack | 1 | 66 | `c74a64b97f1e` | 2026-12-18 19:11 | The best-of stack from the heavily starred GitHub repos (verified 2026-12-11) — what to adopt, adapt, and reject — and how each piece plugs into this  |
| costume-and-wardrobe | 1 | 54 | `5f678435e351` | 2026-12-18 19:11 | Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters,  |
| creative-script | 5 | 229 | `f6b80a63e07c` | 2026-12-18 19:11 | Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same t |
| depth-texture-3d | 1 | 89 | `d98dd9dc7323` | 2026-12-18 19:11 | Make a code-drawn frame read as deep, textured 3D instead of flat vector art. Load it when a frame looks flat, when the background is one gradient, wh |
| drawing-and-colour | 1 | 105 | `0f0efb67af0e` | 2026-12-18 19:11 | Draw the frame itself, before any grade: the layer stack, the single ground band, the cast's colour budget, the staging sizes that survive a muted pho |
| dub-localize-en-ar | 1 | 75 | `efb87f920841` | 2026-12-18 19:11 | EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, s |
| edit-and-rhythm | 4 | 250 | `20660694d2b9` | 2026-12-18 19:11 | Assemble the cut: where cuts land, how long shots hold, what transitions mean, and how the film breathes. Load it when joining shots, when a film feel |
| egyptian-golden-announcer-voice | 1 | 152 | `e33fc097f6ca` | 2026-12-18 19:11 | Egyptian TV/ad golden announcer voice for ads, promos, explainers and brand films — deep resonant male authority without shouting, Cairo dialect as sp |
| emotional-voice-storytelling | 2 | 329 | `a1d3e760cdd7` | 2026-12-18 19:11 | Emotional voice storytelling (user order 2026-12-14): the voice reacts with feeling while telling the story — tips from the best 20 storytellers and b |
| film-style-library-99 | 2 | 178 | `b15393dcbb73` | 2026-12-18 19:11 | Pick one of 99 code-made film styles (15 categories, indexed from Lemo-Opuscar) at film-plan / ad-directing stage, then direct it with our hook, finge |
| fine-arts-character-drawing | 1 | 661 | `703b7f3bf2bc` | 2026-12-18 19:11 | رسم شخصيات بمستوى فنون جميلة — Fine Arts Character Drawing. Construction/anatomy, appeal, light/color, character sheets, AI-art production route, beau |
| flow-automation-guardrails | 1 | 100 | `8bc1b184a078` | 2026-12-18 19:11 | Guardrails for automating Google Flow (Veo/Omni/Nano Banana) generation from an agent - ToS and credit audit before any automation, account/credit led |
| frame-layout | 1 | 35 | `088ee77f683b` | 2026-12-18 19:11 | Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a  |
| highlight-mining | 1 | 94 | `c17aa3b97d71` | 2026-12-18 19:11 | Mine a long-form video for Shorts candidates. Transcribe it, classify its content type, rank highlights through an eight-signal virality framework, de |
| hollywood-story-craft | 1 | 59 | `2b4d4843dd45` | 2026-12-18 19:11 | "إزاي استوديوهات هوليوود (بيكسار/ديزني) بتبني فيلم أنيميشن: القصة الأول، البساطة، الجاذبية (appeal)، رغبة الشخصية وعيبها، الـ story reel والـ Braintru |
| kids-colour | 1 | 44 | `1062dd2c2d1b` | 2026-12-18 19:11 | "الألوان والتباين اللي الأطفال ٣-٦ و٦-١٠ بيستجيبوا ليه فعلاً، وإيه اللي بيتعبهم أو بيلخبطهم، وقواعد إمكانية الوصول. مبني على دراسات مسمّاة + WCAG. حمّ |
| kids-story-structure | 1 | 26 | `6aca474860bb` | 2026-12-18 19:11 | "بنية الحلقة القصيرة للأطفال ٣-١٠: الخطاف، الأمان، السؤال والسكتة، المنعطف القصير، الهبوط الهادي. حمّله مع hollywood-story-craft." |
| legendary-viral-shorts | 2 | 384 | `5c703467cfae` | 2026-12-18 19:11 | The ads-legendary merger (user order 2026-12-14): all 20 legendary advertising sub-skills distilled into the stickman Shorts pipeline so every film is |
| lighting | 1 | 56 | `7dd7198cb495` | 2026-12-18 19:11 | Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subj |
| marketing-and-distribution | 1 | 40 | `84f9be91723e` | 2026-12-18 19:11 | Title, thumbnail frame, description, hashtags, channel handle and posting packaging for a short. Load it after the film is cut and before anything is  |
| masha-engagement-deconstruction | 1 | 57 | `b003d005442e` | 2026-12-18 19:11 | "تشريح ماشا والدب: ليه الطفل بيتعلّق بيها، وميكانيكا الانتباه اللي فيها (العلاقة، الإيقاع الكوميدي، شبه الصمت، الصوت، شكل الحلقة، التكرار، التصاعد)، و |
| movement-and-animation | 4 | 226 | `61b6df094ed0` | 2026-12-18 19:11 | Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy |
| narration-measured-cuts | 1 | 82 | `8a0432542f42` | 2026-12-18 19:11 | Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repea |
| own-asset-clipper | 1 | 77 | `e52b7cdee8de` | 2026-12-18 19:11 | Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word  |
| pairwise-qa-gate | 1 | 77 | `38e3ef68108e` | 2026-12-18 19:11 | Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent  |
| performance-and-emotion | 1 | 57 | `774e0fda7bba` | 2026-12-18 19:11 | "التمثيل والإيموشن في الأنيميشن: إزاي الشخصية تحس من غير حوار (الوش، العين، الحواجب، خط الجسم، الوضعية، التوقيت والثبات، التوقع والمتابعة، الجاذبية).  |
| platform-text-safe-zones | 6 | 111 | `a3c51a3f8c98` | 2026-12-18 19:11 | Where on-screen text, captions, hooks, disclaimers, logos and CTAs may sit on 9:16 video per platform (TikTok, YouTube Shorts, Facebook/Instagram Reel |
| presentation-opening-video | 1 | 38 | `c6c81a2ae53a` | 2026-12-18 19:11 |  |
| product-3d-modeling | 1 | 142 | `58f235915b25` | 2026-12-18 19:11 | Enterprise 3D product modeling for supplement packaging and rotationally symmetric products: measurement-first, engine selection (CAD lathe vs TRELLIS |
| production-design | 2 | 97 | `c8ac425d6653` | 2026-12-18 19:11 | Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and |
| qa-gate | 4 | 124 | `566706b02d47` | 2026-12-18 19:11 | The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encod |
| quran-and-hadith | 1 | 69 | `e2f4b497cd8c` | 2026-12-18 19:11 | "خطوة إلزامية في أي إنتاج فيه آية أو حديث: الآية بتتسمع بصوت الشيخ مشاري راشد العفاسي (مش بصوت الراوي)، والملف بيتحقق منه، والنص بيتعرض على الشاشة، وا |
| references | 1 | 35 | `-` | 2026-12-18 19:11 |  |
| render-pipeline | 1 | 94 | `da0db949324a` | 2026-12-18 19:11 | Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing  |
| retention-by-action | 1 | 78 | `19a61399a86c` | 2026-12-18 19:11 | Retention-by-action viral system studied from Loa Vert @artgrowthclub (2026-12-16): an unresolved visible task carries attention while the idea is del |
| roblox-story-system | 1 | 85 | `c54b24bed35e` | 2026-12-18 19:11 | Premium faceless Roblox-style 3D animated story Shorts channel + video system (user-supplied 2026-12-17). Channel branding steps (name/handle/descript |
| safety-and-ethics | 1 | 32 | `ef0e7c77cb9c` | 2026-12-18 19:11 | "الأمان النفسي والتصميم الأخلاقي: مفيش تخويف، مفيش إدمان مقصود، حدود المشاهدة، وخصوصية الطفل. حمّله من الـ brief لحد النشر." |
| scene-description | 1 | 85 | `b7df3fb36256` | 2026-12-18 19:11 | The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the  |
| search-demand | 2 | 566 | `e951e8e8771a` | 2026-12-18 19:11 | Choose the film's subject from what people in Egypt actually type into YouTube and Google, and choose the phrase the title leads with, from one dated  |
| shared-video-craft | 1 | 16 | `9bb3b5ad416c` | 2026-12-18 19:11 |  |
| shorts-playbook | 1 | 77 | `5bb272ef8c4f` | 2026-12-18 19:11 | The six Shorts modules as one connected assembly line — algorithm gate, hook formula, pacing, engagement, titles/thumbnails, upload strategy — and how |
| shorts-stuck-diagnosis | 1 | 133 | `d2f34530653e` | 2026-12-18 19:11 | Diagnose YouTube Shorts stuck at ~1K / low views by metrics, not superstition. Seed-audience waves, VVSA (viewed vs swiped away / stayed to watch), re |
| sound-and-music | 3 | 158 | `4f85173ffe73` | 2026-12-18 19:11 | Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when  |
| story-and-hook | 4 | 317 | `4b76202f0757` | 2026-12-18 19:11 | Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before  |
| studio-standard | 5 | 277 | `d1928a37ac0c` | 2026-12-18 19:11 | The house bar for every video this studio makes, for any topic, length or channel. Load it first, before any other studio skill. It holds the clarity  |
| success-factors | 3 | 232 | `e456583975d9` | 2026-12-18 19:11 | The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again befor |
| symptom-cause-fix-diagnostics | 1 | 242 | `dd01960302b9` | 2026-12-18 19:11 | Symptom-to-cause-to-fix diagnostics for every video, developed 2026-12-16 from the user's "Idiot proof content strategy" board. Mandatory before publi |
| titan-business-growth | 12 | 2007 | `689604fc43cb` | 2026-12-18 19:11 | Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architec |
| trend-idea-mining | 1 | 74 | `1c546e2913c0` | 2026-12-18 19:11 |  |
| video-deconstruction | 1 | 262 | `b5c97491c075` | 2026-12-18 19:11 | Analyze any uploaded reference video frame-by-frame and extract its complete story architecture, filmmaking telemetry, and two ready-to-execute reprod |
| viral-probability-gate | 2 | 510 | `a0125765cf76` | 2026-12-18 19:11 | Pre-publish viral probability gate with precise timing/camera/edit measurement. Scores every Short/ad BEFORE upload (hook, VVSA proxy, retention desig |
| viral-stickman-shorts | 1 | 466 | `54d01b72469d` | 2026-12-18 19:11 | Money Degree Viral Stickman Shorts. A content machine for viral "why/how" stickman Shorts (hand-drawn cartoon characters in a bright 3D video-game wor |
| viral-thumbnail-design | 1 | 541 | `9291818af9cb` | 2026-12-18 19:11 | Design, select, and audit high-converting YouTube thumbnails and packaging — hook and Frame 0 first, then title, then 9:16 Shorts covers and 16:9 long |
| viral-video-analyzer | 2 | 126 | `a51b9cdff6cd` | 2026-12-18 19:11 |  |
| virality-and-algorithm | 4 | 169 | `c5b59185a610` | 2026-12-18 19:11 | The critic role. Reads a finished film against measured patterns from videos above 13M views and can fail a film that the technical gate and the grade |
| virtues-golden-mean | 1 | 43 | `5f1fc3f9b199` | 2026-12-18 19:11 | "الفضائل كوسط بين طرفين (أرسطو، مسكويه، الغزالي)، وجدول فضائل يفهمها طفل ٣-١٠، وإزاي تتعرض الأخلاق كنتيجة بيحس بيها الطفل مش كخطبة. حمّله في كتابة الق |
| voice-and-captions-sync | 1 | 28 | `c39bd27838b9` | 2026-12-18 19:11 | Generate neural voiceover audio with word-boundary timestamps using edge-tts (Egyptian Arabic and English), auto-duck background music, enforce the 1. |
| voice-casting-and-narration | 1 | 54 | `d03cf8a1e712` | 2026-12-18 19:11 | "الصوت: إزاي نختار أصوات مختلفة فعلاً (مش راوي واحد مسطّح)، وإزاي الراوي يحكي للأطفال ٣-١٠، وإزاي نفحص ده بأرقام مش بالذوق بس. حمّله في مرحلة الصوت (G |

## Library-level files

| file | lines | sha256 | last changed |
| --- | --- | --- | --- |
| CHANGELOG.md | 465 | `87fcf34e6278a243e91c1023d2e024db59b09d16276ea2dada50254f20e8a17a` | 2026-12-18 19:11 |
| build_rules.py | 158 | `8331bd15a378db45d5ea13f374f28aeae1e92658ee9663a64922d9cf6a27cafc` | 2026-12-18 19:11 |
| build_manifest.py | 158 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-18 19:11 |
| gate_rules.src.json | 613 | `92338256319159989d7e2b63f4388b501c507858f60e7c978bbfd6a6c0bd8213` | 2026-12-18 19:11 |
| rules.json | 5139 | `4ce565a03278f0ebc832d9236e4012fe2bf607d8ab30551f6323a84cbfd6693e` | 2026-12-18 19:12 |

## Every file, with its hash

| file | lines | bytes | sha256 | last changed |
| --- | --- | --- | --- | --- |
| 2d-documentary/SKILL.md | 156 | 9777 | `288c42e5d91b9c0fcbc50ec8a83867efcd8fb52f7132d8d97eb5eeb6aceb7184` | 2026-12-18 19:11 |
| 2d-documentary/references/beats-and-camera.md | 315 | 19613 | `eebf5cd8eb2432b4faf9b85fcc80b0b60d816f067f9fa26c4a331488adac0b7d` | 2026-12-18 19:11 |
| 2d-documentary/references/render-and-qa.md | 110 | 5572 | `bb813979ff9fafc140523fc8674bc084c03953d527560b34c7a20fd1908962f4` | 2026-12-18 19:11 |
| 2d-documentary/references/script-dna.md | 173 | 9796 | `02a4a9df66790b10d7ca5e0167a4cb519f8f70c49ec27ae64197c346dfd7f772` | 2026-12-18 19:11 |
| 2d-documentary/references/sets-and-characters.md | 128 | 6813 | `164cc59fe570d506d7758719310eb1a9c1cd4debe4dafde4d65784c0509afc64` | 2026-12-18 19:11 |
| 31-file-level-audit-upgrades/SKILL.md | 39 | 3349 | `2cdb5f2c151074d86cfae970328c3cb500534df83a364ced1803a3eb2ee5844e` | 2026-12-18 19:11 |
| 3d-to-ai-pipeline/SKILL.md | 53 | 7500 | `d8f9a0064d8f73cde962e130b51463d6027aa3f1be247bde219fea42a7600561` | 2026-12-18 19:11 |
| CHANGELOG.md | 465 | 42681 | `87fcf34e6278a243e91c1023d2e024db59b09d16276ea2dada50254f20e8a17a` | 2026-12-18 19:11 |
| accessibility-provenance-incremental/SKILL.md | 13 | 851 | `dea38cfa0dbb8989c344cdbccf40c8249b045c591efb9a52ffd6c418547bd03e` | 2026-12-18 19:11 |
| agent-design/SKILL.md | 78 | 4040 | `f5bf1fb86dea0b6ca8c865f8cd8e6bed1b1099d6a777cdcf4b717633dd5b5e31` | 2026-12-18 19:11 |
| agent-storyboard-gate/SKILL.md | 87 | 4561 | `31f5b9f56929728992e4b1e97735bab5adcb18f324561f26ac62f4d313b57533` | 2026-12-18 19:11 |
| animated-story-studio/SKILL.md | 796 | 65645 | `1d2ea08f37c6e90388a36ad4de4b89bd55006929d43e8651f2ac72ef2ab1a6b8` | 2026-12-18 19:11 |
| animated-story-studio/style_refs/style_ref_1.jpg | - | 344693 | `81c15517d4d6ea130b727154196562bbbf887eeab38c794810f6d0900ffecddb` | 2026-12-18 19:11 |
| animated-story-studio/style_refs/style_ref_2.jpg | - | 393172 | `ad68b27cb0dc61548358e4e93b097deb76b5087bbc8939b1bf28a52fd78c4990` | 2026-12-18 19:11 |
| animated-story-studio/style_refs/style_ref_3.jpg | - | 544913 | `7f718fc3b05a0cd5c6f3713fb74df9bd2c27c02e6deda3ebf653b02baececdb3` | 2026-12-18 19:11 |
| anime-dance-route/SKILL.md | 77 | 3810 | `83a4abb255624bb32a28c28928fb5568f3243333f11b9df3422a46887c9da764` | 2026-12-18 19:11 |
| arabic-ai-voice-pronunciation/EXAMPLES.md | 23 | 2204 | `af708df2d9ac959acfea40a6851b6b77d2e4fc7dddaff913a0661c52cdee43b0` | 2026-12-18 19:11 |
| arabic-ai-voice-pronunciation/SKILL.md | 226 | 13864 | `d6f740cccbbfd071d2f610fbc6d485f72fbce9526a5e2782be2fbcf739d760b6` | 2026-12-18 19:11 |
| arabic-video-typography/SKILL.md | 89 | 5743 | `6519284fff28720f931102f4b6c8f60b8d4057f8ec316f3abbe0f3e3f65271de` | 2026-12-18 19:11 |
| art-direction/GAP-STUDY.md | 104 | 6332 | `8dff709da0f097e81a8e51d9b7872f481c2abb726de37c38eb4c7a22ac2060b2` | 2026-12-18 19:11 |
| art-direction/references/proportions.ar.md | 104 | 7387 | `2ec86c2ce03200547b80e6670bdc77903c971a758e2f66431e34da6f148e54fa` | 2026-12-18 19:11 |
| art-direction/references/proportions.json | 590 | 14365 | `cdcf31be6db96d19c9476154175e004d04583d81a22f7db58f88367fedee810d` | 2026-12-18 19:11 |
| art-direction/references/proportions.md | 298 | 18460 | `d7e82929a138cfe6689868d1d24a14a072e3f9a5511125363b8c9c3b667d5b00` | 2026-12-18 19:11 |
| art-direction/references/proportions.svg | 52 | 6437 | `109acc66b022ae6ef9913f40d0f329081a3913fb6528d27be92ebf748d8a0f54` | 2026-12-18 19:11 |
| attention-and-curiosity/SKILL.md | 308 | 26556 | `00d565868b97f2097bb62a1ae3ac172b108e2c825bc7e1de939dd695f769ec1b` | 2026-12-18 19:11 |
| audience-persona-per-video/SKILL.md | 92 | 6040 | `b62341455530e932d1c3400309931d5fa3c2de0f33160f49e62af34493b4c5c6` | 2026-12-18 19:11 |
| audience-persona-per-video/templates/persona-sheet.md | 39 | 1306 | `49364f98ea4d4b8a04c6fda75c53f3f47622f1983993b662d3c208d0b058cb77` | 2026-12-18 19:11 |
| audio-synthesis-foley/SKILL.md | 27 | 2437 | `a84ec97ef75327e680328f0e927b66517c0eef3c14115ae97b14f2b72e4dff09` | 2026-12-18 19:11 |
| auto-reframe/SKILL.md | 47 | 4219 | `90452efef226ec95eab8a63c132499183238256328c358980e5e2c897c75aa90` | 2026-12-18 19:11 |
| beat-sync-editing/SKILL.md | 82 | 4113 | `be6097ecbf40de94aef4263130e6ed617ff8f61493a7962ef1dd18952c0cc9b9` | 2026-12-18 19:11 |
| build_manifest.py | 158 | 6650 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-18 19:11 |
| build_rules.py | 158 | 6945 | `8331bd15a378db45d5ea13f374f28aeae1e92658ee9663a64922d9cf6a27cafc` | 2026-12-18 19:11 |
| camera-angles/SKILL.md | 55 | 6058 | `f292d18562f964c59cfe8aae3473ea33eec4f833099b513f81035108560c66ca` | 2026-12-18 19:11 |
| character-design/SKILL.md | 49 | 5077 | `d3da87efb284735c50455626622e9e611b0d649086f48425453e66716d81a805` | 2026-12-18 19:11 |
| character-design/references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-18 19:11 |
| cinematography/SKILL.md | 77 | 7953 | `1187d33aad64123098adb82586bc7aa728f1b8ca3c00780ac4858f24aaf5b922` | 2026-12-18 19:11 |
| cinematography/evals/evals.json | 24 | 1073 | `f74fa3213e1f18459f54a8d1a47534f5c7ba9d2d9a9008c8fac68c5bab254521` | 2026-12-18 19:11 |
| cinematography/references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-18 19:11 |
| closa-animation-only/SKILL.md | 39 | 2037 | `af475c73dd2928445825b021adb6c0a7ce7e9c5226cb5c9c313cb266a4d05ed6` | 2026-12-18 19:11 |
| closa-layers-character-motion/SKILL.md | 75 | 4486 | `95409e411342719b7fd2f3598404ce56df5badfa2767b60a7e63ce27c0199652` | 2026-12-18 19:11 |
| colour-and-grade/SKILL.md | 70 | 4175 | `b0db2d5dd528dfe6dbe414e8ce107db05e9b1ab0ef82d06d52431eb48d8f517a` | 2026-12-18 19:11 |
| competitor-stack/SKILL.md | 66 | 11146 | `c74a64b97f1e2e6c7d428a560031422d0a3c9a63e570ee0efd8c2bc1ab2f0fa8` | 2026-12-18 19:11 |
| costume-and-wardrobe/SKILL.md | 54 | 3075 | `5f678435e35152c7a6e51f2a858d6b2cbd45fc0338886eb3c8cc4d07e356a36a` | 2026-12-18 19:11 |
| creative-script/SKILL.md | 77 | 7680 | `f6b80a63e07c2febef1cd9962d86b2e5a99c85eee4590e8120af35e9484bac72` | 2026-12-18 19:11 |
| creative-script/evals/evals.json | 25 | 1180 | `8710e52166abd5a54555e6ac3b671d3269016abff6bc56bd371cd5469dd66242` | 2026-12-18 19:11 |
| creative-script/references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-18 19:11 |
| creative-script/references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-18 19:11 |
| creative-script/references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-18 19:11 |
| depth-texture-3d/SKILL.md | 89 | 11298 | `d98dd9dc7323e2777407a50a28532a0e8bcecef04563163865b2d82327847c12` | 2026-12-18 19:11 |
| drawing-and-colour/SKILL.md | 105 | 9905 | `0f0efb67af0ecc80ddb4821df01a70a99108caac5b0fb6f5d4a912e833c7a045` | 2026-12-18 19:11 |
| dub-localize-en-ar/SKILL.md | 75 | 3725 | `efb87f920841de2acf12fd77764886d94e5301e4673956e40cdf204e9ab65ff0` | 2026-12-18 19:11 |
| edit-and-rhythm/SKILL.md | 120 | 12446 | `20660694d2b9ba0686e32f243bd1c380e8ae6c8e39db0e7dffe77fd29e8835db` | 2026-12-18 19:11 |
| edit-and-rhythm/evals/evals.json | 24 | 997 | `c439076d36391ead8885a5c050159711e0b72da0ea8a13cb1ec98a3005a8098d` | 2026-12-18 19:11 |
| edit-and-rhythm/references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-18 19:11 |
| edit-and-rhythm/references/dead-air.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-18 19:11 |
| egyptian-golden-announcer-voice/SKILL.md | 152 | 8546 | `e33fc097f6ca5eae33c55966556a66c42445009a21da2a757ef670c72586900d` | 2026-12-18 19:11 |
| emotional-voice-storytelling/EXAMPLE.md | 19 | 2044 | `947cb7202764df2ac9aafca274a0814feb74e0086114c1b486db0517c896b088` | 2026-12-18 19:11 |
| emotional-voice-storytelling/SKILL.md | 310 | 26465 | `a1d3e760cdd7e3cb0a5be9e636942a6d586a6854510b0aed4f18396a00afab98` | 2026-12-18 19:11 |
| film-style-library-99/CATALOG.md | 149 | 6192 | `1cd384ffaef4c27d771f35ed38e3dd0ba634c1222d772adcc435cca14b543950` | 2026-12-18 19:11 |
| film-style-library-99/SKILL.md | 29 | 3908 | `b15393dcbb7376e7893cf29008afa8ed9e6ccfa235ba7daee907d6edaaa871f2` | 2026-12-18 19:11 |
| fine-arts-character-drawing/SKILL.md | 661 | 40661 | `703b7f3bf2bcfec16381e18e4eecae3cebe06fc1db15211c08e6b588b21c29e8` | 2026-12-18 19:11 |
| flow-automation-guardrails/SKILL.md | 100 | 5558 | `8bc1b184a078528b052d7b67324dd4b1b337cb7a138087688d2ce961802e6177` | 2026-12-18 19:11 |
| frame-layout/SKILL.md | 35 | 5246 | `088ee77f683ba2c6f95095c67cb5a88a4f0e642dea013ac265512e121e7c2463` | 2026-12-18 19:11 |
| gate_rules.src.json | 613 | 31459 | `92338256319159989d7e2b63f4388b501c507858f60e7c978bbfd6a6c0bd8213` | 2026-12-18 19:11 |
| highlight-mining/SKILL.md | 94 | 8812 | `c17aa3b97d712ee2bc1176d15925d304fdba71f11a2238e9976a8ba2148afebc` | 2026-12-18 19:11 |
| hollywood-story-craft/SKILL.md | 59 | 6717 | `2b4d4843dd453e010e0c853b29200e9893b3792d151cd9954bda72316bbf9d52` | 2026-12-18 19:11 |
| kids-colour/SKILL.md | 44 | 5527 | `1062dd2c2d1b0152ec29ffbb31830f85344993a14e2d9ee88df060dcd58d4f56` | 2026-12-18 19:11 |
| kids-story-structure/SKILL.md | 26 | 2066 | `6aca474860bbd59501b3ed5c404a7736acfa6242529c33b4d0c15e43f17a4b13` | 2026-12-18 19:11 |
| legendary-viral-shorts/EXAMPLE.md | 72 | 3935 | `d1b218aab43a16d45737d1aa84231b4c3e4388c83c22b93b5800297978c6cce7` | 2026-12-18 19:11 |
| legendary-viral-shorts/SKILL.md | 312 | 24542 | `5c703467cfae605a59fb53fb0022decc8db8608e1b4737803675aa03569ea71e` | 2026-12-18 19:11 |
| lighting/SKILL.md | 56 | 4905 | `7dd7198cb49574b5b07794c16c156b37fe3d7df9cd1f8d3c1fe488be21d0134d` | 2026-12-18 19:11 |
| marketing-and-distribution/SKILL.md | 40 | 8817 | `84f9be91723ed19f7e01b6354e818dc6943734f94ad3c322c49f34a3ee2ffb39` | 2026-12-18 19:11 |
| masha-engagement-deconstruction/SKILL.md | 57 | 9412 | `b003d005442e7c68bfb3388e63bf636f11110516edf81d08e8425064f0d7345a` | 2026-12-18 19:11 |
| movement-and-animation/SKILL.md | 146 | 14485 | `61b6df094ed0e80d04422f1ea30a99a11dfe9b145dda258bc7c96c366aafc63c` | 2026-12-18 19:11 |
| movement-and-animation/evals/evals.json | 24 | 966 | `bbe248bdbf80effeb3466024437eabcfbd2c15e4053e9cd777ea93f64b8bf3b7` | 2026-12-18 19:11 |
| movement-and-animation/references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-18 19:11 |
| movement-and-animation/references/motion-levers.md | 23 | 1417 | `584e6b07cce74c3016943beb372fb6a2c0ea2093262139b76bab5edb6c360d67` | 2026-12-18 19:11 |
| narration-measured-cuts/SKILL.md | 82 | 4125 | `8a0432542f4269cd5f9682a37976b846e4cb6d1197aeebf4ab7dc17b3d397892` | 2026-12-18 19:11 |
| own-asset-clipper/SKILL.md | 77 | 3971 | `e52b7cdee8dee5648980592a77d0ed12d3fdb31e71d534925d943f077a8aa872` | 2026-12-18 19:11 |
| pairwise-qa-gate/SKILL.md | 77 | 3849 | `38e3ef68108ec55ba2f3fe158685d036ec41b277050703bb932cc4faac0bed7b` | 2026-12-18 19:11 |
| performance-and-emotion/SKILL.md | 57 | 8093 | `774e0fda7bbacb854f28ef2d77c5341e56e0071acb8aa95bae528c8c7f6e258d` | 2026-12-18 19:11 |
| platform-text-safe-zones/SKILL.md | 81 | 5452 | `a3c51a3f8c98ac9926b5302b72decaffdcb073c6fb889d8b5a9406ec07ecd13f` | 2026-12-18 19:11 |
| platform-text-safe-zones/qc_safe_zones.py | 26 | 1311 | `4c1ca8ce1a3efbe8fe792c184aa329112d2cf31b8f37cb9808f3ff97c9dd8d65` | 2026-12-18 19:11 |
| platform-text-safe-zones/templates/safe-zone-master-1080x1920.svg | 1 | 798 | `0be36c41edc7137629814d4223e6263b0c09f63e6c6be52a5983971121497a31` | 2026-12-18 19:11 |
| platform-text-safe-zones/templates/safe-zone-meta-1080x1920.svg | 1 | 793 | `7290d99f3a33896237171129b521802a06a15a04bd512afc3b97cfbecdea4d86` | 2026-12-18 19:11 |
| platform-text-safe-zones/templates/safe-zone-tiktok-1080x1920.svg | 1 | 799 | `93aa4eb5a16891d6c4b73204335ceb6c2fa38f32f5b4eda64c848c9ead92183b` | 2026-12-18 19:11 |
| platform-text-safe-zones/templates/safe-zone-youtube-1080x1920.svg | 1 | 724 | `110216f77db735a194a3ead0b4851c86eec334f164bbf53da1ff8697492afff5` | 2026-12-18 19:11 |
| presentation-opening-video/SKILL.md | 38 | 2980 | `c6c81a2ae53a78b1b09763d9c38a3364b4463429b00e601e9c39d362abd320ac` | 2026-12-18 19:11 |
| product-3d-modeling/SKILL.md | 142 | 8078 | `58f235915b25bf9cb13ccbce63c3f6194e9058003646eb191d93d1368fa0a2de` | 2026-12-18 19:11 |
| production-design/SKILL.md | 52 | 5089 | `c8ac425d66531695800ce54451dd288ed810e48b30beae69c082b64ddd83c5f0` | 2026-12-18 19:11 |
| production-design/references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-18 19:11 |
| qa-gate/SKILL.md | 9 | 744 | `566706b02d4782d6a7616c789549146339e55c4abda82bdfdb9b996e938b801e` | 2026-12-18 19:11 |
| qa-gate/check.py | 60 | 2736 | `e8f41e27ab4670d2b9e40d6be82c252d6f38a1e432f78daef2dfe37826fd4d6b` | 2026-12-18 19:11 |
| qa-gate/evals/evals.json | 24 | 890 | `d92e38027c42b4329e77b7b2db85b956605205a233b1dee2ec0df2ac82b90145` | 2026-12-18 19:11 |
| qa-gate/references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-18 19:11 |
| quran-and-hadith/SKILL.md | 69 | 6164 | `e2f4b497cd8ce5c97c6e634e77dd95816afe6c06a2a6b8888721b104ab0dec73` | 2026-12-18 19:11 |
| references/README.md | 35 | 2308 | `ba4aea1b8bb1d1476717b1aa0f0321227ae34a9238714c785bdca65d1aae0f40` | 2026-12-18 19:11 |
| render-pipeline/SKILL.md | 94 | 4229 | `da0db949324aa871fdea6f29385424b88e0c5f0574743883f71bcccb4ce3c30c` | 2026-12-18 19:11 |
| retention-by-action/SKILL.md | 78 | 4197 | `19a61399a86c95ae0b87b08a62cd472a44e8b95433f21c03841ccec8bc9d126b` | 2026-12-18 19:11 |
| roblox-story-system/SKILL.md | 85 | 12205 | `c54b24bed35ea8c6dc2df195aaedacbe5fe3af5b4d7927bbf1c9b02bb4ddfbeb` | 2026-12-18 19:11 |
| rules.json | 5139 | 242695 | `4ce565a03278f0ebc832d9236e4012fe2bf607d8ab30551f6323a84cbfd6693e` | 2026-12-18 19:12 |
| safety-and-ethics/SKILL.md | 32 | 2560 | `ef0e7c77cb9c0a631cbe81d9f32a77178936f34d5bd1731b621464a0bcb68f0a` | 2026-12-18 19:11 |
| scene-description/SKILL.md | 85 | 6938 | `b7df3fb36256584e4cb80b9b78aec67d0a7f6cf27c5255f9501048c0f026e190` | 2026-12-18 19:11 |
| search-demand/SKILL.md | 161 | 14274 | `e951e8e8771a19504b612dd93927131f9fd18be2dcda20b9cc25c8a2c3371752` | 2026-12-18 19:11 |
| search-demand/pull_search_demand.py | 405 | 17209 | `ae31369ebd8544599ffae3b17669d150667baa82c872526cae224ca5cace8978` | 2026-12-18 19:11 |
| shared-video-craft/SKILL.md | 16 | 1286 | `9bb3b5ad416c78842cebdc1df09b2ebb25ee32ced50b459ee1eff699ce87e983` | 2026-12-18 19:11 |
| shorts-playbook/SKILL.md | 77 | 14077 | `5bb272ef8c4ff07503897ea1c7d9dffa6ab2c8d319b14464b92280aeaa8be7cc` | 2026-12-18 19:11 |
| shorts-stuck-diagnosis/SKILL.md | 133 | 8242 | `d2f34530653e8b746be718df33cee234d38726f8fbdc98829795279b39d6a506` | 2026-12-18 19:11 |
| sound-and-music/SKILL.md | 74 | 6778 | `4f85173ffe73701bc8266abfe6b8123e9ac2e21b9b25bb2ac3e70d954973c804` | 2026-12-18 19:11 |
| sound-and-music/evals/evals.json | 24 | 1002 | `79e1fb1def6d73fc49eeae0244414f7725265439329533146ec74287e53c866e` | 2026-12-18 19:11 |
| sound-and-music/references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-18 19:11 |
| story-and-hook/SKILL.md | 207 | 52973 | `4b76202f075701ecc60d5133ff9208bb30ee2259258416a6a2dd8959e20f02fd` | 2026-12-18 19:11 |
| story-and-hook/evals/evals.json | 24 | 1028 | `52d8367dca855e70a06e538936b145656ccf2b2cdcd1a0033478ec65fd9d0585` | 2026-12-18 19:11 |
| story-and-hook/references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-18 19:11 |
| story-and-hook/references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-18 19:11 |
| studio-standard/SKILL.md | 124 | 22435 | `d1928a37ac0cb9e5d0a04ba22db1d7d3187fa3dc65eff87bbf1340c397f6f02d` | 2026-12-18 19:11 |
| studio-standard/evals/evals.json | 24 | 1151 | `34f908a0f877ecf79f3ad88111ea639bcdfffaa86c346c2e3a41e47387135785` | 2026-12-18 19:11 |
| studio-standard/references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-18 19:11 |
| studio-standard/references/evidence-tags.md | 57 | 3837 | `ca0a8fbf87efe27ae1882907c979c6cefb93ca1a51e31310beb8d86b7f935d5c` | 2026-12-18 19:11 |
| studio-standard/references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-18 19:11 |
| success-factors/SKILL.md | 165 | 11798 | `e456583975d95f6cbea11a13339c369ad532313b0462075426fa1101fb6de817` | 2026-12-18 19:11 |
| success-factors/evals/evals.json | 24 | 961 | `da1774bf55493f38c744f172e66253817daf457a9abc575e97d4a7bd9f965e6e` | 2026-12-18 19:11 |
| success-factors/references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-18 19:11 |
| symptom-cause-fix-diagnostics/SKILL.md | 242 | 11481 | `dd01960302b96121b7fbab8d114e69d98861b5d95055e84c7deb23e7d803b945` | 2026-12-18 19:11 |
| titan-business-growth/SKILL.md | 177 | 13733 | `689604fc43cb44c3f2639ac634b60a42457ab85eeb5b702b60d5ab9f14e7d822` | 2026-12-18 19:11 |
| titan-business-growth/briefs/shorts-studio.brief.json | 325 | 16295 | `14a4b916cede2298520c9714d424affb79093abcf5705ea051ea625f6329490b` | 2026-12-18 19:11 |
| titan-business-growth/film_handoff.py | 101 | 4616 | `b019e8a8c4ef08e4bcb143e0c9c7b6c38f2fdc5f11b099436a6df63a5781122c` | 2026-12-18 19:11 |
| titan-business-growth/generate.py | 614 | 27702 | `f22e67e9bcd049900ca470b8c5e4def4ea2ab8503c1933514d530f7fec59b91c` | 2026-12-18 19:11 |
| titan-business-growth/references/attention-and-content.md | 98 | 5946 | `7736bf96db8741ec710a06ee9fe21722d0b9c6e552b900062acb4128c51dd5d7` | 2026-12-18 19:11 |
| titan-business-growth/references/hooks-and-angles.md | 84 | 5232 | `8286608a0bc9920081d5a483cf8bf50538c0cd784b88ae00a51003f0094e8b3a` | 2026-12-18 19:11 |
| titan-business-growth/references/landing-page-copy.md | 81 | 4984 | `86c5e88c6cf2d22c72c2e71f2d0d5e895c6326f14bcfb7340dc81865ffeccc44` | 2026-12-18 19:11 |
| titan-business-growth/references/market-and-competitor-audit.md | 123 | 6167 | `9b0d45be6854914c95249f6c24e0250b0af4457d21eaff7a7822dc6d5f353611` | 2026-12-18 19:11 |
| titan-business-growth/references/objection-handling.md | 71 | 4942 | `c45aafd7ac415e53fedbe61dbbd9bf2a1dfb8a3db9ff6d933beb628c6bf0cad7` | 2026-12-18 19:11 |
| titan-business-growth/references/offer-construction.md | 112 | 6725 | `a0489f257b48d9dc138d960b5f6da365db469a4adf1052927252263bb3ca5ee0` | 2026-12-18 19:11 |
| titan-business-growth/references/output-format.md | 127 | 6303 | `ee6889d50b9c4ddcbde174514d46768d7a7adf3ea9086260dcf179f1ea254cb6` | 2026-12-18 19:11 |
| titan-business-growth/references/pricing-and-guarantees.md | 94 | 6315 | `4fa525b88a78c07040130728fb94574b47b37f24903ba682f5b74d275c85729c` | 2026-12-18 19:11 |
| trend-idea-mining/SKILL.md | 74 | 5993 | `1c546e2913c003d7b7d2e9be496a06e469f49d8c02fdc22aa87d88a51b12b335` | 2026-12-18 19:11 |
| video-deconstruction/SKILL.md | 262 | 16126 | `b5c97491c075525162b6da6d4d510eabe49efc1ad020aa902a7ce023ad53a5e8` | 2026-12-18 19:11 |
| viral-probability-gate/SKILL.md | 396 | 27213 | `a0125765cf768cacdb716b0ca47490574fdbff4ccb2f0331066154a6f1dfd882` | 2026-12-18 19:11 |
| viral-probability-gate/scripts/measure_video.py | 114 | 6003 | `2bc75b391c6bc52f35817c6521afe906f4fc68464de6ad5aca5e6262b4f86bc1` | 2026-12-18 19:11 |
| viral-stickman-shorts/SKILL.md | 466 | 45379 | `54d01b72469dda832fd8d742daed21ba97e4aa6a88fe8571c7ca4242cd579eb7` | 2026-12-18 19:11 |
| viral-thumbnail-design/SKILL.md | 541 | 32162 | `9291818af9cb962badfa208fb77ab72944dbdf7b8b2eb1562621b5973b84e717` | 2026-12-18 19:11 |
| viral-video-analyzer/SKILL.md | 34 | 1557 | `a51b9cdff6cd3bf3a0bf88217e5a22df68f283f1479e5405d977b6d517ea3a4c` | 2026-12-18 19:11 |
| viral-video-analyzer/analyze.py | 92 | 3988 | `5a8926cfbcfbce5e0304005266316a3eafe20fe3febb002f5a789d8da21fb512` | 2026-12-18 19:11 |
| virality-and-algorithm/SKILL.md | 57 | 10371 | `c5b59185a61052fcf609ee2e57c5b701005aea2692be46691e46ffe43dee8dbe` | 2026-12-18 19:11 |
| virality-and-algorithm/evals/evals.json | 24 | 962 | `539be666c9e41384a3561f810d9affe0df396263761b226d667a9618fb25a147` | 2026-12-18 19:11 |
| virality-and-algorithm/references/shorts-algorithm-2026-12.md | 53 | 3311 | `d437ae19bf9487b36b391e48ca037383b745a6030456fdd0400aa542b46adccc` | 2026-12-18 19:11 |
| virality-and-algorithm/references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-18 19:11 |
| virtues-golden-mean/SKILL.md | 43 | 6045 | `5f1fc3f9b1994e44175cfa12babd8a7e54bbaa90988c2d38395942a4665728f6` | 2026-12-18 19:11 |
| voice-and-captions-sync/SKILL.md | 28 | 2738 | `c39bd27838b93d435972b67645d02c0e06a0cae486b92dc17fdca728803cea46` | 2026-12-18 19:11 |
| voice-casting-and-narration/SKILL.md | 54 | 5024 | `d03cf8a1e712155abd9479b92c55fc073d54848bb8969bdceec81bc0360e9bd6` | 2026-12-18 19:11 |

## Verify

```
cd skills && python3 build_manifest.py --check
```

`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.
