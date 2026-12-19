# Skills library - one library, one standard

Version: 1.1.12
Changelog: `skills/CHANGELOG.md`

Path: `skills/<name>/SKILL.md`, relative to the repository root. This is the only copy of the skills.
Every lesson inside carries its source video id and view count. A rule with no source is not a rule.

Manifest generated 2026-12-19 19:14 in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.

**Library digest: `49c14b0223cd49781b13d62d3114ec2f268b919427dd0d9018b5a7fe5eca82d5`**

Digest = sha256 over the sorted `<path> <sha256>` lines of the 186 files below. It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.

Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.

## Skills (92)

| skill | files | lines | skill sha256 | last changed | what it covers |
| --- | --- | --- | --- | --- | --- |
| 2d-documentary | 5 | 912 | `1c5750858b23` | 2026-12-19 15:44 | Make a 16:9 stick-figure documentary video in code, start to finish: researched title ideas, length, script, voice-over sync, character sheets, visual |
| 31-file-level-audit-upgrades | 1 | 69 | `80fc305ffb49` | 2026-12-19 15:44 | Upgrades from file-level audit of 713 video-skill repos (42,038 skill/pipeline/QC files read) — texture/lighting, sound mix/master, acting, approval + |
| 3d-to-ai-pipeline | 1 | 83 | `3717f5a1335f` | 2026-12-19 15:44 | "خطوة الـ 3D-to-AI زي ما Reallusion AI Studio بتعملها: تثبيت الشخصية والوضعية والكاميرا والإضاءة في 3D أولاً، بعدين توليد موجّه بالـ block-out. مع تشي |
| accessibility-provenance-incremental | 1 | 43 | `9f237f14344e` | 2026-12-19 15:44 |  |
| agent-design | 1 | 108 | `5af6f8602e57` | 2026-12-19 15:44 | Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between st |
| agent-storyboard-gate | 1 | 117 | `0a67ff0bfe30` | 2026-12-19 15:44 | Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per |
| animated-story-studio | 4 | 826 | `215c5679d810` | 2026-12-19 15:44 | "Money Degree Animated Story Studio: makes viral flat cel caricature cartoon true-story Shorts in one Claude chat with Higgsfield only (Nano Banana 3  |
| anime-dance-route | 1 | 107 | `2a714dd4572d` | 2026-12-19 15:44 | Anime dance Shorts production route - original character sheet lock, greenscreen/transparent dance generation or code-built beat stage, beat-grid chor |
| arabic-ai-voice-pronunciation | 2 | 313 | `e05e3ddaa58f` | 2026-12-19 19:13 | Make Arabic AI voice (Egyptian dialect first, MSA when chosen) pronounce correctly and naturally — selective tashkeel, dialect-as-spoken spelling, num |
| arabic-video-typography | 1 | 119 | `a25114b58e2c` | 2026-12-19 15:44 | Arabic on-screen text for video done right — full-glyph fonts, RTL shaping, caption size/safe zones, disclaimer placement, glyph-box QC. Use for any A |
| art-direction | 5 | 1148 | `-` | 2026-12-19 15:44 |  |
| attention-and-curiosity | 1 | 338 | `1baaa41644f5` | 2026-12-19 15:44 | Why a stranger stops, stays, and finishes a stickman Short: the science of curiosity (information gap), attention mechanics, Frame 0 / first-1.5s hook |
| audience-persona-per-video | 2 | 161 | `ca7f17be9819` | 2026-12-19 15:44 | One audience persona sheet per video/ad BEFORE scripting — who exactly, generation, dialect/language that works with them, pain/desire/objections, wor |
| audio-synthesis-foley | 1 | 57 | `f19b46d571d9` | 2026-12-19 15:44 | Procedurally synthesize 100% original music beds (pop-funk, synthwave, tense pulse) and material foley (wood creaks, heavy thuds, lightbulb dings, whe |
| auto-reframe | 1 | 77 | `8c2aec1e08af` | 2026-12-19 15:44 | Reframe real footage to 9:16 by tracking the largest face with a smoothed window. Real footage only — code-rendered films are already 9:16 and never p |
| background-art | 2 | 93 | `9e126ebe3559` | 2026-12-19 19:13 | Background Art — الخلفية (owner order 2026-12-19, classroom reference). Environment design that tells the story — perspective walls/floor, story props |
| background-motion | 2 | 85 | `6d9d0386c14c` | 2026-12-19 19:13 | Background Motion — حركة حاجات الخلفية (owner order 2026-12-19: clock, fan, flags, paper plane). Ambient life loops with numeric timing/easing/loop ru |
| beat-sync-editing | 1 | 112 | `0cbe59e89b2d` | 2026-12-19 15:44 | Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spo |
| bounded-hill-climbing | 1 | 295 | `b1adf2cbdc7c` | 2026-12-19 15:44 | Bounded candidate tournaments and measured refinement at every meaningful stage and on the final whole artifact. Use for design, video, ads, presentat |
| camera-angles | 1 | 85 | `d9f6a0b92734` | 2026-12-19 15:44 | Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a |
| character-design | 2 | 133 | `5923c1417899` | 2026-12-19 15:44 | Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it befor |
| character-rigging | 4 | 400 | `c54163d6bc19` | 2026-12-19 19:13 | Comprehensive 2D character rigging (owner order 2026-12-19 "جمع منهم كلهم سكيل ريج شاملة") — stickman skeleton underneath + illustrated character skin |
| cinematography | 3 | 174 | `d715c876565c` | 2026-12-19 15:44 | Decide where the camera stands, what it sees and how it moves, for every shot of a 2D or code-rendered film. Load it when writing a shot list or when  |
| closa-animation-only | 1 | 69 | `7e4508d51cba` | 2026-12-19 15:44 |  |
| closa-layers-character-motion | 1 | 105 | `3abb85d8f92f` | 2026-12-19 15:44 |  |
| colour-and-grade | 1 | 100 | `3fcc46ddc049` | 2026-12-19 15:44 | Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks mud |
| competitor-stack | 1 | 96 | `9ec171f397aa` | 2026-12-19 15:44 | The best-of stack from the heavily starred GitHub repos (verified 2026-12-11) — what to adopt, adapt, and reject — and how each piece plugs into this  |
| costume-and-wardrobe | 1 | 84 | `5b5355465d5e` | 2026-12-19 15:44 | Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters,  |
| creative-script | 5 | 259 | `693ddeee3e19` | 2026-12-19 15:44 | Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same t |
| depth-texture-3d | 1 | 119 | `3f188c2aecb9` | 2026-12-19 15:44 | Make a code-drawn frame read as deep, textured 3D instead of flat vector art. Load it when a frame looks flat, when the background is one gradient, wh |
| drawing-and-colour | 1 | 135 | `35d5782b4f4a` | 2026-12-19 15:44 | Draw the frame itself, before any grade: the layer stack, the single ground band, the cast's colour budget, the staging sizes that survive a muted pho |
| dub-localize-en-ar | 1 | 105 | `d07f55eaa81c` | 2026-12-19 15:44 | EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, s |
| edit-and-rhythm | 4 | 280 | `0358e71da703` | 2026-12-19 15:44 | Assemble the cut: where cuts land, how long shots hold, what transitions mean, and how the film breathes. Load it when joining shots, when a film feel |
| egyptian-golden-announcer-voice | 1 | 216 | `f0ece4d30701` | 2026-12-19 19:13 | Egyptian TV/ad golden announcer voice for ads, promos, explainers and brand films — deep resonant male authority without shouting, Cairo dialect as sp |
| element-distribution | 2 | 77 | `8b2c295fb4ef` | 2026-12-19 19:13 | Element Distribution / Spatial Layout — توزيع العناصر (owner order 2026-12-19, exam-classroom critique). Every element placed where it belongs in the  |
| emotional-voice-storytelling | 2 | 393 | `a29a2c9bdcbd` | 2026-12-19 19:13 | Emotional voice storytelling (user order 2026-12-14): the voice reacts with feeling while telling the story — tips from the best 20 storytellers and b |
| explainer-motion-graphics | 5 | 487 | `4a0c1cf9abd0` | 2026-12-19 19:13 | Explainer + motion-graphics adapter (owner order 2026-12-19) — merges the storytelling-explainer-video pipeline (problem story, bright colour, layered |
| faces-expressions | 2 | 111 | `4816c08afbb1` | 2026-12-19 19:13 | Faces & Expressions — الوشوش (owner order 2026-12-19, classroom reference + Kafka proof critique). Two systems: black round-head stickman face (white  |
| film-style-library-99 | 2 | 208 | `07986666fc8d` | 2026-12-19 15:44 | Pick one of 99 code-made film styles (15 categories, indexed from Lemo-Opuscar) at film-plan / ad-directing stage, then direct it with our hook, finge |
| fine-arts-character-drawing | 1 | 691 | `8b3119f26a47` | 2026-12-19 15:44 | رسم شخصيات بمستوى فنون جميلة — Fine Arts Character Drawing. Construction/anatomy, appeal, light/color, character sheets, AI-art production route, beau |
| flow-automation-guardrails | 1 | 130 | `3140e819f596` | 2026-12-19 15:44 | Guardrails for automating Google Flow (Veo/Omni/Nano Banana) generation from an agent - ToS and credit audit before any automation, account/credit led |
| frame-layout | 1 | 65 | `57e130b23f60` | 2026-12-19 15:44 | Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a  |
| highlight-mining | 1 | 124 | `8ee9274d3f8b` | 2026-12-19 15:44 | Mine a long-form video for Shorts candidates. Transcribe it, classify its content type, rank highlights through an eight-signal virality framework, de |
| hollywood-story-craft | 1 | 89 | `9943254c9fdc` | 2026-12-19 15:44 | "إزاي استوديوهات هوليوود (بيكسار/ديزني) بتبني فيلم أنيميشن: القصة الأول، البساطة، الجاذبية (appeal)، رغبة الشخصية وعيبها، الـ story reel والـ Braintru |
| incomplete-list-open-loop | 1 | 51 | `559c02ed8822` | 2026-12-19 15:44 | Empty-table/list retention pattern — show an incomplete titled table, checklist, scale, or evidence board in Frame 0 and fill its rows one by one so v |
| kids-colour | 1 | 74 | `67e10cd80867` | 2026-12-19 15:44 | "الألوان والتباين اللي الأطفال ٣-٦ و٦-١٠ بيستجيبوا ليه فعلاً، وإيه اللي بيتعبهم أو بيلخبطهم، وقواعد إمكانية الوصول. مبني على دراسات مسمّاة + WCAG. حمّ |
| kids-story-structure | 1 | 56 | `9a8e1eca0087` | 2026-12-19 15:44 | "بنية الحلقة القصيرة للأطفال ٣-١٠: الخطاف، الأمان، السؤال والسكتة، المنعطف القصير، الهبوط الهادي. حمّله مع hollywood-story-craft." |
| legendary-viral-shorts | 2 | 414 | `95649ad0b50c` | 2026-12-19 15:44 | The ads-legendary merger (user order 2026-12-14): all 20 legendary advertising sub-skills distilled into the stickman Shorts pipeline so every film is |
| lighting | 1 | 86 | `1b83e053a6bd` | 2026-12-19 15:44 | Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subj |
| marketing-and-distribution | 1 | 70 | `136127dfd5e3` | 2026-12-19 15:44 | Title, thumbnail frame, description, hashtags, channel handle and posting packaging for a short. Load it after the film is cut and before anything is  |
| masha-engagement-deconstruction | 1 | 87 | `224996ea1d98` | 2026-12-19 15:44 | "تشريح ماشا والدب: ليه الطفل بيتعلّق بيها، وميكانيكا الانتباه اللي فيها (العلاقة، الإيقاع الكوميدي، شبه الصمت، الصوت، شكل الحلقة، التكرار، التصاعد)، و |
| montage-editing | 5 | 398 | `2482c425293b` | 2026-12-19 19:13 | Montage / video editing mastery — story-first edit decision list, Murch Rule of Six, Eisenstein montage types, cut on action, J/L cuts, match/eyeline/ |
| movement-and-animation | 4 | 256 | `78178572e693` | 2026-12-19 15:44 | Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy |
| narration-measured-cuts | 1 | 112 | `e3aa63535b06` | 2026-12-19 15:44 | Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repea |
| own-asset-clipper | 1 | 107 | `6a47a2b4877f` | 2026-12-19 15:44 | Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word  |
| pairwise-qa-gate | 1 | 107 | `9c400882e10f` | 2026-12-19 15:44 | Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent  |
| performance-and-emotion | 1 | 87 | `5348b6b7d959` | 2026-12-19 15:44 | "التمثيل والإيموشن في الأنيميشن: إزاي الشخصية تحس من غير حوار (الوش، العين، الحواجب، خط الجسم، الوضعية، التوقيت والثبات، التوقع والمتابعة، الجاذبية).  |
| pixar-grade-motion-craft | 1 | 130 | `c5a7d66e25b1` | 2026-12-19 19:13 | Disney/Pixar-grade drawing + excellent motion graphics for stickman films — measured style bible (5 HEX colours, line, shadow, head ratio, set density |
| platform-text-safe-zones | 6 | 141 | `7a865aa05f95` | 2026-12-19 15:44 | Where on-screen text, captions, hooks, disclaimers, logos and CTAs may sit on 9:16 video per platform (TikTok, YouTube Shorts, Facebook/Instagram Reel |
| presentation-opening-video | 1 | 68 | `5397f59b1dc5` | 2026-12-19 15:44 |  |
| product-3d-modeling | 1 | 172 | `4ec45ea98894` | 2026-12-19 15:44 | Enterprise 3D product modeling for supplement packaging and rotationally symmetric products: measurement-first, engine selection (CAD lathe vs TRELLIS |
| production-design | 2 | 127 | `799c90e5accd` | 2026-12-19 15:44 | Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and |
| qa-gate | 4 | 154 | `5e26770dc668` | 2026-12-19 15:44 | The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encod |
| quran-and-hadith | 1 | 99 | `dd32c4ea6674` | 2026-12-19 15:44 | "خطوة إلزامية في أي إنتاج فيه آية أو حديث: الآية بتتسمع بصوت الشيخ مشاري راشد العفاسي (مش بصوت الراوي)، والملف بيتحقق منه، والنص بيتعرض على الشاشة، وا |
| references | 1 | 50 | `-` | 2026-12-19 15:44 |  |
| render-pipeline | 1 | 124 | `88ddd54efe05` | 2026-12-19 15:44 | Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing  |
| retention-by-action | 1 | 108 | `33d04925f88c` | 2026-12-19 15:44 | Retention-by-action viral system studied from Loa Vert @artgrowthclub (2026-12-16): an unresolved visible task carries attention while the idea is del |
| roblox-story-system | 1 | 115 | `4a081921b476` | 2026-12-19 15:44 | Premium faceless Roblox-style 3D animated story Shorts channel + video system (user-supplied 2026-12-17). Channel branding steps (name/handle/descript |
| safety-and-ethics | 1 | 62 | `d5733f949118` | 2026-12-19 15:44 | "الأمان النفسي والتصميم الأخلاقي: مفيش تخويف، مفيش إدمان مقصود، حدود المشاهدة، وخصوصية الطفل. حمّله من الـ brief لحد النشر." |
| scene-composition | 2 | 94 | `b8573369ac70` | 2026-12-19 19:13 | Scene Composition — السين (owner order 2026-12-19, classroom reference). Shot staging with foreground/midground/background depth, rule-of-thirds and l |
| scene-description | 1 | 115 | `da9d142ec268` | 2026-12-19 15:44 | The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the  |
| search-demand | 2 | 596 | `3834656ad3b5` | 2026-12-19 15:44 | Choose the film's subject from what people in Egypt actually type into YouTube and Google, and choose the phrase the title leads with, from one dated  |
| shared-video-craft | 1 | 46 | `4bafd1023357` | 2026-12-19 15:44 |  |
| shorts-playbook | 1 | 107 | `55f08726acef` | 2026-12-19 15:44 | The six Shorts modules as one connected assembly line — algorithm gate, hook formula, pacing, engagement, titles/thumbnails, upload strategy — and how |
| shorts-stuck-diagnosis | 1 | 163 | `90dec33b5b4b` | 2026-12-19 15:44 | Diagnose YouTube Shorts stuck at ~1K / low views by metrics, not superstition. Seed-audience waves, VVSA (viewed vs swiped away / stayed to watch), re |
| sound-and-music | 3 | 188 | `62fd4a36951b` | 2026-12-19 15:44 | Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when  |
| sound-library-sfx | 8 | 1878 | `58f62083d59e` | 2026-12-19 19:13 | مكتبة أصوات شاملة — fetch/select/synthesise ANY sound (footsteps خطوات, clock ticks دقة ساعة, whoosh, paper, printer, conveyor, stamp, SMS, ambience,  |
| story-and-hook | 4 | 347 | `56605f9c8df3` | 2026-12-19 15:44 | Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before  |
| studio-standard | 5 | 307 | `b7513778c04b` | 2026-12-19 15:44 | The house bar for every video this studio makes, for any topic, length or channel. Load it first, before any other studio skill. It holds the clarity  |
| success-factors | 3 | 262 | `c3fe7bca6b62` | 2026-12-19 15:44 | The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again befor |
| symptom-cause-fix-diagnostics | 1 | 272 | `b76096470fd6` | 2026-12-19 15:44 | Symptom-to-cause-to-fix diagnostics for every video, developed 2026-12-16 from the user's "Idiot proof content strategy" board. Mandatory before publi |
| titan-business-growth | 12 | 2037 | `2ffb53b5d1ca` | 2026-12-19 15:44 | Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architec |
| trend-idea-mining | 1 | 104 | `c096ba4dfb7f` | 2026-12-19 15:44 |  |
| video-deconstruction | 1 | 292 | `2e58360b3f8c` | 2026-12-19 15:44 | Analyze any uploaded reference video frame-by-frame and extract its complete story architecture, filmmaking telemetry, and two ready-to-execute reprod |
| viral-probability-gate | 2 | 540 | `45cd661834b4` | 2026-12-19 15:44 | Pre-publish viral probability gate with precise timing/camera/edit measurement. Scores every Short/ad BEFORE upload (hook, VVSA proxy, retention desig |
| viral-stickman-shorts | 1 | 496 | `3a4fb620e484` | 2026-12-19 15:44 | Money Degree Viral Stickman Shorts. A content machine for viral "why/how" stickman Shorts (hand-drawn cartoon characters in a bright 3D video-game wor |
| viral-thumbnail-design | 1 | 571 | `ef66cdc67351` | 2026-12-19 15:44 | Design, select, and audit high-converting YouTube thumbnails and packaging — hook and Frame 0 first, then title, then 9:16 Shorts covers and 16:9 long |
| viral-video-analyzer | 2 | 156 | `f8e3e7fa0c6d` | 2026-12-19 15:44 |  |
| virality-and-algorithm | 4 | 199 | `c275632d842c` | 2026-12-19 15:44 | The critic role. Reads a finished film against measured patterns from videos above 13M views and can fail a film that the technical gate and the grade |
| virtues-golden-mean | 1 | 73 | `d9891b0a8977` | 2026-12-19 15:44 | "الفضائل كوسط بين طرفين (أرسطو، مسكويه، الغزالي)، وجدول فضائل يفهمها طفل ٣-١٠، وإزاي تتعرض الأخلاق كنتيجة بيحس بيها الطفل مش كخطبة. حمّله في كتابة الق |
| voice-and-captions-sync | 1 | 58 | `10b9efef3567` | 2026-12-19 15:44 | Generate neural voiceover audio with word-boundary timestamps using edge-tts (Egyptian Arabic and English), auto-duck background music, enforce the 1. |
| voice-casting-and-narration | 1 | 84 | `284a3bfb0051` | 2026-12-19 15:44 | "الصوت: إزاي نختار أصوات مختلفة فعلاً (مش راوي واحد مسطّح)، وإزاي الراوي يحكي للأطفال ٣-١٠، وإزاي نفحص ده بأرقام مش بالذوق بس. حمّله في مرحلة الصوت (G |

## Library-level files

| file | lines | sha256 | last changed |
| --- | --- | --- | --- |
| CHANGELOG.md | 470 | `0b8f174f43fbc9dd218064dc20ea633a5b02cf114053ec62a6e04c170f35b857` | 2026-12-19 15:44 |
| build_rules.py | 158 | `8331bd15a378db45d5ea13f374f28aeae1e92658ee9663a64922d9cf6a27cafc` | 2026-12-19 15:44 |
| build_manifest.py | 158 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-19 15:44 |
| gate_rules.src.json | 613 | `92338256319159989d7e2b63f4388b501c507858f60e7c978bbfd6a6c0bd8213` | 2026-12-19 15:44 |
| rules.json | 5295 | `ff71fe79be7075a3cfa4bd2572e88966332a535e4de652d5635b13d69b84139f` | 2026-12-19 19:14 |

## Every file, with its hash

| file | lines | bytes | sha256 | last changed |
| --- | --- | --- | --- | --- |
| 2d-documentary/SKILL.md | 186 | 13027 | `1c5750858b233bbbc9d83ff6ac423560f865a3e2fc9ac56b98e8d116346f949b` | 2026-12-19 15:44 |
| 2d-documentary/references/beats-and-camera.md | 315 | 19613 | `eebf5cd8eb2432b4faf9b85fcc80b0b60d816f067f9fa26c4a331488adac0b7d` | 2026-12-19 15:44 |
| 2d-documentary/references/render-and-qa.md | 110 | 5572 | `bb813979ff9fafc140523fc8674bc084c03953d527560b34c7a20fd1908962f4` | 2026-12-19 15:44 |
| 2d-documentary/references/script-dna.md | 173 | 9796 | `02a4a9df66790b10d7ca5e0167a4cb519f8f70c49ec27ae64197c346dfd7f772` | 2026-12-19 15:44 |
| 2d-documentary/references/sets-and-characters.md | 128 | 6813 | `164cc59fe570d506d7758719310eb1a9c1cd4debe4dafde4d65784c0509afc64` | 2026-12-19 15:44 |
| 31-file-level-audit-upgrades/SKILL.md | 69 | 6654 | `80fc305ffb4929099fc2d6369f3392a0e24fe7452a50578363039650f5efc6be` | 2026-12-19 15:44 |
| 3d-to-ai-pipeline/SKILL.md | 83 | 10958 | `3717f5a1335fce07dd4f9e8f081abe30f3d4a17a266d35bf731d501c1e676254` | 2026-12-19 15:44 |
| CHANGELOG.md | 470 | 43108 | `0b8f174f43fbc9dd218064dc20ea633a5b02cf114053ec62a6e04c170f35b857` | 2026-12-19 15:44 |
| accessibility-provenance-incremental/SKILL.md | 43 | 4038 | `9f237f14344e75b7507a8f14cc644db65e6aa4d63322c47d4c32fcc90b02f9aa` | 2026-12-19 15:44 |
| agent-design/SKILL.md | 108 | 7353 | `5af6f8602e57f90fbf46a0231536c959bfc75cbf5a51a4adf552738b212d79f0` | 2026-12-19 15:44 |
| agent-storyboard-gate/SKILL.md | 117 | 7879 | `0a67ff0bfe30c1340fa5387b29e427b1d11d77a1a9c1af2be481b9480467e0cd` | 2026-12-19 15:44 |
| animated-story-studio/SKILL.md | 826 | 68903 | `215c5679d81030022a5640b114e5df73938df1987151d902b822e036fb135eca` | 2026-12-19 15:44 |
| animated-story-studio/style_refs/style_ref_1.jpg | - | 344693 | `81c15517d4d6ea130b727154196562bbbf887eeab38c794810f6d0900ffecddb` | 2026-12-19 15:44 |
| animated-story-studio/style_refs/style_ref_2.jpg | - | 393172 | `ad68b27cb0dc61548358e4e93b097deb76b5087bbc8939b1bf28a52fd78c4990` | 2026-12-19 15:44 |
| animated-story-studio/style_refs/style_ref_3.jpg | - | 544913 | `7f718fc3b05a0cd5c6f3713fb74df9bd2c27c02e6deda3ebf653b02baececdb3` | 2026-12-19 15:44 |
| anime-dance-route/SKILL.md | 107 | 7124 | `2a714dd4572d29496f7d419164c711a9e799b6dcfd1312192585fb83117e6f89` | 2026-12-19 15:44 |
| arabic-ai-voice-pronunciation/EXAMPLES.md | 23 | 2204 | `af708df2d9ac959acfea40a6851b6b77d2e4fc7dddaff913a0661c52cdee43b0` | 2026-12-19 15:44 |
| arabic-ai-voice-pronunciation/SKILL.md | 290 | 19481 | `e05e3ddaa58f6ca84358f60a6055967cf34cb8f33685c2080d5757c2f8099245` | 2026-12-19 19:13 |
| arabic-video-typography/SKILL.md | 119 | 9044 | `a25114b58e2cf0c6903cd11400d82159f76263740f9b73f495d7f86645c81b86` | 2026-12-19 15:44 |
| art-direction/GAP-STUDY.md | 104 | 6332 | `8dff709da0f097e81a8e51d9b7872f481c2abb726de37c38eb4c7a22ac2060b2` | 2026-12-19 15:44 |
| art-direction/references/proportions.ar.md | 104 | 7387 | `2ec86c2ce03200547b80e6670bdc77903c971a758e2f66431e34da6f148e54fa` | 2026-12-19 15:44 |
| art-direction/references/proportions.json | 590 | 14365 | `cdcf31be6db96d19c9476154175e004d04583d81a22f7db58f88367fedee810d` | 2026-12-19 15:44 |
| art-direction/references/proportions.md | 298 | 18460 | `d7e82929a138cfe6689868d1d24a14a072e3f9a5511125363b8c9c3b667d5b00` | 2026-12-19 15:44 |
| art-direction/references/proportions.svg | 52 | 6437 | `109acc66b022ae6ef9913f40d0f329081a3913fb6528d27be92ebf748d8a0f54` | 2026-12-19 15:44 |
| attention-and-curiosity/SKILL.md | 338 | 29880 | `1baaa41644f5e63182c77a4589afdc09ae0290c2d3e58601021f27e81a97871c` | 2026-12-19 15:44 |
| audience-persona-per-video/SKILL.md | 122 | 9327 | `ca7f17be981962cd9259f23ea522f231f67104f4a9023da8a9d2df7008d601f2` | 2026-12-19 15:44 |
| audience-persona-per-video/templates/persona-sheet.md | 39 | 1306 | `49364f98ea4d4b8a04c6fda75c53f3f47622f1983993b662d3c208d0b058cb77` | 2026-12-19 15:44 |
| audio-synthesis-foley/SKILL.md | 57 | 5735 | `f19b46d571d9c5d0fae25cbe33154d1a8361c98eaf1bcb1e630e7fcebcfbdc51` | 2026-12-19 15:44 |
| auto-reframe/SKILL.md | 77 | 7508 | `8c2aec1e08af24f41ccd212f3902ad9e88a34c0b4f5a47e943d85fc573914c16` | 2026-12-19 15:44 |
| background-art/SKILL.md | 77 | 4532 | `9e126ebe355966132fdb27a06fa5ec035f035e50a0b5e46bcf6c90830d189b2a` | 2026-12-19 19:13 |
| background-art/references/sources.md | 16 | 1468 | `70bcdf59f00e10ccd4c6e3db60857dd55f14ceeca3502ff080070954ca4e9099` | 2026-12-19 19:13 |
| background-motion/SKILL.md | 69 | 4466 | `6d9d0386c14c0da83c2a4997a1c82379b7e1ba1fc449e9c2800ee676a9485a5d` | 2026-12-19 19:13 |
| background-motion/references/sources.md | 16 | 1468 | `70bcdf59f00e10ccd4c6e3db60857dd55f14ceeca3502ff080070954ca4e9099` | 2026-12-19 19:13 |
| beat-sync-editing/SKILL.md | 112 | 7392 | `0cbe59e89b2d192bb218a0e508e7340af484267284324ea4915192cfe11cc409` | 2026-12-19 15:44 |
| bounded-hill-climbing/SKILL.md | 295 | 15809 | `b1adf2cbdc7cebd209173117754f846d17db625385d6770a303c65147a8a36ee` | 2026-12-19 15:44 |
| build_manifest.py | 158 | 6650 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-19 15:44 |
| build_rules.py | 158 | 6945 | `8331bd15a378db45d5ea13f374f28aeae1e92658ee9663a64922d9cf6a27cafc` | 2026-12-19 15:44 |
| camera-angles/SKILL.md | 85 | 9368 | `d9f6a0b927344259a00b0c83162c77cc2c6cb158252b2ce73d7888132bad7e59` | 2026-12-19 15:44 |
| character-design/SKILL.md | 79 | 8390 | `5923c1417899c4710f1e909faab121cbf502c8ae1d6be2d1798089c1fcde0457` | 2026-12-19 15:44 |
| character-design/references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-19 15:44 |
| character-rigging/SKILL.md | 189 | 13312 | `c54163d6bc1991698f74aba6a769706399ac94c075c0108533f4ba075055bd3a` | 2026-12-19 19:13 |
| character-rigging/references/sources.md | 17 | 1289 | `6746a69a3a417c9a053bd71802e9e8426081cbb7af7e55558f8e283918023bd3` | 2026-12-19 19:13 |
| character-rigging/templates/render.mjs | 19 | 976 | `9f518c0f8617a21b1402bc6640bcaf0977fa48c26c456ba0fb3a6621a8dc66cf` | 2026-12-19 19:13 |
| character-rigging/templates/rig-template.html | 175 | 15907 | `aac9a8577f974848373409ef3f5b629cf57b058c2fdc6b2aad8da011252f9a16` | 2026-12-19 19:13 |
| cinematography/SKILL.md | 107 | 11264 | `d715c876565cd2f39658cc0d2bdacbdf322d4c10cc5b30c5e415c38c9adab6fa` | 2026-12-19 15:44 |
| cinematography/evals/evals.json | 24 | 1073 | `f74fa3213e1f18459f54a8d1a47534f5c7ba9d2d9a9008c8fac68c5bab254521` | 2026-12-19 15:44 |
| cinematography/references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-19 15:44 |
| closa-animation-only/SKILL.md | 69 | 5262 | `7e4508d51cba5414aa3eaa3864ce62656304bac8741747602aa36eac5dc394ac` | 2026-12-19 15:44 |
| closa-layers-character-motion/SKILL.md | 105 | 7714 | `3abb85d8f92f3b1f709c16f2be57e831351dfc3d437ca485e4550652c7f639df` | 2026-12-19 15:44 |
| colour-and-grade/SKILL.md | 100 | 7488 | `3fcc46ddc04927377b939c0b93f9f40e1d932a983eb57c419e745812d37ea273` | 2026-12-19 15:44 |
| competitor-stack/SKILL.md | 96 | 14441 | `9ec171f397aa69bba1d6597e22285f2a32be993c249b3d4ce1ef67be6a5c67c1` | 2026-12-19 15:44 |
| costume-and-wardrobe/SKILL.md | 84 | 6391 | `5b5355465d5e4ae37877c434bf71644dc68689e23d228bfadb1b4edd66f8f325` | 2026-12-19 15:44 |
| creative-script/SKILL.md | 107 | 10971 | `693ddeee3e19e87f54fab6ff74518220efbc8f83b2cbd0e99f9233e1b3599698` | 2026-12-19 15:44 |
| creative-script/evals/evals.json | 25 | 1180 | `8710e52166abd5a54555e6ac3b671d3269016abff6bc56bd371cd5469dd66242` | 2026-12-19 15:44 |
| creative-script/references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-19 15:44 |
| creative-script/references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-19 15:44 |
| creative-script/references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-19 15:44 |
| depth-texture-3d/SKILL.md | 119 | 14590 | `3f188c2aecb9ecc4c2b0f0b7ea26320c1d76a818fc97bac2e5879beb22d81ac7` | 2026-12-19 15:44 |
| drawing-and-colour/SKILL.md | 135 | 13220 | `35d5782b4f4abf2faa5579be453c5dae2de54ac4de681efc2d858217118ecb9b` | 2026-12-19 15:44 |
| dub-localize-en-ar/SKILL.md | 105 | 7005 | `d07f55eaa81c8730de8583b9cfd4aceeed2f09db2fa091c18adc9d22f9a1192d` | 2026-12-19 15:44 |
| edit-and-rhythm/SKILL.md | 150 | 15722 | `0358e71da703aa3c909ca415eda0dc7706125e65b3ff9b2f44f5d18d4a9f2c70` | 2026-12-19 15:44 |
| edit-and-rhythm/evals/evals.json | 24 | 997 | `c439076d36391ead8885a5c050159711e0b72da0ea8a13cb1ec98a3005a8098d` | 2026-12-19 15:44 |
| edit-and-rhythm/references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-19 15:44 |
| edit-and-rhythm/references/dead-air.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-19 15:44 |
| egyptian-golden-announcer-voice/SKILL.md | 216 | 14166 | `f0ece4d307011162e7eaaff97c1f4be125677fc57a99ff141d6d702dad7893cb` | 2026-12-19 19:13 |
| element-distribution/SKILL.md | 75 | 4602 | `8b2c295fb4ef56ab2a70d41bde91e8affd5bfe8909e16fecbcc4c06fef270d75` | 2026-12-19 19:13 |
| element-distribution/references/place-layouts.md | 2 | 137 | `d7af09c4528eb0ae166bea882ce1ab997ee77b9915db3ebc1909a235104dcce9` | 2026-12-19 19:13 |
| emotional-voice-storytelling/EXAMPLE.md | 19 | 2044 | `947cb7202764df2ac9aafca274a0814feb74e0086114c1b486db0517c896b088` | 2026-12-19 15:44 |
| emotional-voice-storytelling/SKILL.md | 374 | 32040 | `a29a2c9bdcbdc8f5b6e62f01ad13bd6f94ee7795627a4d57ababc9a44aadc017` | 2026-12-19 19:13 |
| explainer-motion-graphics/SKILL.md | 65 | 6417 | `4a0c1cf9abd0e8a172c87923bea78b491b801698df87a0f53ec99dea99f79adb` | 2026-12-19 19:13 |
| explainer-motion-graphics/assets/contact-sheet-14-scenes.jpg | - | 243055 | `0abf77f49e8ddd9617be6a7c0054f8e39a9447f0ccce343f6099f1da48d5827e` | 2026-12-19 19:13 |
| explainer-motion-graphics/assets/glass-topic-channel-proof.jpg | - | 212913 | `55f0892b61a1b1d5834cdea0152fef4e2c74bd66c1db5b39112f30a5819c2195` | 2026-12-19 19:13 |
| explainer-motion-graphics/references/premium-glass-channel-style-spec.md | 62 | 3899 | `8c121e200607013d2dccd222c7b124b980fed384700dbd2345b0ff840208bffd` | 2026-12-19 19:13 |
| explainer-motion-graphics/templates/kafka-glass-channel-scenes.js | 360 | 30212 | `78972a7d5aab333dd71050e750ca75f2c6ae2a591ab15dfbb1dd785307950558` | 2026-12-19 19:13 |
| faces-expressions/SKILL.md | 95 | 5982 | `4816c08afbb1489230a659fa2e5b696333cf487e870cbccb9211ac97c9ca1130` | 2026-12-19 19:13 |
| faces-expressions/references/sources.md | 16 | 1468 | `70bcdf59f00e10ccd4c6e3db60857dd55f14ceeca3502ff080070954ca4e9099` | 2026-12-19 19:13 |
| film-style-library-99/CATALOG.md | 149 | 6192 | `1cd384ffaef4c27d771f35ed38e3dd0ba634c1222d772adcc435cca14b543950` | 2026-12-19 15:44 |
| film-style-library-99/SKILL.md | 59 | 7204 | `07986666fc8d137adbeb3c23b97fd7f12674b3f6983c90448ceae2a1ce11a2e2` | 2026-12-19 15:44 |
| fine-arts-character-drawing/SKILL.md | 691 | 44011 | `8b3119f26a4772422fb491c1268ac16cc5045df2dab7cc475dd3c7a2180f424a` | 2026-12-19 15:44 |
| flow-automation-guardrails/SKILL.md | 130 | 8846 | `3140e819f59689a0827a31d4c7c33fdc0bbdc28325ddf86dde41fbf82fe6603d` | 2026-12-19 15:44 |
| frame-layout/SKILL.md | 65 | 8559 | `57e130b23f60400a69cc8a47ea93265dd01a72fc712ac9f71764591c08506b23` | 2026-12-19 15:44 |
| gate_rules.src.json | 613 | 31459 | `92338256319159989d7e2b63f4388b501c507858f60e7c978bbfd6a6c0bd8213` | 2026-12-19 15:44 |
| highlight-mining/SKILL.md | 124 | 12131 | `8ee9274d3f8b99d2cd0b8b093d9e634da31139c45c8d4777ddbe8e2e0ba2c4fc` | 2026-12-19 15:44 |
| hollywood-story-craft/SKILL.md | 89 | 10063 | `9943254c9fdc35ba647166dca7b174c1b207011b1d5c02e03e9ab559672827f6` | 2026-12-19 15:44 |
| incomplete-list-open-loop/SKILL.md | 51 | 3101 | `559c02ed88225af45c5680b48e2bd94d8148d9dd52687a3c4069f601ac130385` | 2026-12-19 15:44 |
| kids-colour/SKILL.md | 74 | 8933 | `67e10cd8086706b7344802718292975684720e2d940e039c2678d2a30f6c94a4` | 2026-12-19 15:44 |
| kids-story-structure/SKILL.md | 56 | 5320 | `9a8e1eca00874a03101e696d9e8bb85dfb6e2bd0cc1611f1a6e84b09a264d113` | 2026-12-19 15:44 |
| legendary-viral-shorts/EXAMPLE.md | 72 | 3935 | `d1b218aab43a16d45737d1aa84231b4c3e4388c83c22b93b5800297978c6cce7` | 2026-12-19 15:44 |
| legendary-viral-shorts/SKILL.md | 342 | 27867 | `95649ad0b50c071b701cb4cb68680846c4b7b4e4650310eb7ae8b93c9e24c6c8` | 2026-12-19 15:44 |
| lighting/SKILL.md | 86 | 8211 | `1b83e053a6bd074516aa1ef1faf1ff83047aa434524b659b13df26f30d503006` | 2026-12-19 15:44 |
| marketing-and-distribution/SKILL.md | 70 | 12118 | `136127dfd5e31bd0e987d44ac18cee9eca19cd4f011c6d4abb830cbd25abf9ca` | 2026-12-19 15:44 |
| masha-engagement-deconstruction/SKILL.md | 87 | 12903 | `224996ea1d981e243e156917fbf0659d6e79eb4b1c968d64430d065074c053fc` | 2026-12-19 15:44 |
| montage-editing/SKILL.md | 207 | 11255 | `2482c425293b698254c757b5f501e93a272861b1370b3fac3bd0403b5da0b1d9` | 2026-12-19 19:13 |
| montage-editing/references/montage-types.md | 42 | 2088 | `6ec6dd9aacdf2abf8e278a11fa7ee8113c4e2b34267f8a27463bd7ef09f23a38` | 2026-12-19 19:13 |
| montage-editing/references/sources.md | 52 | 3894 | `24e450396537a4bede27fcf6fd9d8023ac78f2344165125459d0ec6ccbd8b6a5` | 2026-12-19 19:13 |
| montage-editing/scripts/audit_edit.py | 70 | 3087 | `9493127aaa7ca42ac714f06ed09547415c8e7e4bac007088993f78ff8cefbeea` | 2026-12-19 19:13 |
| montage-editing/templates/edl-template.md | 27 | 1254 | `98f22f2c16ea13e39edf234bb9da3d490a140f69d663fac5fed295f9f1c25a18` | 2026-12-19 19:13 |
| movement-and-animation/SKILL.md | 176 | 17804 | `78178572e69328e2ef8886558378382acd05d4f49457374b95713543a08fd603` | 2026-12-19 15:44 |
| movement-and-animation/evals/evals.json | 24 | 966 | `bbe248bdbf80effeb3466024437eabcfbd2c15e4053e9cd777ea93f64b8bf3b7` | 2026-12-19 15:44 |
| movement-and-animation/references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-19 15:44 |
| movement-and-animation/references/motion-levers.md | 23 | 1417 | `584e6b07cce74c3016943beb372fb6a2c0ea2093262139b76bab5edb6c360d67` | 2026-12-19 15:44 |
| narration-measured-cuts/SKILL.md | 112 | 7410 | `e3aa63535b06ae467744f0c7302b1e4e588309359350b906c95421ccdaf24837` | 2026-12-19 15:44 |
| own-asset-clipper/SKILL.md | 107 | 7264 | `6a47a2b4877fa8c29aa4cc8e8a587665d37514fd8d91498e17195cd4524d2de9` | 2026-12-19 15:44 |
| pairwise-qa-gate/SKILL.md | 107 | 7140 | `9c400882e10fa26396e79ef31a5bea6bcb8a100c6b53b251d73a287b2072c376` | 2026-12-19 15:44 |
| performance-and-emotion/SKILL.md | 87 | 11513 | `5348b6b7d959a6bd6a42afcda299776f2e2e354fc47b6cfdc1918d03348a3109` | 2026-12-19 15:44 |
| pixar-grade-motion-craft/SKILL.md | 130 | 8608 | `c5a7d66e25b19a94bd1c4f777a86bb6153bd100f762dc2367f83e4581dd0c8ab` | 2026-12-19 19:13 |
| platform-text-safe-zones/SKILL.md | 111 | 8752 | `7a865aa05f955c88b9c2f395c5d06413ac7398341c58ed919a08adbe0b881377` | 2026-12-19 15:44 |
| platform-text-safe-zones/qc_safe_zones.py | 26 | 1311 | `4c1ca8ce1a3efbe8fe792c184aa329112d2cf31b8f37cb9808f3ff97c9dd8d65` | 2026-12-19 15:44 |
| platform-text-safe-zones/templates/safe-zone-master-1080x1920.svg | 1 | 798 | `0be36c41edc7137629814d4223e6263b0c09f63e6c6be52a5983971121497a31` | 2026-12-19 15:44 |
| platform-text-safe-zones/templates/safe-zone-meta-1080x1920.svg | 1 | 793 | `7290d99f3a33896237171129b521802a06a15a04bd512afc3b97cfbecdea4d86` | 2026-12-19 15:44 |
| platform-text-safe-zones/templates/safe-zone-tiktok-1080x1920.svg | 1 | 799 | `93aa4eb5a16891d6c4b73204335ceb6c2fa38f32f5b4eda64c848c9ead92183b` | 2026-12-19 15:44 |
| platform-text-safe-zones/templates/safe-zone-youtube-1080x1920.svg | 1 | 724 | `110216f77db735a194a3ead0b4851c86eec334f164bbf53da1ff8697492afff5` | 2026-12-19 15:44 |
| presentation-opening-video/SKILL.md | 68 | 6305 | `5397f59b1dc55cf5a439b9fc0df80c6591549a60c97b2b72daa4a7f7bfc02652` | 2026-12-19 15:44 |
| product-3d-modeling/SKILL.md | 172 | 11369 | `4ec45ea988949c9fecbcacedf6c6c35b05a1d5052dcadc7beeb9ae84c5b48321` | 2026-12-19 15:44 |
| production-design/SKILL.md | 82 | 8407 | `799c90e5accdbb596cf0842e7b0bce228061765302c19f254e2415ef976455e0` | 2026-12-19 15:44 |
| production-design/references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-19 15:44 |
| qa-gate/SKILL.md | 39 | 4026 | `5e26770dc6683d1ea6d912f53cc339344d5609c5d409dc1a92db384c070de3d4` | 2026-12-19 15:44 |
| qa-gate/check.py | 60 | 2736 | `e8f41e27ab4670d2b9e40d6be82c252d6f38a1e432f78daef2dfe37826fd4d6b` | 2026-12-19 15:44 |
| qa-gate/evals/evals.json | 24 | 890 | `d92e38027c42b4329e77b7b2db85b956605205a233b1dee2ec0df2ac82b90145` | 2026-12-19 15:44 |
| qa-gate/references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-19 15:44 |
| quran-and-hadith/SKILL.md | 99 | 9635 | `dd32c4ea66748ca7db9fee0975aeb46125e2c4a0cfe883cd66b9468d48688b75` | 2026-12-19 15:44 |
| references/README.md | 50 | 3327 | `137c6ea3e62db61dd2756b917d3d6337e2f6f4691f97afb9442f0b564fe7aabb` | 2026-12-19 15:44 |
| render-pipeline/SKILL.md | 124 | 7520 | `88ddd54efe05f7c8989ca5be0686e9eead5dece670d1a98d0d776dd81e1e7964` | 2026-12-19 15:44 |
| retention-by-action/SKILL.md | 108 | 7451 | `33d04925f88caf95729d15a88ca001a0525d7901b780dd4fe0434ce93671334f` | 2026-12-19 15:44 |
| roblox-story-system/SKILL.md | 115 | 15460 | `4a081921b476319514ae7f386392c9b51806ede694f8251ddf2e768ee45fa6cf` | 2026-12-19 15:44 |
| rules.json | 5295 | 248192 | `ff71fe79be7075a3cfa4bd2572e88966332a535e4de652d5635b13d69b84139f` | 2026-12-19 19:14 |
| safety-and-ethics/SKILL.md | 62 | 5813 | `d5733f94911811bb3f92d699ebce1ac8520101bfc7c9870adbc6301c0ed363a9` | 2026-12-19 15:44 |
| scene-composition/SKILL.md | 78 | 4939 | `b8573369ac7098d59c252762da05e56081bae0aac56f869c0008a2a3c5534747` | 2026-12-19 19:13 |
| scene-composition/references/sources.md | 16 | 1468 | `70bcdf59f00e10ccd4c6e3db60857dd55f14ceeca3502ff080070954ca4e9099` | 2026-12-19 19:13 |
| scene-description/SKILL.md | 115 | 10232 | `da9d142ec268aca5ab2370076c76c3a0895ce164494117ebcb782a1a22051f28` | 2026-12-19 15:44 |
| search-demand/SKILL.md | 191 | 17545 | `3834656ad3b5a31f7c2a795d7fedc29e4740c1cc9a0dc3d4ecb9c4926d881970` | 2026-12-19 15:44 |
| search-demand/pull_search_demand.py | 405 | 17209 | `ae31369ebd8544599ffae3b17669d150667baa82c872526cae224ca5cace8978` | 2026-12-19 15:44 |
| shared-video-craft/SKILL.md | 46 | 4750 | `4bafd1023357e0f3ac7d9ccc266919f76dcb26cf3ca1a157e784506cf307cf0c` | 2026-12-19 15:44 |
| shorts-playbook/SKILL.md | 107 | 17312 | `55f08726acefc28a0212b19058a770c2f9024169af1e47370a5b47682c282f9e` | 2026-12-19 15:44 |
| shorts-stuck-diagnosis/SKILL.md | 163 | 11523 | `90dec33b5b4bf3d1a2946482260d8238d3602183f04c8b85b6e13944a3553ebd` | 2026-12-19 15:44 |
| sound-and-music/SKILL.md | 104 | 10070 | `62fd4a36951b54a5681d768312ce0533391b9cc25cdfc7c0aab6d3122586c752` | 2026-12-19 15:44 |
| sound-and-music/evals/evals.json | 24 | 1002 | `79e1fb1def6d73fc49eeae0244414f7725265439329533146ec74287e53c866e` | 2026-12-19 15:44 |
| sound-and-music/references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-19 15:44 |
| sound-library-sfx/SKILL.md | 109 | 6515 | `58f62083d59e173c0610a9db4da68ac9a39b695cc82685a815b7f3ea66d852c7` | 2026-12-19 19:13 |
| sound-library-sfx/catalog.json | 1351 | 43682 | `f089d0b789e9d2645a0b6489ae94bd23057b65ce9c03ae5f418df5732a4d0da8` | 2026-12-19 19:13 |
| sound-library-sfx/references/sources-evaluated.md | 37 | 3382 | `ba821052404514fc164c45582b5812b7d95b9198726073f0c8330f4419d45e0c` | 2026-12-19 19:13 |
| sound-library-sfx/references/taxonomy-ar-en.md | 26 | 1678 | `884564074f677fb00146f5256e45b6dec6b8ebee23924bd200a349e4fceda231` | 2026-12-19 19:13 |
| sound-library-sfx/scripts/fetch_sound.py | 73 | 4153 | `c7a2fbb897c7f63cf57c9810f728299f92a4a1895b2807118b7a835012a1e1e8` | 2026-12-19 19:13 |
| sound-library-sfx/scripts/mix_layers.py | 70 | 4077 | `0d02a1fa5079bb324a735adb16ac95e0b9f954453430f0fd8d24b2fd6bae7854` | 2026-12-19 19:13 |
| sound-library-sfx/scripts/search_sounds.py | 22 | 1028 | `3caac705e97a8a874511d6bd298da8ded05cb324d6b382c0cf98b0d19f0939d3` | 2026-12-19 19:13 |
| sound-library-sfx/scripts/synth_library.py | 190 | 14055 | `92e9ea027379eb42cfed67268b7984684214b93d666c2223da0e23e5a284383c` | 2026-12-19 19:13 |
| story-and-hook/SKILL.md | 237 | 56223 | `56605f9c8df34171b776fdab27be015f0bfc116526a185efb77c211f298ce881` | 2026-12-19 15:44 |
| story-and-hook/evals/evals.json | 24 | 1028 | `52d8367dca855e70a06e538936b145656ccf2b2cdcd1a0033478ec65fd9d0585` | 2026-12-19 15:44 |
| story-and-hook/references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-19 15:44 |
| story-and-hook/references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-19 15:44 |
| studio-standard/SKILL.md | 154 | 25725 | `b7513778c04b6ead4618553fd69fc6e4d68ee41b08b183cb1fa3d4d71fea2a9d` | 2026-12-19 15:44 |
| studio-standard/evals/evals.json | 24 | 1151 | `34f908a0f877ecf79f3ad88111ea639bcdfffaa86c346c2e3a41e47387135785` | 2026-12-19 15:44 |
| studio-standard/references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-19 15:44 |
| studio-standard/references/evidence-tags.md | 57 | 3837 | `ca0a8fbf87efe27ae1882907c979c6cefb93ca1a51e31310beb8d86b7f935d5c` | 2026-12-19 15:44 |
| studio-standard/references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-19 15:44 |
| success-factors/SKILL.md | 195 | 15088 | `c3fe7bca6b622d7ef1626f2b4a502fb537969feeb691390499063fd0b3d1ad53` | 2026-12-19 15:44 |
| success-factors/evals/evals.json | 24 | 961 | `da1774bf55493f38c744f172e66253817daf457a9abc575e97d4a7bd9f965e6e` | 2026-12-19 15:44 |
| success-factors/references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-19 15:44 |
| symptom-cause-fix-diagnostics/SKILL.md | 272 | 14768 | `b76096470fd674bc44f5f05fb0f0013f76d8d0b2f09d074715e30429e799f5b4` | 2026-12-19 15:44 |
| titan-business-growth/SKILL.md | 207 | 17029 | `2ffb53b5d1ca83ff8ee0816662ba73ced2c8e7a751842394d8d8abb5bd7b169a` | 2026-12-19 15:44 |
| titan-business-growth/briefs/shorts-studio.brief.json | 325 | 16295 | `14a4b916cede2298520c9714d424affb79093abcf5705ea051ea625f6329490b` | 2026-12-19 15:44 |
| titan-business-growth/film_handoff.py | 101 | 4616 | `b019e8a8c4ef08e4bcb143e0c9c7b6c38f2fdc5f11b099436a6df63a5781122c` | 2026-12-19 15:44 |
| titan-business-growth/generate.py | 614 | 27702 | `f22e67e9bcd049900ca470b8c5e4def4ea2ab8503c1933514d530f7fec59b91c` | 2026-12-19 15:44 |
| titan-business-growth/references/attention-and-content.md | 98 | 5946 | `7736bf96db8741ec710a06ee9fe21722d0b9c6e552b900062acb4128c51dd5d7` | 2026-12-19 15:44 |
| titan-business-growth/references/hooks-and-angles.md | 84 | 5232 | `8286608a0bc9920081d5a483cf8bf50538c0cd784b88ae00a51003f0094e8b3a` | 2026-12-19 15:44 |
| titan-business-growth/references/landing-page-copy.md | 81 | 4984 | `86c5e88c6cf2d22c72c2e71f2d0d5e895c6326f14bcfb7340dc81865ffeccc44` | 2026-12-19 15:44 |
| titan-business-growth/references/market-and-competitor-audit.md | 123 | 6167 | `9b0d45be6854914c95249f6c24e0250b0af4457d21eaff7a7822dc6d5f353611` | 2026-12-19 15:44 |
| titan-business-growth/references/objection-handling.md | 71 | 4942 | `c45aafd7ac415e53fedbe61dbbd9bf2a1dfb8a3db9ff6d933beb628c6bf0cad7` | 2026-12-19 15:44 |
| titan-business-growth/references/offer-construction.md | 112 | 6725 | `a0489f257b48d9dc138d960b5f6da365db469a4adf1052927252263bb3ca5ee0` | 2026-12-19 15:44 |
| titan-business-growth/references/output-format.md | 127 | 6303 | `ee6889d50b9c4ddcbde174514d46768d7a7adf3ea9086260dcf179f1ea254cb6` | 2026-12-19 15:44 |
| titan-business-growth/references/pricing-and-guarantees.md | 94 | 6315 | `4fa525b88a78c07040130728fb94574b47b37f24903ba682f5b74d275c85729c` | 2026-12-19 15:44 |
| trend-idea-mining/SKILL.md | 104 | 9197 | `c096ba4dfb7f8742c43a3cf92a29deebd94a0956be33322067b99b7ab355987c` | 2026-12-19 15:44 |
| video-deconstruction/SKILL.md | 292 | 19382 | `2e58360b3f8cd5c88c45f21bc2620f3f0ac271b72ed304c7c24a999cd96f5129` | 2026-12-19 15:44 |
| viral-probability-gate/SKILL.md | 426 | 30510 | `45cd661834b4242f167e550c5dea3da3a024ce4bbd80ad68ecc78e6aed28099b` | 2026-12-19 15:44 |
| viral-probability-gate/scripts/measure_video.py | 114 | 6003 | `2bc75b391c6bc52f35817c6521afe906f4fc68464de6ad5aca5e6262b4f86bc1` | 2026-12-19 15:44 |
| viral-stickman-shorts/SKILL.md | 496 | 48697 | `3a4fb620e48459aa512139c0eca373a84a6613160f9671c1af1386d6e7823555` | 2026-12-19 15:44 |
| viral-thumbnail-design/SKILL.md | 571 | 35489 | `ef66cdc673510c3eaef9ddad610ac9c5079fd9a05fd111d9148cd81f9ede0add` | 2026-12-19 15:44 |
| viral-video-analyzer/SKILL.md | 64 | 4848 | `f8e3e7fa0c6d7aa4f6fed1aa4372cbcc34560c275b8f2b32c8ab758caa4905d5` | 2026-12-19 15:44 |
| viral-video-analyzer/analyze.py | 92 | 3988 | `5a8926cfbcfbce5e0304005266316a3eafe20fe3febb002f5a789d8da21fb512` | 2026-12-19 15:44 |
| virality-and-algorithm/SKILL.md | 87 | 13652 | `c275632d842cc1412861487d9486f36c2d870e1ae8232e85c79647e02493f929` | 2026-12-19 15:44 |
| virality-and-algorithm/evals/evals.json | 24 | 962 | `539be666c9e41384a3561f810d9affe0df396263761b226d667a9618fb25a147` | 2026-12-19 15:44 |
| virality-and-algorithm/references/shorts-algorithm-2026-12.md | 53 | 3311 | `d437ae19bf9487b36b391e48ca037383b745a6030456fdd0400aa542b46adccc` | 2026-12-19 15:44 |
| virality-and-algorithm/references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-19 15:44 |
| virtues-golden-mean/SKILL.md | 73 | 9429 | `d9891b0a8977d157cda8e20e00d5a9a7923336f8408c5c9858e3d9cbed58aa00` | 2026-12-19 15:44 |
| voice-and-captions-sync/SKILL.md | 58 | 6038 | `10b9efef356718168855da35a35db517750fdb51cef8c15e50aea6292e1bfe2e` | 2026-12-19 15:44 |
| voice-casting-and-narration/SKILL.md | 84 | 8400 | `284a3bfb0051dbc47a3b1ac99566ab27be538a39c52d4dd62c6cf72229f01148` | 2026-12-19 15:44 |

## Verify

```
cd skills && python3 build_manifest.py --check
```

`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.
