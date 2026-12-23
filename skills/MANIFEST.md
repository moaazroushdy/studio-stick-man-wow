# Skills library - one library, one standard

Version: 1.3.2
Changelog: `skills/CHANGELOG.md`

Path: `skills/<name>/SKILL.md`, relative to the repository root. This is the only copy of the skills.
Every lesson inside carries its source video id and view count. A rule with no source is not a rule.

Manifest generated 2026-12-23 11:32 in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.

**Library digest: `a3e08cb42b5b0366837aa75b4185607e2225605fdbe88d84a2afd4c024073f37`**

Digest = sha256 over the sorted `<path> <sha256>` lines of the 312 files below. It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.

Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.

## Skills (122)

| skill | files | lines | skill sha256 | last changed | what it covers |
| --- | --- | --- | --- | --- | --- |
| 2d-documentary | 5 | 932 | `1ebc9f163698` | 2026-12-23 11:31 | Make a 16:9 stick-figure documentary video in code, start to finish: researched title ideas, length, script, voice-over sync, character sheets, visual |
| 31-file-level-audit-upgrades | 1 | 89 | `90fb197c0c2f` | 2026-12-23 11:31 | Upgrades from file-level audit of 713 video-skill repos (42,038 skill/pipeline/QC files read) — texture/lighting, sound mix/master, acting, approval + |
| 3d-to-ai-pipeline | 1 | 103 | `d0fee938bd68` | 2026-12-23 11:31 | "خطوة الـ 3D-to-AI زي ما Reallusion AI Studio بتعملها: تثبيت الشخصية والوضعية والكاميرا والإضاءة في 3D أولاً، بعدين توليد موجّه بالـ block-out. مع تشي |
| accessibility-provenance-incremental | 1 | 63 | `db5eff009377` | 2026-12-23 11:31 |  |
| agent-design | 1 | 128 | `ad0717f1aa84` | 2026-12-23 11:31 | Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between st |
| agent-storyboard-gate | 1 | 137 | `869c2ff36924` | 2026-12-23 11:31 | Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per |
| animated-story-studio | 4 | 846 | `dc45a7f11030` | 2026-12-23 11:31 | "Money Degree Animated Story Studio: makes viral flat cel caricature cartoon true-story Shorts in one Claude chat with Higgsfield only (Nano Banana 3  |
| anime-dance-route | 1 | 127 | `83ac6e77028d` | 2026-12-23 11:31 | Anime dance Shorts production route - original character sheet lock, greenscreen/transparent dance generation or code-built beat stage, beat-grid chor |
| anti-robotic-natural-motion | 1 | 96 | `2e7e7a592075` | 2026-12-23 11:31 | "قانون الحركة الطبيعية ضد الروبوتية — ease/anticipation/overshoot/arcs/overlap/breathing idle وتوقيت متنوع، نسخة standalone صريحة من قسم Anti-robotic  |
| arabic-ai-voice-pronunciation | 2 | 371 | `a55c7af4848d` | 2026-12-23 11:31 | Make Arabic AI voice (Egyptian dialect first, MSA when chosen) pronounce correctly and naturally — selective tashkeel, dialect-as-spoken spelling, num |
| arabic-video-typography | 2 | 201 | `70a22fdaab0d` | 2026-12-23 11:31 | Arabic on-screen text for video done right — full-glyph fonts, RTL shaping, caption size/safe zones, disclaimer placement, glyph-box QC. Use for any A |
| art-direction | 5 | 1148 | `-` | 2026-12-23 11:31 |  |
| attention-and-curiosity | 1 | 358 | `a11274a0fd6a` | 2026-12-23 11:31 | Why a stranger stops, stays, and finishes a stickman Short: the science of curiosity (information gap), attention mechanics, Frame 0 / first-1.5s hook |
| audience-persona-per-video | 2 | 181 | `358db967cddb` | 2026-12-23 11:31 | One audience persona sheet per video/ad BEFORE scripting — who exactly, generation, dialect/language that works with them, pain/desire/objections, wor |
| audio-synthesis-foley | 1 | 77 | `1c31db37d282` | 2026-12-23 11:31 | Procedurally synthesize 100% original music beds (pop-funk, synthwave, tense pulse) and material foley (wood creaks, heavy thuds, lightbulb dings, whe |
| auto-reframe | 1 | 97 | `bbde1d8bd59f` | 2026-12-23 11:31 | Reframe real footage to 9:16 by tracking the largest face with a smoothed window. Real footage only — code-rendered films are already 9:16 and never p |
| background-art | 2 | 113 | `a690bbf83dbc` | 2026-12-23 11:31 | Background Art — الخلفية (owner order 2026-12-19, classroom reference). Environment design that tells the story — perspective walls/floor, story props |
| background-motion | 2 | 105 | `eff40704e59b` | 2026-12-23 11:31 | Background Motion — حركة حاجات الخلفية (owner order 2026-12-19: clock, fan, flags, paper plane). Ambient life loops with numeric timing/easing/loop ru |
| beat-sync-editing | 1 | 132 | `e1a3b3a270e4` | 2026-12-23 11:31 | Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spo |
| bounded-hill-climbing | 10 | 1561 | `f5001ebfb7b0` | 2026-12-23 11:31 | Bounded candidate tournaments and measured refinement at every meaningful stage and on the final whole artifact. Use for design, video, ads, presentat |
| camera-angles | 1 | 105 | `1d6a630b6f64` | 2026-12-23 11:31 | Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a |
| camera-framing-distribution | 1 | 91 | `ba4d38217476` | 2026-12-23 11:31 | Camera framing distribution gate — a film may never live in tight close-up. Wide/full >=25% of runtime, medium family the workhorse, close limited, he |
| cartoon-sound-layers | 3 | 437 | `d73cb278b91b` | 2026-12-23 11:31 | طبقات صوت الكارتون — 5-stem cartoon sound architecture for dialogue films (NO narrator): L1 dialogue, L2 foley, L3 cartoon SFX, L4 ambience, L5 Qur'an |
| character-beauty-law | 1 | 98 | `204702c97e43` | 2026-12-23 11:31 | "قانون جمال الشخصية — كل شخصية جميلة أولًا (وجه/تناسب/سيلويت/شعر/لبس/لون، متوسط ≥8 ولا محور <7 على بروف فريم قبل الرندر المحلي)، نسخة standalone صريحة |
| character-design | 2 | 405 | `5936d6bb99e6` | 2026-12-23 11:31 | Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it befor |
| character-rigging | 7 | 1436 | `99248b7840a9` | 2026-12-23 11:31 | Comprehensive 2D character rigging (owner order 2026-12-19 "جمع منهم كلهم سكيل ريج شاملة") — stickman skeleton underneath + illustrated character skin |
| cinematography | 3 | 199 | `a8a9481de2c3` | 2026-12-23 11:31 | Decide where the camera stands, what it sees and how it moves, for every shot of a 2D or code-rendered film. Load it when writing a shot list or when  |
| claude-content-team-14 | 1 | 106 | `44e997524ccc` | 2026-12-23 11:31 | The 14 free Claude content-team tools verified on GitHub 2026-12-23 — what each really does, licence/maintenance truth, and how to use the useful mech |
| closa-animation-only | 1 | 89 | `750f7ac28a08` | 2026-12-23 11:31 |  |
| closa-layers-character-motion | 1 | 125 | `1d9370b7ef5b` | 2026-12-23 11:31 |  |
| colour-and-grade | 1 | 135 | `0b366fa3ed80` | 2026-12-23 11:31 | Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks mud |
| competitor-stack | 1 | 116 | `6b3c3f809dbe` | 2026-12-23 11:31 | The best-of stack from the heavily starred GitHub repos (verified 2026-12-11) — what to adopt, adapt, and reject — and how each piece plugs into this  |
| costume-and-wardrobe | 1 | 104 | `e424bfe7bb96` | 2026-12-23 11:31 | Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters,  |
| creative-script | 5 | 279 | `0b75a298ae35` | 2026-12-23 11:31 | Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same t |
| depth-texture-3d | 1 | 139 | `9376929b0240` | 2026-12-23 11:31 | Make a code-drawn frame read as deep, textured 3D instead of flat vector art. Load it when a frame looks flat, when the background is one gradient, wh |
| drawing-and-colour | 1 | 155 | `582ff13d720b` | 2026-12-23 11:31 | Draw the frame itself, before any grade: the layer stack, the single ground band, the cast's colour budget, the staging sizes that survive a muted pho |
| drawing-beauty-proof-gate | 1 | 56 | `b2f9dcce6571` | 2026-12-23 11:31 | Drawing beauty proof gate — no character renders/generates at scale before a proof package (lineup, turnaround, hand sheet, pose/expression sheets, st |
| dub-localize-en-ar | 1 | 125 | `7a87d9a29d13` | 2026-12-23 11:31 | EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, s |
| edit-and-rhythm | 4 | 300 | `ae188e939096` | 2026-12-23 11:31 | Assemble the cut: where cuts land, how long shots hold, what transitions mean, and how the film breathes. Load it when joining shots, when a film feel |
| egyptian-golden-announcer-voice | 1 | 236 | `a096bb54c5fc` | 2026-12-23 11:31 | Egyptian TV/ad golden announcer voice for ads, promos, explainers and brand films — deep resonant male authority without shouting, Cairo dialect as sp |
| element-distribution | 2 | 97 | `cb08e76191b4` | 2026-12-23 11:31 | Element Distribution / Spatial Layout — توزيع العناصر (owner order 2026-12-19, exam-classroom critique). Every element placed where it belongs in the  |
| emotion-prompt-library | 16 | 281 | `a08effc4a9e2` | 2026-12-23 11:31 | One sheet per emotion, lighting, sound bed, face, body, voice, camera and colour, plus a fill-in template that turns a declared emotion and intensity  |
| emotional-voice-storytelling | 2 | 413 | `907339364e2e` | 2026-12-23 11:31 | Emotional voice storytelling (user order 2026-12-14): the voice reacts with feeling while telling the story — tips from the best 20 storytellers and b |
| explainer-motion-graphics | 5 | 507 | `3021603ea6df` | 2026-12-23 11:31 | Explainer + motion-graphics adapter (owner order 2026-12-19) — merges the storytelling-explainer-video pipeline (problem story, bright colour, layered |
| faces-expressions | 2 | 131 | `ab8a35b88ff1` | 2026-12-23 11:31 | Faces & Expressions — الوشوش (owner order 2026-12-19, classroom reference + Kafka proof critique). Two systems: black round-head stickman face (white  |
| film-style-library-99 | 2 | 228 | `2f7fe5e40d53` | 2026-12-23 11:31 | Pick one of 99 code-made film styles (15 categories, indexed from Lemo-Opuscar) at film-plan / ad-directing stage, then direct it with our hook, finge |
| fine-arts-character-drawing | 1 | 711 | `b1587c0d8d85` | 2026-12-23 11:31 | رسم شخصيات بمستوى فنون جميلة — Fine Arts Character Drawing. Construction/anatomy, appeal, light/color, character sheets, AI-art production route, beau |
| flow-automation-guardrails | 1 | 150 | `1958f28d29b6` | 2026-12-23 11:31 | Guardrails for automating Google Flow (Veo/Omni/Nano Banana) generation from an agent - ToS and credit audit before any automation, account/credit led |
| frame-layout | 1 | 85 | `6fc5e70dc690` | 2026-12-23 11:31 | Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a  |
| full-cartoon-film-rehook-system | 4 | 665 | `0ae80ce2d8de` | 2026-12-23 11:31 | "فيلم كرتون كامل بكذا هوك وقصة شيقة وكل شوية REHOOK — ألوان وكلام وأحداث (owner Moaaz 2026-12-21: «عايزك تعمل مهارة ان دا فيلم كرتون كامل بكذا هوك وقص |
| highlight-mining | 1 | 144 | `45dc0cfc3b92` | 2026-12-23 11:31 | Mine a long-form video for Shorts candidates. Transcribe it, classify its content type, rank highlights through an eight-signal virality framework, de |
| hollywood-camera-movement | 8 | 924 | `6bf3a3168f92` | 2026-12-23 11:31 | Hollywood Camera Movement — تحريك الكاميرا زي أفلام 3D هوليوود. Framing/composition law, numeric movement catalogue (dolly, crane, orbit, tracking, wh |
| hollywood-story-craft | 1 | 109 | `605897bc91a0` | 2026-12-23 11:31 | "إزاي استوديوهات هوليوود (بيكسار/ديزني) بتبني فيلم أنيميشن: القصة الأول، البساطة، الجاذبية (appeal)، رغبة الشخصية وعيبها، الـ story reel والـ Braintru |
| hook-taxonomy-mandatory | 1 | 312 | `15c77bd942fd` | 2026-12-23 11:31 | Mandatory hook gate for EVERY video pipeline and repo. Full hook taxonomy (visual, verbal, text, structural, audio) including anticipation, fake-out,  |
| incomplete-list-open-loop | 1 | 71 | `66abd346fe73` | 2026-12-23 11:31 | Empty-table/list retention pattern — show an incomplete titled table, checklist, scale, or evidence board in Frame 0 and fill its rows one by one so v |
| keyword-outlier-recommendations | 2 | 197 | `6b9a0fc0e90d` | 2026-12-23 11:31 | Rank keywords, outliers, titles and tags by a published formula instead of a black-box score, keyword score 0-100 from demand, growth, niche fit and c |
| kids-colour | 1 | 94 | `559ae2365734` | 2026-12-23 11:31 | "الألوان والتباين اللي الأطفال ٣-٦ و٦-١٠ بيستجيبوا ليه فعلاً، وإيه اللي بيتعبهم أو بيلخبطهم، وقواعد إمكانية الوصول. مبني على دراسات مسمّاة + WCAG. حمّ |
| kids-story-structure | 1 | 76 | `0f5fda53aa68` | 2026-12-23 11:31 | "بنية الحلقة القصيرة للأطفال ٣-١٠: الخطاف، الأمان، السؤال والسكتة، المنعطف القصير، الهبوط الهادي. حمّله مع hollywood-story-craft." |
| legendary-viral-shorts | 2 | 434 | `f3aad47eebcd` | 2026-12-23 11:31 | The ads-legendary merger (user order 2026-12-14): all 20 legendary advertising sub-skills distilled into the stickman Shorts pipeline so every film is |
| lighting | 1 | 111 | `6f3ce08165f0` | 2026-12-23 11:31 | Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subj |
| marketing-and-distribution | 1 | 90 | `125455ec9a64` | 2026-12-23 11:31 | Title, thumbnail frame, description, hashtags, channel handle and posting packaging for a short. Load it after the film is cut and before anything is  |
| masha-engagement-deconstruction | 1 | 107 | `b917b7f40e09` | 2026-12-23 11:31 | "تشريح ماشا والدب: ليه الطفل بيتعلّق بيها، وميكانيكا الانتباه اللي فيها (العلاقة، الإيقاع الكوميدي، شبه الصمت، الصوت، شكل الحلقة، التكرار، التصاعد)، و |
| montage-editing | 5 | 418 | `2c3aede3bae1` | 2026-12-23 11:31 | Montage / video editing mastery — story-first edit decision list, Murch Rule of Six, Eisenstein montage types, cut on action, J/L cuts, match/eyeline/ |
| mounayri-content-engine | 1 | 118 | `9fb2c90076ab` | 2026-12-23 11:31 | Omar El Mounayri content engine — hypothesis/test/retention system, repeatable formats, brand-inside-story, agency/academy funnel. Use for content str |
| movement-and-animation | 4 | 266 | `36fe4ecbf6f4` | 2026-12-23 11:31 | Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy |
| narration-measured-cuts | 1 | 132 | `f534b937c616` | 2026-12-23 11:31 | Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repea |
| natural-colour-palettes | 2 | 208 | `3a30c67d4a85` | 2026-12-23 11:31 | "مكتبة الباليتات الطبيعية — باليتات مستوحاة من الطبيعة (60/30/10 بهيكسات مقفلة) مع قانون الألوان الحيوية vivid-but-natural وتورنمنت باليت وبوابة قياس  |
| notanextra-whatif-story-engine | 21 | 3094 | `5b20a117dec2` | 2026-12-23 11:31 | What-If Story Engine (owner order 2026-12-21) — write and direct 6-8min second-person what-if cartoon stories (and 35-60s Shorts cutdowns) in the meas |
| own-asset-clipper | 1 | 127 | `af5afae40718` | 2026-12-23 11:31 | Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word  |
| pairwise-qa-gate | 1 | 127 | `265277018857` | 2026-12-23 11:31 | Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent  |
| palette-and-costume-casting | 5 | 920 | `0a964b0b4320` | 2026-12-23 11:31 | إزاي تختار الألوان المناسبة للفيديو واللبس — choose the palette family and cast each character's suit colour + costume for flat black-round-head suit  |
| performance-and-emotion | 1 | 107 | `31f45d0be976` | 2026-12-23 11:31 | "التمثيل والإيموشن في الأنيميشن: إزاي الشخصية تحس من غير حوار (الوش، العين، الحواجب، خط الجسم، الوضعية، التوقيت والثبات، التوقع والمتابعة، الجاذبية).  |
| pixar-grade-motion-craft | 1 | 150 | `13ad98f7e76f` | 2026-12-23 11:31 | Disney/Pixar-grade drawing + excellent motion graphics for stickman films — measured style bible (5 HEX colours, line, shadow, head ratio, set density |
| platform-text-safe-zones | 6 | 204 | `4f1e882725c3` | 2026-12-23 11:31 | Where on-screen text, captions, hooks, disclaimers, logos and CTAs may sit on 9:16 video per platform (TikTok, YouTube Shorts, Facebook/Instagram Reel |
| presentation-opening-video | 1 | 88 | `cc7cbc8319ae` | 2026-12-23 11:31 |  |
| product-3d-modeling | 1 | 192 | `21c53e615b10` | 2026-12-23 11:31 | Enterprise 3D product modeling for supplement packaging and rotationally symmetric products: measurement-first, engine selection (CAD lathe vs TRELLIS |
| production-design | 2 | 147 | `932a0fbc8e06` | 2026-12-23 11:31 | Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and |
| professional-montage-editing | 2 | 181 | `9ec167bd9ae9` | 2026-12-23 11:31 | مونتاج احترافي — professional editing for dialogue cartoon films (NO narrator): audio-led assembly, cut on action/dialogue beat, J/L and match cuts, w |
| professional-rig-anatomy | 1 | 187 | `22b89f1ce11a` | 2026-12-23 11:31 | Professional character rig anatomy and natural movement — declared head-unit proportions, true joint pivots, palm/thumb orientation, feet grounding wi |
| qa-gate | 4 | 179 | `03cc46539568` | 2026-12-23 11:31 | The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encod |
| quran-and-hadith | 1 | 119 | `5a41d01dac13` | 2026-12-23 11:31 | "خطوة إلزامية في أي إنتاج فيه آية أو حديث: الآية بتتسمع بصوت الشيخ مشاري راشد العفاسي (مش بصوت الراوي)، والملف بيتحقق منه، والنص بيتعرض على الشاشة، وا |
| reference-image-pull | 7 | 2172 | `1954ff0a7164` | 2026-12-23 11:31 | Pull a reference image at the highest resolution the source actually holds - the largest file on the CDN, not the copy the page happens to show - and  |
| reference-match-quality-gate | 1 | 57 | `34322035b893` | 2026-12-23 11:31 | Reference remake quality gate — owner rejection 2026-12-23 (scoreboard V1 «وحش جدا ومش زي الحقيقة خالص»). A remake is NEVER built from metadata/summar |
| references | 1 | 70 | `-` | 2026-12-23 11:31 |  |
| render-pipeline | 1 | 144 | `19f5a2ce62da` | 2026-12-23 11:31 | Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing  |
| retention-by-action | 1 | 128 | `8113dd2478f0` | 2026-12-23 11:31 | Retention-by-action viral system studied from Loa Vert @artgrowthclub (2026-12-16): an unresolved visible task carries attention while the idea is del |
| rich-scenic-backgrounds | 1 | 87 | `b0d73c1e2bba` | 2026-12-23 11:31 | Rich Scenic Backgrounds — خلفيات جامدة مش سودة (owner order 2026-12-23 «الخلفية عايزها جامدة زي الفيديو مش عايز خلفيات سودة اعمل مهارات لدي»). Layered |
| ricksclips-color-and-light | 4 | 156 | `ef45c6d0a8fd` | 2026-12-23 11:31 | RicksClips measured colour/light/acting/camera system merged into studio-stick-man-wow (owner order 2026-12-20, colours especially). Load at art/style |
| roblox-story-system | 1 | 135 | `3ad8c47e1259` | 2026-12-23 11:31 | Premium faceless Roblox-style 3D animated story Shorts channel + video system (user-supplied 2026-12-17). Channel branding steps (name/handle/descript |
| safety-and-ethics | 1 | 82 | `9009f2df7589` | 2026-12-23 11:31 | "الأمان النفسي والتصميم الأخلاقي: مفيش تخويف، مفيش إدمان مقصود، حدود المشاهدة، وخصوصية الطفل. حمّله من الـ brief لحد النشر." |
| scene-composition | 2 | 114 | `3d89f14ff7f1` | 2026-12-23 11:31 | Scene Composition — السين (owner order 2026-12-19, classroom reference). Shot staging with foreground/midground/background depth, rule-of-thirds and l |
| scene-description | 1 | 135 | `c8e423cc00a5` | 2026-12-23 11:31 | The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the  |
| search-demand | 2 | 616 | `a23299a67542` | 2026-12-23 11:31 | Choose the film's subject from what people in Egypt actually type into YouTube and Google, and choose the phrase the title leads with, from one dated  |
| sentence-to-image | 11 | 2254 | `57a86d3183b9` | 2026-12-23 11:31 | Turn each sentence of a script into one frame that says the sentence without its caption — pose, face, gaze, the object in the hand, and the camera —  |
| shared-video-craft | 1 | 66 | `bd8269ec4b1e` | 2026-12-23 11:31 |  |
| shorts-playbook | 1 | 127 | `1734b1f5278c` | 2026-12-23 11:31 | The six Shorts modules as one connected assembly line — algorithm gate, hook formula, pacing, engagement, titles/thumbnails, upload strategy — and how |
| shorts-stuck-diagnosis | 1 | 183 | `9235def9b555` | 2026-12-23 11:31 | Diagnose YouTube Shorts stuck at ~1K / low views by metrics, not superstition. Seed-audience waves, VVSA (viewed vs swiped away / stayed to watch), re |
| sir-al-ishraq | 1 | 334 | `c192050b8e2c` | 2026-12-23 11:31 | "عقد تنفيذ قناة سر الإشراق (القناة الدعوية): تجميع وموازنة من تلات ريبوهات - studio-stick-man-wow وviral-video-system وai-cinema-director - في سكيل وا |
| sound-and-music | 3 | 208 | `a0ebc8d78117` | 2026-12-23 11:31 | Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when  |
| sound-library-sfx | 8 | 1898 | `811629e241d1` | 2026-12-23 11:31 | مكتبة أصوات شاملة — fetch/select/synthesise ANY sound (footsteps خطوات, clock ticks دقة ساعة, whoosh, paper, printer, conveyor, stamp, SMS, ambience,  |
| story-and-hook | 4 | 372 | `ca66793177e6` | 2026-12-23 11:31 | Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before  |
| story-excitement | 4 | 779 | `a9c37cbd3a0a` | 2026-12-23 11:31 | "القصة الشيقة — قانون التشويق وبوابته (owner Moaaz 2026-12-21: «حط دا فى اسكيلز القصة... ولو فيه قصص حقيقية مشهورة جدا ممكن تاخد منها كالهام زى مثلا ق |
| story-idea-generation | 1 | 488 | `d5a65cefe6ec` | 2026-12-23 11:31 | توليد أفكار قصص حقيقية وواقعية بس تخلّي المخ عايز يعرف هيحصل إيه — 100 طريقة لتوليد الأفكار (قلب/عكس، ماذا لو، قيد، رغبة وعائق، سر، عدّاد زمني، تبديل  |
| story-voice-casting | 4 | 978 | `53bca226722c` | 2026-12-23 11:31 | "اختيار الصوت المناسب للقصة ولكل شخصية (owner order 2026-12-21: «ازاى تختار الصوت المناسب للقصة اللى يعجب» + هل نقدر نحدد الصوت الصح لكل شخصية؟) — dia |
| studio-standard | 5 | 327 | `3ce87ccf1a7b` | 2026-12-23 11:31 | The house bar for every video this studio makes, for any topic, length or channel. Load it first, before any other studio skill. It holds the clarity  |
| success-factors | 3 | 282 | `8e536fed85b3` | 2026-12-23 11:31 | The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again befor |
| symptom-cause-fix-diagnostics | 1 | 292 | `f87dca7a3723` | 2026-12-23 11:31 | Symptom-to-cause-to-fix diagnostics for every video, developed 2026-12-16 from the user's "Idiot proof content strategy" board. Mandatory before publi |
| titan-business-growth | 12 | 2057 | `2c7e73d4fef4` | 2026-12-23 11:31 | Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architec |
| trend-idea-mining | 1 | 124 | `e9c1f9c1b83a` | 2026-12-23 11:31 |  |
| video-deconstruction | 1 | 312 | `ba93642df44b` | 2026-12-23 11:31 | Analyze any uploaded reference video frame-by-frame and extract its complete story architecture, filmmaking telemetry, and two ready-to-execute reprod |
| viral-mechanism-router | 3 | 249 | `e2a9f4a4a230` | 2026-12-23 11:31 | Route the film's mechanism by category, goal, duration and seed viewer before the script exists, which opening, which retention engine, which payoff f |
| viral-probability-gate | 2 | 560 | `ac5ec738a808` | 2026-12-23 11:31 | Pre-publish viral probability gate with precise timing/camera/edit measurement. Scores every Short/ad BEFORE upload (hook, VVSA proxy, retention desig |
| viral-skill-taxonomy | 2 | 261 | `dc9b9b76abc2` | 2026-12-23 11:31 | The 110 viral mechanisms on one page with the owner of each in this repo, seed and audience, idea and trend, packaging, hook, story, retention, psycho |
| viral-stickman-shorts | 1 | 516 | `8312eb6861d1` | 2026-12-23 11:31 | Money Degree Viral Stickman Shorts. A content machine for viral "why/how" stickman Shorts (hand-drawn cartoon characters in a bright 3D video-game wor |
| viral-thumbnail-design | 2 | 687 | `06cf123efe0e` | 2026-12-23 11:31 | Design, select, and audit high-converting YouTube thumbnails and packaging — hook and Frame 0 first, then title, then 9:16 Shorts covers and 16:9 long |
| viral-video-analyzer | 2 | 176 | `7747ecf10f8b` | 2026-12-23 11:31 |  |
| virality-and-algorithm | 4 | 219 | `1624c1a09e7c` | 2026-12-23 11:31 | The critic role. Reads a finished film against measured patterns from videos above 13M views and can fail a film that the technical gate and the grade |
| virality-score-gate | 1 | 132 | `faac6f83df2d` | 2026-12-23 11:31 | The numeric score on a film, before and after render, one 0-100 score with an interval, a PASS/FIX/REJECT verdict, and ranked one-lever fixes, from th |
| virtues-golden-mean | 1 | 93 | `1d787084554c` | 2026-12-23 11:31 | "الفضائل كوسط بين طرفين (أرسطو، مسكويه، الغزالي)، وجدول فضائل يفهمها طفل ٣-١٠، وإزاي تتعرض الأخلاق كنتيجة بيحس بيها الطفل مش كخطبة. حمّله في كتابة الق |
| voice-and-captions-sync | 1 | 78 | `feecba677a2f` | 2026-12-23 11:31 | Generate neural voiceover audio with word-boundary timestamps using edge-tts (Egyptian Arabic and English), auto-duck background music, enforce the 1. |
| voice-casting-and-narration | 1 | 104 | `1791a079763d` | 2026-12-23 11:31 | "الصوت: إزاي نختار أصوات مختلفة فعلاً (مش راوي واحد مسطّح)، وإزاي الراوي يحكي للأطفال ٣-١٠، وإزاي نفحص ده بأرقام مش بالذوق بس. حمّله في مرحلة الصوت (G |
| youtube-agent-11 | 1 | 81 | `a5542a29e0c8` | 2026-12-23 11:31 | The 11 YouTube channel skills from Jakeschincariol/youtube-agent-skill (MIT, studied in full 2026-12-23), adapted to Moaaz's channels and laws — plan, |

## Library-level files

| file | lines | sha256 | last changed |
| --- | --- | --- | --- |
| CHANGELOG.md | 692 | `1703494dfa6b3f114ce87d475a19918a3c59367931e7bbbd38da305c7649dc1f` | 2026-12-23 11:31 |
| build_rules.py | 158 | `8331bd15a378db45d5ea13f374f28aeae1e92658ee9663a64922d9cf6a27cafc` | 2026-12-23 11:31 |
| build_manifest.py | 158 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-23 11:31 |
| gate_rules.src.json | 1149 | `83cb687f44b5d634740324409a5f7c8273ee4ea329d1dda6c69711313cc96b82` | 2026-12-23 11:31 |
| rules.json | 6151 | `a9c80a79639233363af39c8c1c05fb43b14f11c00ff884faccac09556ccca73a` | 2026-12-23 11:32 |

## Every file, with its hash

| file | lines | bytes | sha256 | last changed |
| --- | --- | --- | --- | --- |
| 2d-documentary/SKILL.md | 206 | 14319 | `1ebc9f16369816d3bc6cfb8d434e1ee369d12eae7c3b40a002a3abd32c9a2626` | 2026-12-23 11:31 |
| 2d-documentary/references/beats-and-camera.md | 315 | 19613 | `eebf5cd8eb2432b4faf9b85fcc80b0b60d816f067f9fa26c4a331488adac0b7d` | 2026-12-23 11:31 |
| 2d-documentary/references/render-and-qa.md | 110 | 5572 | `bb813979ff9fafc140523fc8674bc084c03953d527560b34c7a20fd1908962f4` | 2026-12-23 11:31 |
| 2d-documentary/references/script-dna.md | 173 | 9796 | `02a4a9df66790b10d7ca5e0167a4cb519f8f70c49ec27ae64197c346dfd7f772` | 2026-12-23 11:31 |
| 2d-documentary/references/sets-and-characters.md | 128 | 6813 | `164cc59fe570d506d7758719310eb1a9c1cd4debe4dafde4d65784c0509afc64` | 2026-12-23 11:31 |
| 31-file-level-audit-upgrades/SKILL.md | 89 | 7946 | `90fb197c0c2f0a7d00a59d7ffb85a28635f680d1b93c1f1da3566265d10350b1` | 2026-12-23 11:31 |
| 3d-to-ai-pipeline/SKILL.md | 103 | 12250 | `d0fee938bd68b2b74761f2743733a3c24ebccff0d56c0e09a151bde0cf0c0143` | 2026-12-23 11:31 |
| CHANGELOG.md | 692 | 60804 | `1703494dfa6b3f114ce87d475a19918a3c59367931e7bbbd38da305c7649dc1f` | 2026-12-23 11:31 |
| accessibility-provenance-incremental/SKILL.md | 63 | 5330 | `db5eff0093771a37ba4de6fb7f7b69ab92a70ee44c131c671d6823a803ca5670` | 2026-12-23 11:31 |
| agent-design/SKILL.md | 128 | 8645 | `ad0717f1aa8432fce851980e6490491998c7b02d848bd94b7c0b441a3d107196` | 2026-12-23 11:31 |
| agent-storyboard-gate/SKILL.md | 137 | 9171 | `869c2ff3692495cec7e58095d504407dc0ddc2323a7915b294e114f040df3e72` | 2026-12-23 11:31 |
| animated-story-studio/SKILL.md | 846 | 70195 | `dc45a7f11030fbb055c9ead46224998f7be18dabb16d6bf3361cd37db7eaf387` | 2026-12-23 11:31 |
| animated-story-studio/style_refs/style_ref_1.jpg | - | 344693 | `81c15517d4d6ea130b727154196562bbbf887eeab38c794810f6d0900ffecddb` | 2026-12-23 11:31 |
| animated-story-studio/style_refs/style_ref_2.jpg | - | 393172 | `ad68b27cb0dc61548358e4e93b097deb76b5087bbc8939b1bf28a52fd78c4990` | 2026-12-23 11:31 |
| animated-story-studio/style_refs/style_ref_3.jpg | - | 544913 | `7f718fc3b05a0cd5c6f3713fb74df9bd2c27c02e6deda3ebf653b02baececdb3` | 2026-12-23 11:31 |
| anime-dance-route/SKILL.md | 127 | 8416 | `83ac6e77028d6fc8ba61469b722af99db6395763c9697af7f9140b3fb449fa57` | 2026-12-23 11:31 |
| anti-robotic-natural-motion/SKILL.md | 96 | 6087 | `2e7e7a592075f684bc447cf8447541048a957c5c85850546436e042a08c3a82b` | 2026-12-23 11:31 |
| arabic-ai-voice-pronunciation/EXAMPLES.md | 23 | 2204 | `af708df2d9ac959acfea40a6851b6b77d2e4fc7dddaff913a0661c52cdee43b0` | 2026-12-23 11:31 |
| arabic-ai-voice-pronunciation/SKILL.md | 348 | 23119 | `a55c7af4848d9f1d291bb86e83386029f49655c2438b4d07e5c23d79e9a9a956` | 2026-12-23 11:31 |
| arabic-video-typography/SKILL.md | 165 | 12229 | `70a22fdaab0d0da4154cee652bf3b8236b9594a453c19134765050108bcf7359` | 2026-12-23 11:31 |
| arabic-video-typography/scripts/check_glyphs.py | 36 | 1363 | `318bf0985a2ed1a8e2975bcdc4247aa1400fe8322032803024a24edb3dce5aee` | 2026-12-23 11:31 |
| art-direction/GAP-STUDY.md | 104 | 6332 | `8dff709da0f097e81a8e51d9b7872f481c2abb726de37c38eb4c7a22ac2060b2` | 2026-12-23 11:31 |
| art-direction/references/proportions.ar.md | 104 | 7387 | `2ec86c2ce03200547b80e6670bdc77903c971a758e2f66431e34da6f148e54fa` | 2026-12-23 11:31 |
| art-direction/references/proportions.json | 590 | 14365 | `cdcf31be6db96d19c9476154175e004d04583d81a22f7db58f88367fedee810d` | 2026-12-23 11:31 |
| art-direction/references/proportions.md | 298 | 18460 | `d7e82929a138cfe6689868d1d24a14a072e3f9a5511125363b8c9c3b667d5b00` | 2026-12-23 11:31 |
| art-direction/references/proportions.svg | 52 | 6437 | `109acc66b022ae6ef9913f40d0f329081a3913fb6528d27be92ebf748d8a0f54` | 2026-12-23 11:31 |
| attention-and-curiosity/SKILL.md | 358 | 31172 | `a11274a0fd6a6052dcf915f5088b7b4cc0d66516e0fc3a1dc0a33fed12331823` | 2026-12-23 11:31 |
| audience-persona-per-video/SKILL.md | 142 | 10619 | `358db967cddbf150cd285b869bf000ab508e5802deb76d529cc081aa33a27b4c` | 2026-12-23 11:31 |
| audience-persona-per-video/templates/persona-sheet.md | 39 | 1306 | `49364f98ea4d4b8a04c6fda75c53f3f47622f1983993b662d3c208d0b058cb77` | 2026-12-23 11:31 |
| audio-synthesis-foley/SKILL.md | 77 | 7027 | `1c31db37d282c88e49324031a5140472a72555bf836586c75a2a3fe366b19906` | 2026-12-23 11:31 |
| auto-reframe/SKILL.md | 97 | 8800 | `bbde1d8bd59f47f4d784bf67908a3836cbfe131a8effadfd1716a47a698a8e68` | 2026-12-23 11:31 |
| background-art/SKILL.md | 97 | 5824 | `a690bbf83dbc0be29034cb8f163f786b51c1b0408762e2879346339f8b3912da` | 2026-12-23 11:31 |
| background-art/references/sources.md | 16 | 1468 | `70bcdf59f00e10ccd4c6e3db60857dd55f14ceeca3502ff080070954ca4e9099` | 2026-12-23 11:31 |
| background-motion/SKILL.md | 89 | 5758 | `eff40704e59b64e90da63908f60879e20db9ba646f83787b73143e37a743781a` | 2026-12-23 11:31 |
| background-motion/references/sources.md | 16 | 1468 | `70bcdf59f00e10ccd4c6e3db60857dd55f14ceeca3502ff080070954ca4e9099` | 2026-12-23 11:31 |
| beat-sync-editing/SKILL.md | 132 | 8684 | `e1a3b3a270e4ab48f4216b9083035ea65eb002970cebc89030f5ea4c74eafce4` | 2026-12-23 11:31 |
| bounded-hill-climbing/SKILL.md | 345 | 19251 | `f5001ebfb7b073e1a1659c615889ec9ba650ab36c5d713da4c92a2903f8e4452` | 2026-12-23 11:31 |
| bounded-hill-climbing/harness/hillclimb.py | 465 | 21991 | `75bc5712900ecf3f991ee4d9eba6bcab518efb5ecd2597f56c948ecc550800b4` | 2026-12-23 11:31 |
| bounded-hill-climbing/references/upstream.md | 36 | 5267 | `768f16727ed0a1c077e9fbe259518c13e2187589105fb808b580dc0a8fb81a47` | 2026-12-23 11:31 |
| bounded-hill-climbing/rubrics/edit.json | 83 | 1842 | `e098dc571cb799ed8118c9c5525d7ecc8231d1eeb64cad14c2a4c8614951dfdc` | 2026-12-23 11:31 |
| bounded-hill-climbing/rubrics/idea.json | 212 | 5518 | `eef63d43ece4053612ad4b79d77dae25ffb72a53a1a936e0a9ec3aaf8c3421fb` | 2026-12-23 11:31 |
| bounded-hill-climbing/rubrics/script.json | 112 | 2574 | `b0fe63e20a6745c08d0b24e7c99a6e7fc00e8d8adb944626caa6a14cc794fcb9` | 2026-12-23 11:31 |
| bounded-hill-climbing/rubrics/shotlist.json | 82 | 2068 | `fbf6f80d234ee6ebfbe21429c9b0dc12349f7586ef51ae275a49023f8a3f908c` | 2026-12-23 11:31 |
| bounded-hill-climbing/rubrics/shots.json | 81 | 1899 | `91c5fd7c0f49656e70ced7bc700beb1a17caf68fea3b8fe81d769f04f8eed158` | 2026-12-23 11:31 |
| bounded-hill-climbing/rubrics/thumbnail.json | 72 | 1492 | `96559c9ffc6c86fc769f78cc6957d39bc5beb9d0a9b6c945c331b418c174e676` | 2026-12-23 11:31 |
| bounded-hill-climbing/rubrics/title.json | 73 | 1454 | `3c637d334be3f808fa1670965e692ab457c5f9a53e27814d943a0a0a9d22afd1` | 2026-12-23 11:31 |
| build_manifest.py | 158 | 6650 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-23 11:31 |
| build_rules.py | 158 | 6945 | `8331bd15a378db45d5ea13f374f28aeae1e92658ee9663a64922d9cf6a27cafc` | 2026-12-23 11:31 |
| camera-angles/SKILL.md | 105 | 10660 | `1d6a630b6f645c2ffc864afd63cb184c5812f91151fa0b7cfa3bff5581313c9b` | 2026-12-23 11:31 |
| camera-framing-distribution/SKILL.md | 91 | 5585 | `ba4d3821747615ebc12bcc8f4185dfc3718da2985f5f22028010dfdde75354a6` | 2026-12-23 11:31 |
| cartoon-sound-layers/SKILL.md | 278 | 18930 | `d73cb278b91b26ac41a09b665387686ed9e08e9f8dfd5e04c124f9452f686f52` | 2026-12-23 11:31 |
| cartoon-sound-layers/references/montage-mounting-ffmpeg.md | 108 | 6042 | `8541a01beca9f61b0aba82a68110646e4419151fa5320bb08ce6af1a01878c4b` | 2026-12-23 11:31 |
| cartoon-sound-layers/references/sources-and-ledger.md | 51 | 4206 | `1db81c21ee8c2e19a1ed68e3d7e0279bcfb90e4736e377effee6ad3bd9ac65cc` | 2026-12-23 11:31 |
| character-beauty-law/SKILL.md | 98 | 6187 | `204702c97e43f22c22c154883114d911825d8f282d83952be1f634db5920bcb8` | 2026-12-23 11:31 |
| character-design/SKILL.md | 351 | 27255 | `5936d6bb99e6240ddb563a7d2592cd6df51a06ba4c13fa42a63c15e436ecce91` | 2026-12-23 11:31 |
| character-design/references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-23 11:31 |
| character-rigging/SKILL.md | 288 | 19205 | `99248b7840a97adb0aa3d433298846c025e9cf74315ce71970337174c36264e0` | 2026-12-23 11:31 |
| character-rigging/proof/rig_sheet.jpg | - | 197135 | `20091aef70e6d48f258e7dc1faa4ad65771884f9343ab8d842a9f5b64963de2e` | 2026-12-23 11:31 |
| character-rigging/proof/rig_test.mp4 | - | 1307477 | `c42c3d4334424ac3bc432c2d4f78471fb9be889d228593748be5afa1b6e674e3` | 2026-12-23 11:31 |
| character-rigging/references/sources.md | 17 | 1289 | `6746a69a3a417c9a053bd71802e9e8426081cbb7af7e55558f8e283918023bd3` | 2026-12-23 11:31 |
| character-rigging/scripts/rig_engine.py | 937 | 48827 | `95b566d018f90d5b5bacdd0d77039060902278f406f25af45b46ac0638aae709` | 2026-12-23 11:31 |
| character-rigging/templates/render.mjs | 19 | 976 | `9f518c0f8617a21b1402bc6640bcaf0977fa48c26c456ba0fb3a6621a8dc66cf` | 2026-12-23 11:31 |
| character-rigging/templates/rig-template.html | 175 | 15907 | `aac9a8577f974848373409ef3f5b629cf57b058c2fdc6b2aad8da011252f9a16` | 2026-12-23 11:31 |
| cinematography/SKILL.md | 132 | 12864 | `a8a9481de2c39324cf032dd06dfee4d6b1aca5b9821ce27909db71899a4a534d` | 2026-12-23 11:31 |
| cinematography/evals/evals.json | 24 | 1073 | `f74fa3213e1f18459f54a8d1a47534f5c7ba9d2d9a9008c8fac68c5bab254521` | 2026-12-23 11:31 |
| cinematography/references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-23 11:31 |
| claude-content-team-14/SKILL.md | 106 | 8370 | `44e997524ccca1a6ea023eaa02045b3f88527dbe69596c4b04634fc313010031` | 2026-12-23 11:31 |
| closa-animation-only/SKILL.md | 89 | 6554 | `750f7ac28a08269ffa165abbc40947810c9637c21df94f4788b48df3bb958665` | 2026-12-23 11:31 |
| closa-layers-character-motion/SKILL.md | 125 | 9006 | `1d9370b7ef5b202b558a84a2287fa058a7b1ed93192f371f5bd4945bbbb76257` | 2026-12-23 11:31 |
| colour-and-grade/SKILL.md | 135 | 9789 | `0b366fa3ed8006b617023eaea8f93c2f7eabe82d9b5c913320d4a5756496e1d9` | 2026-12-23 11:31 |
| competitor-stack/SKILL.md | 116 | 15733 | `6b3c3f809dbe7457ffd7b825e86f5f8c12672eb459c8c2dd9c09d0628601306e` | 2026-12-23 11:31 |
| costume-and-wardrobe/SKILL.md | 104 | 7683 | `e424bfe7bb9604842e6791f6621bef5d9d813753cd4de6c985c3e872fd528472` | 2026-12-23 11:31 |
| creative-script/SKILL.md | 127 | 12263 | `0b75a298ae35a8e0d3a800f9503f4318bd7a6f5db44e915b593aaeebd784e77a` | 2026-12-23 11:31 |
| creative-script/evals/evals.json | 25 | 1180 | `8710e52166abd5a54555e6ac3b671d3269016abff6bc56bd371cd5469dd66242` | 2026-12-23 11:31 |
| creative-script/references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-23 11:31 |
| creative-script/references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-23 11:31 |
| creative-script/references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-23 11:31 |
| depth-texture-3d/SKILL.md | 139 | 15882 | `9376929b02405c23807cffb35cd234577ed9f2e867dba8079e0d276827d46371` | 2026-12-23 11:31 |
| drawing-and-colour/SKILL.md | 155 | 14512 | `582ff13d720b0b3fffdb409e20fb7bb62728fca6613bee405531d62bb450a578` | 2026-12-23 11:31 |
| drawing-beauty-proof-gate/SKILL.md | 56 | 3374 | `b2f9dcce6571637d0194b85278566b1d0f6d29f28852409f95ef7f03d409adc7` | 2026-12-23 11:31 |
| dub-localize-en-ar/SKILL.md | 125 | 8297 | `7a87d9a29d13cfae2f35aa046ebdf37d8af0d89ca5af3883fd828d236a9f1c31` | 2026-12-23 11:31 |
| edit-and-rhythm/SKILL.md | 170 | 17014 | `ae188e939096ba5e402245edc8c62c10e11399329f461d0fbcc8725f48aea3a1` | 2026-12-23 11:31 |
| edit-and-rhythm/evals/evals.json | 24 | 997 | `c439076d36391ead8885a5c050159711e0b72da0ea8a13cb1ec98a3005a8098d` | 2026-12-23 11:31 |
| edit-and-rhythm/references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-23 11:31 |
| edit-and-rhythm/references/dead-air.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-23 11:31 |
| egyptian-golden-announcer-voice/SKILL.md | 236 | 15458 | `a096bb54c5fcc2c2536dd961b76efd52a2ab1518c84cf37f52c967f5f864d6e4` | 2026-12-23 11:31 |
| element-distribution/SKILL.md | 95 | 5894 | `cb08e76191b4d03781bb58d91e30ae79a7a3b7aba468e342140fc204e3f13dc5` | 2026-12-23 11:31 |
| element-distribution/references/place-layouts.md | 2 | 137 | `d7af09c4528eb0ae166bea882ce1ab997ee77b9915db3ebc1909a235104dcce9` | 2026-12-23 11:31 |
| emotion-prompt-library/SKILL.md | 72 | 4920 | `a08effc4a9e260da4b23223d5d34f3aba1a0545d1641dfeda43cd8ba1793758c` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotion-prompt-template.md | 27 | 1492 | `7c11800e2710297c8432f6234898299b3324e33799f4a1ec7ee8bf1670458cfe` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/anger.md | 13 | 1160 | `3172d2309311b0e7353f3d13778b8fada2e046df092380216d508da271ad066f` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/awe.md | 13 | 1079 | `4c5ccd6972e9f3a892ea833b8bb180b01ee2ca19dac87812db7d0a858d1fb5a2` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/calm.md | 13 | 1055 | `41cf470a9942b2c5ce5ac6724a082f28530e4a5d6db1aa07efaa8d7771bbe70d` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/determination.md | 13 | 1137 | `94179f29a1f72290d27426732e9b95bbc78a48d669d4cf2c7d6911c04a6835dd` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/disgust.md | 13 | 1036 | `9016ce55ca86da66386a3731fb35760dd8e39cf01b96fb8fd7c896a2a9574e22` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/fear.md | 13 | 1174 | `f1dee395738404821c5a4cfd61947f68d9dd7e9932f9d2e76e68de13a0113d57` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/hope.md | 13 | 1075 | `f09e47f1f36e55bdb11b27b8f389e1dd14f9522faac5f8f48c258753aa3631e7` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/joy.md | 13 | 1125 | `008875c614b03428725a05eaa11c18830ddc7fbb258699f1416874647296a7c7` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/love.md | 13 | 1122 | `d866f405678eec2a89631c53d3401a9455f4dc5d62be50756e63037ce39b1e5b` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/pride.md | 13 | 1073 | `882c02e909b6107fe97cadefd7fd64a4adad202dc26696fd3eb597922a28ba9c` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/sadness.md | 13 | 1083 | `2d48f9882ee653f570c582e2db6ec17494e507cfb05a06b21a0e1303d2bce637` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/shame.md | 13 | 1053 | `0d4fc8bee98872fefefa62c219123535e7cc43bfee60d3c7a563f674d4f05274` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/surprise.md | 13 | 1015 | `cda88a6873d67b5f8c386da2f03d04e81e739466c59a6a7537144d6c32984683` | 2026-12-23 11:31 |
| emotion-prompt-library/references/emotions/tension.md | 13 | 1120 | `ad7fec2fc7cf8e5b982c165c94005779e87d9220c3f47a063def0df1c3daa941` | 2026-12-23 11:31 |
| emotional-voice-storytelling/EXAMPLE.md | 19 | 2044 | `947cb7202764df2ac9aafca274a0814feb74e0086114c1b486db0517c896b088` | 2026-12-23 11:31 |
| emotional-voice-storytelling/SKILL.md | 394 | 33332 | `907339364e2efc115eb71934b330ee1ec4f61a1f20a33af232f3227e7129fb88` | 2026-12-23 11:31 |
| explainer-motion-graphics/SKILL.md | 85 | 7709 | `3021603ea6df9ff6f60e8fc3d2186de1950ee44cee71bb07be7221f01379d1f3` | 2026-12-23 11:31 |
| explainer-motion-graphics/assets/contact-sheet-14-scenes.jpg | - | 243055 | `0abf77f49e8ddd9617be6a7c0054f8e39a9447f0ccce343f6099f1da48d5827e` | 2026-12-23 11:31 |
| explainer-motion-graphics/assets/glass-topic-channel-proof.jpg | - | 212913 | `55f0892b61a1b1d5834cdea0152fef4e2c74bd66c1db5b39112f30a5819c2195` | 2026-12-23 11:31 |
| explainer-motion-graphics/references/premium-glass-channel-style-spec.md | 62 | 3899 | `8c121e200607013d2dccd222c7b124b980fed384700dbd2345b0ff840208bffd` | 2026-12-23 11:31 |
| explainer-motion-graphics/templates/kafka-glass-channel-scenes.js | 360 | 30212 | `78972a7d5aab333dd71050e750ca75f2c6ae2a591ab15dfbb1dd785307950558` | 2026-12-23 11:31 |
| faces-expressions/SKILL.md | 115 | 7274 | `ab8a35b88ff163a0959625801d9e5d0f52070a66d92218d253f95886e8de7210` | 2026-12-23 11:31 |
| faces-expressions/references/sources.md | 16 | 1468 | `70bcdf59f00e10ccd4c6e3db60857dd55f14ceeca3502ff080070954ca4e9099` | 2026-12-23 11:31 |
| film-style-library-99/CATALOG.md | 149 | 6192 | `1cd384ffaef4c27d771f35ed38e3dd0ba634c1222d772adcc435cca14b543950` | 2026-12-23 11:31 |
| film-style-library-99/SKILL.md | 79 | 8496 | `2f7fe5e40d53a97af07ef344ec8ff6ad8e3b8edc30faabaff095a4d23a8485f1` | 2026-12-23 11:31 |
| fine-arts-character-drawing/SKILL.md | 711 | 45303 | `b1587c0d8d85afb5719a35e414f91daeffe212ed4608dbb4578c0116ef750a88` | 2026-12-23 11:31 |
| flow-automation-guardrails/SKILL.md | 150 | 10138 | `1958f28d29b628c94a5e99b3b56d4d4a2c82d9ee1ff0cea575e547883b1ba41c` | 2026-12-23 11:31 |
| frame-layout/SKILL.md | 85 | 9851 | `6fc5e70dc6900a7a939a69751e404f0bf455a27d7e9e9fdc7b728b0d742f7034` | 2026-12-23 11:31 |
| full-cartoon-film-rehook-system/SKILL.md | 365 | 23711 | `0ae80ce2d8de7deb54b32bd19332e7c5ff1c559d32e2fb9d46ba940b9f64e18e` | 2026-12-23 11:31 |
| full-cartoon-film-rehook-system/references/rehook-taxonomy.md | 91 | 9481 | `883e733172cef7a0c885c1c6015d274ae3183b106c10be4fa0d472da99ee1b34` | 2026-12-23 11:31 |
| full-cartoon-film-rehook-system/references/templates-and-qc.md | 140 | 7845 | `0b1e6f209bf9c040199f99c58c1c769b6d2b0feeb7d1db22ad60c3086c01fadc` | 2026-12-23 11:31 |
| full-cartoon-film-rehook-system/references/worked-example-thoughts-city.md | 69 | 9177 | `399542be3d7353c2b247819fec9a0d8abe82f1f9f0211ca5d6010ec725ecc8f0` | 2026-12-23 11:31 |
| gate_rules.src.json | 1149 | 57521 | `83cb687f44b5d634740324409a5f7c8273ee4ea329d1dda6c69711313cc96b82` | 2026-12-23 11:31 |
| highlight-mining/SKILL.md | 144 | 13423 | `45dc0cfc3b92e95ec35f98a2c089d56d17c7bbe4b89065209e7326c109ccbc66` | 2026-12-23 11:31 |
| hollywood-camera-movement/SKILL.md | 207 | 12309 | `6bf3a3168f92ca44caed1c86659ca2a9ad8ce931379564f65cc2ad8799ce5333` | 2026-12-23 11:31 |
| hollywood-camera-movement/references/fake-3d-parallax.md | 59 | 3077 | `80c4e113e8db86fe34b8aae096d9ee2422f9c9059bf686e2a29e76e4d85e21dd` | 2026-12-23 11:31 |
| hollywood-camera-movement/references/genre-recipes.md | 77 | 3497 | `dbde4045d9205a5de6ea719f2e50dd3fe17c40d6d7195cd7c909daee9d6aa529` | 2026-12-23 11:31 |
| hollywood-camera-movement/references/movement-catalogue.md | 73 | 3878 | `555589db1942c9e4209ad4af4b2ebe770b9fc7c9cc8a8a988e7516b41d1ac37a` | 2026-12-23 11:31 |
| hollywood-camera-movement/references/sources-100.md | 139 | 19931 | `5e0532e44db85c94b11f849802ac6832548004f62fe38be1441c9eecfab21453` | 2026-12-23 11:31 |
| hollywood-camera-movement/references/viral-advisor-critique.md | 43 | 2563 | `09b4109d29b9e7ff33f84a27cfaa883d6f2b2050e61bc5f3c4f4bb92b01ef13b` | 2026-12-23 11:31 |
| hollywood-camera-movement/references/worked-examples.md | 21 | 1124 | `f888761f7cf8aa167ddee672ab96498e86d0fb25fdf79b6a3690a7c990a8b483` | 2026-12-23 11:31 |
| hollywood-camera-movement/scripts/camera_moves.py | 305 | 14087 | `dbfbac2b622136fca64ace05a741007fc43a6d968332dbf0753c8b10367a0b10` | 2026-12-23 11:31 |
| hollywood-story-craft/SKILL.md | 109 | 11355 | `605897bc91a0dd94cbd17e67dd79e64c53860e29f79d620ece5a93f0a0ff33c9` | 2026-12-23 11:31 |
| hook-taxonomy-mandatory/SKILL.md | 312 | 18564 | `15c77bd942fd7f286c3b757f256a459d49f067535774cd8cb547cb120ae60563` | 2026-12-23 11:31 |
| incomplete-list-open-loop/SKILL.md | 71 | 4393 | `66abd346fe73a02e8e4be952f934a049fc7bfd393fbf167bf6dfc93753829927` | 2026-12-23 11:31 |
| keyword-outlier-recommendations/SKILL.md | 103 | 6344 | `6b9a0fc0e90dcc9e113cd308f11032a7ddefbaef9c2555a1ece0b883209721d2` | 2026-12-23 11:31 |
| keyword-outlier-recommendations/scripts/keyword_score.py | 94 | 3734 | `ffcecd291a5f9cb32f2a23c038da4d2792b35084a9fc54aedbbce3b7f4b4a9bd` | 2026-12-23 11:31 |
| kids-colour/SKILL.md | 94 | 10225 | `559ae2365734f24d94ad7825aa18d14e328238b8b8e3a8017a534503cfb82ad8` | 2026-12-23 11:31 |
| kids-story-structure/SKILL.md | 76 | 6612 | `0f5fda53aa68861a675acce548264f01df95e44603ba9279c129e4da21eda06f` | 2026-12-23 11:31 |
| legendary-viral-shorts/EXAMPLE.md | 72 | 3935 | `d1b218aab43a16d45737d1aa84231b4c3e4388c83c22b93b5800297978c6cce7` | 2026-12-23 11:31 |
| legendary-viral-shorts/SKILL.md | 362 | 29159 | `f3aad47eebcd7ecb0eeb3c84079d6ec10747d22177ad56e2ed83cb042c046180` | 2026-12-23 11:31 |
| lighting/SKILL.md | 111 | 9798 | `6f3ce08165f01816b0f5e3b2aa886551e45fa31edbdf3f1408e4d6812b8c1566` | 2026-12-23 11:31 |
| marketing-and-distribution/SKILL.md | 90 | 13410 | `125455ec9a64b8a55d1f2d9784f427ed01170b6e82d7e8b0ca55ee811b2057d4` | 2026-12-23 11:31 |
| masha-engagement-deconstruction/SKILL.md | 107 | 14195 | `b917b7f40e09abff0f4a31e5eccb8498a54e41d38eb63dfdfa9c583b59ea07da` | 2026-12-23 11:31 |
| montage-editing/SKILL.md | 227 | 12547 | `2c3aede3bae1372d3bdc26f1a20dbafd1cf0327e21c9b40fdd2fb9de5f8de235` | 2026-12-23 11:31 |
| montage-editing/references/montage-types.md | 42 | 2088 | `6ec6dd9aacdf2abf8e278a11fa7ee8113c4e2b34267f8a27463bd7ef09f23a38` | 2026-12-23 11:31 |
| montage-editing/references/sources.md | 52 | 3894 | `24e450396537a4bede27fcf6fd9d8023ac78f2344165125459d0ec6ccbd8b6a5` | 2026-12-23 11:31 |
| montage-editing/scripts/audit_edit.py | 70 | 3087 | `9493127aaa7ca42ac714f06ed09547415c8e7e4bac007088993f78ff8cefbeea` | 2026-12-23 11:31 |
| montage-editing/templates/edl-template.md | 27 | 1254 | `98f22f2c16ea13e39edf234bb9da3d490a140f69d663fac5fed295f9f1c25a18` | 2026-12-23 11:31 |
| mounayri-content-engine/SKILL.md | 118 | 8108 | `9fb2c90076aba0a7733172e374f714f99c789629dfc1fa9306fe0a91727bc03f` | 2026-12-23 11:31 |
| movement-and-animation/SKILL.md | 186 | 18526 | `36fe4ecbf6f4b52936c43ab31e2257e828beae832c736436b6bcd208532ad6bc` | 2026-12-23 11:31 |
| movement-and-animation/evals/evals.json | 24 | 966 | `bbe248bdbf80effeb3466024437eabcfbd2c15e4053e9cd777ea93f64b8bf3b7` | 2026-12-23 11:31 |
| movement-and-animation/references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-23 11:31 |
| movement-and-animation/references/motion-levers.md | 23 | 1417 | `584e6b07cce74c3016943beb372fb6a2c0ea2093262139b76bab5edb6c360d67` | 2026-12-23 11:31 |
| narration-measured-cuts/SKILL.md | 132 | 8702 | `f534b937c6169025630003c27ab5c051eecd842b46d1a8eaab2a65bb69c31d5d` | 2026-12-23 11:31 |
| natural-colour-palettes/SKILL.md | 88 | 6217 | `3a30c67d4a85dc3eec4f2ad5e57cf971983f9df83c7a21729c3e118d2d4a2972` | 2026-12-23 11:31 |
| natural-colour-palettes/references/palette-families.md | 120 | 6404 | `70134a3a08c4ffbcbd5b7a18cc4fd3cc1401f94a51c082d46b32490624880a98` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/SKILL.md | 138 | 9715 | `5b20a117dec2ef4e6c2befdaa9642a0475efa4138fee743b5c2a0cc778fc0386` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/DIALOGUE_SCRIPT_SHORT.md | 24 | 1497 | `ddc5f632dd588d515f73ba6d366302cee2fafca2f3d7ce812eeb26df8dffd1ba` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/LOCKS.md | 27 | 1886 | `e88c7f23716ab845c0ce9d9b3634d56df7278c771395300e07b7d6425e6841f9` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/QC.md | 33 | 1961 | `8e8e306aee38a544081033c07a4572bb784b829a1c8962928e213cbf465691cd` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/SCRIPT.md | 129 | 6430 | `9daf9481efcfe34dc945ed11084c9d49e3ba251aef598398804ee8c158eaa447` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/SHOTLIST.md | 154 | 19231 | `81568dd4c94e91f0db2d08f55409036738e5c5af1560374b9230b19d3990f909` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/STAGE0_AND_HOOKS.md | 64 | 4042 | `f31dd456a1d5dfb44fd6f04bebff2d1a94f957c56c81837b76563d68cf703563` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/proof/character_lineup.png | - | 294511 | `dd15865eb8cca637fa2bc90519a99c78a2fb5531054d1004d393f2fdecce447a` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/proof/frame1_start_interview.png | - | 90676 | `3abd502606030e25b50f198205273443fd8985d058b286a57a9ecd4ed17b361f` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/proof/frame2_bus_cone_hat.png | - | 109748 | `31978272f992921b62933eb3727ec39e54d1204f7b9a4731f3224253262f529a` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/proof/frame3_goodnight_street.png | - | 126636 | `eeb15d3c5655e0924e4891e036d804d18faf7a48ee7b04d7b7f37f7daf499a9c` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/proof/qc_168px_grayscale.png | - | 63996 | `fd7424f26d13df35595a6fec6734d4ce39b905bb2548e68012f4fde8ae0ca4ab` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/examples/thoughts-city/shotlist.json | 1965 | 46707 | `df952f0bcdb20a7f547e9ca98da18fb020541b64759a10b1631b38bf1d7b4df9` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/references/character-traits-hair.md | 77 | 7367 | `6f6465a1131cc6b1bb93a687c8df391ca340918ecff433decb79027de1c73741` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/references/directing-camera.md | 44 | 2583 | `152cca8eaa315e00d53483760754f2f8584eef0b847f721399652ceab8392f1b` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/references/locks-and-palette.md | 47 | 2570 | `256fdf2572072b3241c7c4260136fe280232881a7f06f010f2cacf601ec1b591` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/references/movement-library.md | 32 | 2293 | `b18666a1b920237e5165dcc7e30252c200adaa53dc22932f524969de40467659` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/references/production-qc.md | 50 | 2947 | `a36648bcb736ed35c7f94862c9ba16c31f7a1dda2789ebf96f2a634d46607e55` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/references/story-engine.md | 93 | 5468 | `eba7b7e940314add21d89e2f86cf7e34b355ca2560f0fbc3a2b2fcd24fa17cd3` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/scripts/render_proof.py | 171 | 10376 | `56c38a4a4738fdae451b0e14b5d56d887630872f71f2bbfd506aeef3c24f203a` | 2026-12-23 11:31 |
| notanextra-whatif-story-engine/scripts/validate_package.py | 46 | 3021 | `8a66621b8c552a6758d110fe36115d4a91e29a4d68c4501ade1872d5033d4597` | 2026-12-23 11:31 |
| own-asset-clipper/SKILL.md | 127 | 8556 | `af5afae40718121895b2fa70f7c0688aa1c3597db165cbc938339c3da3ea88ed` | 2026-12-23 11:31 |
| pairwise-qa-gate/SKILL.md | 127 | 8432 | `265277018857c2441c018680029c18d1ac66d04526a80237325871e59c54bf7b` | 2026-12-23 11:31 |
| palette-and-costume-casting/SKILL.md | 457 | 30663 | `0a964b0b432051d6f8a3e4a3be9da2cc069ab5d24a885f229ac876187cb9f5ab` | 2026-12-23 11:31 |
| palette-and-costume-casting/references/costume-casting.md | 108 | 6518 | `93a1e3a784b478750d4bc7b2d593d60678357e03cc9cfa1a92afff916a265c39` | 2026-12-23 11:31 |
| palette-and-costume-casting/references/palette-families.md | 120 | 6192 | `250af772e48295793212bb9a69663ecad50198a545ff59aee9934e27236ad554` | 2026-12-23 11:31 |
| palette-and-costume-casting/references/tournament-and-gate.md | 114 | 5457 | `612312c6fd590cb2ed2b703505490a29ee0c5487e9f38aeafa9bd8746e389d5c` | 2026-12-23 11:31 |
| palette-and-costume-casting/references/worked-example-thoughts-city.md | 121 | 7380 | `c682e4f4fd0010d5ef3a6523ec8b1f07411db4e1de1c2147fdff31b7986e939d` | 2026-12-23 11:31 |
| performance-and-emotion/SKILL.md | 107 | 12805 | `31f45d0be976f3e1a1901f4d62be8286d97ca2c45daa624dbcebc784f03aaeb3` | 2026-12-23 11:31 |
| pixar-grade-motion-craft/SKILL.md | 150 | 9900 | `13ad98f7e76fd562cf59b22fe5ec8c221a1167ace619aba5c1cf43e27340a662` | 2026-12-23 11:31 |
| platform-text-safe-zones/SKILL.md | 143 | 10436 | `4f1e882725c37eb7892c6c1a1d9ea83a100a70ee684b67250d8b0d961bb56c18` | 2026-12-23 11:31 |
| platform-text-safe-zones/qc_safe_zones.py | 57 | 3299 | `bc5155985dcf8a07d05b07ff9832ad055e88e40db694e5f7ed372426559c5bd9` | 2026-12-23 11:31 |
| platform-text-safe-zones/templates/safe-zone-master-1080x1920.svg | 1 | 1303 | `6923ca3b3fc1f58cd4aa4524ebfc516313ddb4bb26d3772777bdffa61bc54583` | 2026-12-23 11:31 |
| platform-text-safe-zones/templates/safe-zone-meta-1080x1920.svg | 1 | 793 | `7290d99f3a33896237171129b521802a06a15a04bd512afc3b97cfbecdea4d86` | 2026-12-23 11:31 |
| platform-text-safe-zones/templates/safe-zone-tiktok-1080x1920.svg | 1 | 799 | `93aa4eb5a16891d6c4b73204335ceb6c2fa38f32f5b4eda64c848c9ead92183b` | 2026-12-23 11:31 |
| platform-text-safe-zones/templates/safe-zone-youtube-1080x1920.svg | 1 | 724 | `110216f77db735a194a3ead0b4851c86eec334f164bbf53da1ff8697492afff5` | 2026-12-23 11:31 |
| presentation-opening-video/SKILL.md | 88 | 7597 | `cc7cbc8319ae40ef26b4c79d652be4e66649a988ca73a3086751f39dad0431d6` | 2026-12-23 11:31 |
| product-3d-modeling/SKILL.md | 192 | 12661 | `21c53e615b103fbea51443bb63a3e15d64bb636c5014b91a76d0d02c732dfc8f` | 2026-12-23 11:31 |
| production-design/SKILL.md | 102 | 9699 | `932a0fbc8e066f1a3af469efff73dfebb5be42e4b0c53ffe3a6268c31dd69fa5` | 2026-12-23 11:31 |
| production-design/references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-23 11:31 |
| professional-montage-editing/SKILL.md | 136 | 8321 | `9ec167bd9ae9fc52b19342d9f21b27065ea2b6629d413b92153d48ca27d2775f` | 2026-12-23 11:31 |
| professional-montage-editing/references/edl-and-qc.md | 45 | 2013 | `0e51697f036d1473bef15e35b43be2138911bf864f56b14cf4776bf324907ed6` | 2026-12-23 11:31 |
| professional-rig-anatomy/SKILL.md | 187 | 12137 | `22b89f1ce11aba5352ee8090d053e97ef8d1c55a716553e8da074d1b089e00ef` | 2026-12-23 11:31 |
| qa-gate/SKILL.md | 64 | 5638 | `03cc46539568d9bcda2501fc7cb658d18b5bf3cb2dc7f21c6456cf17e109c0f1` | 2026-12-23 11:31 |
| qa-gate/check.py | 60 | 2736 | `e8f41e27ab4670d2b9e40d6be82c252d6f38a1e432f78daef2dfe37826fd4d6b` | 2026-12-23 11:31 |
| qa-gate/evals/evals.json | 24 | 890 | `d92e38027c42b4329e77b7b2db85b956605205a233b1dee2ec0df2ac82b90145` | 2026-12-23 11:31 |
| qa-gate/references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-23 11:31 |
| quran-and-hadith/SKILL.md | 119 | 10927 | `5a41d01dac13d7ab7a1fc19363ee65b7126fdafadb9a51569b5dc19d2cf0a875` | 2026-12-23 11:31 |
| reference-image-pull/.gitignore | 1 | 14 | `4d56952b0fb13bf8f9b6c13a6d4c34a075bac3af447636a1df4335d7576e2f97` | 2026-12-23 11:31 |
| reference-image-pull/SKILL.md | 227 | 11730 | `1954ff0a7164c71798e3b697825e9b503c4aa2e68e4f3191ff74a67852832707` | 2026-12-23 11:31 |
| reference-image-pull/TEST-REPORT.md | 112 | 6461 | `a2941e7e0e5b29abcafdfc7ef04f5be814d30da9f7a6c703eda50ab23a059363` | 2026-12-23 11:31 |
| reference-image-pull/package-lock.json | 1005 | 35733 | `6aef1a6018430a8f2c89459d71e57525fc0734f1aedc8a220cef56bd8c006f5e` | 2026-12-23 11:31 |
| reference-image-pull/package.json | 5 | 61 | `c7ff503e95b988e213a85347b8ddabdc1f8bd770dde4e5ee71b39f00e655119b` | 2026-12-23 11:31 |
| reference-image-pull/pull.py | 613 | 26278 | `9bfc7686bbb8ac99ec931c7f987362b65a192522a633246dba62805ac5d903e3` | 2026-12-23 11:31 |
| reference-image-pull/shot.mjs | 209 | 8407 | `254d7dedd9aae347488cdfccaea344f033a4fe8f7f07ac2aefd67ef0b0ab1d58` | 2026-12-23 11:31 |
| reference-match-quality-gate/SKILL.md | 57 | 3561 | `34322035b8933ab862b9d6653164a66e382af1711411314af398da35bce7b1ed` | 2026-12-23 11:31 |
| references/README.md | 70 | 4619 | `6ca4b8a9e0cf63d30c1cc2d951aa57d97f3ee6d9b542a2468d27b0ed8c3446af` | 2026-12-23 11:31 |
| render-pipeline/SKILL.md | 144 | 8812 | `19f5a2ce62da0853a5265732fc01ea00917897fc828d8446188f6d6f84e0697b` | 2026-12-23 11:31 |
| retention-by-action/SKILL.md | 128 | 8743 | `8113dd2478f0f10314f6b05aa2a140dc8321818ddc3ea71eb918976e407ec350` | 2026-12-23 11:31 |
| rich-scenic-backgrounds/SKILL.md | 87 | 5959 | `b0d73c1e2bba0dfcd7ff75fec938f76d780e3b0075c6f32891a367a636e7a8d7` | 2026-12-23 11:31 |
| ricksclips-color-and-light/COVERAGE.md | 23 | 1880 | `e151a921214cc25401532a19dc5bd559e4a4948d2af154d377de38bc218575c5` | 2026-12-23 11:31 |
| ricksclips-color-and-light/LICENSE-WinkLore.txt | 21 | 1065 | `54b77095bfbe68af32e6bd4db516a0b543e668a38c565c5ea165abf45745778d` | 2026-12-23 11:31 |
| ricksclips-color-and-light/SKILL.md | 112 | 8424 | `ef45c6d0a8fdbf642149e2bae59e25c8657c4e20cf6e966b86cac51d7988a7ca` | 2026-12-23 11:31 |
| ricksclips-color-and-light/color-proof-before-after.png | - | 33753 | `6bffe3ff0b9093364e927a9447f2cd5c43d68006af1915f8ac0479c5a241654e` | 2026-12-23 11:31 |
| roblox-story-system/SKILL.md | 135 | 16752 | `3ad8c47e1259c1c99b97893c59108fa354b61f19f28397fbc6d1f60bdfebf925` | 2026-12-23 11:31 |
| rules.json | 6151 | 287393 | `a9c80a79639233363af39c8c1c05fb43b14f11c00ff884faccac09556ccca73a` | 2026-12-23 11:32 |
| safety-and-ethics/SKILL.md | 82 | 7105 | `9009f2df75891c655bfb3ce8980fd19852f9cd693be32b0d13f3fb2c4895845a` | 2026-12-23 11:31 |
| scene-composition/SKILL.md | 98 | 6231 | `3d89f14ff7f180065c97f64b2f4be161721c95592489f115db5be2612ef549f8` | 2026-12-23 11:31 |
| scene-composition/references/sources.md | 16 | 1468 | `70bcdf59f00e10ccd4c6e3db60857dd55f14ceeca3502ff080070954ca4e9099` | 2026-12-23 11:31 |
| scene-description/SKILL.md | 135 | 11524 | `c8e423cc00a5cac51855ef412a3e5fb781fa35bd3b60191a25b4a0e11a0a2479` | 2026-12-23 11:31 |
| search-demand/SKILL.md | 211 | 18837 | `a23299a67542036db0d29b9cad52648bb247d4b861ddefa72578ea0d514f9201` | 2026-12-23 11:31 |
| search-demand/pull_search_demand.py | 405 | 17209 | `ae31369ebd8544599ffae3b17669d150667baa82c872526cae224ca5cace8978` | 2026-12-23 11:31 |
| sentence-to-image/SKILL.md | 202 | 16158 | `57a86d3183b93ff5820caeac42356ae1d12bbef5daa55fb71a00e2f1a276102c` | 2026-12-23 11:31 |
| sentence-to-image/SOURCES.md | 116 | 17282 | `ffcb3e8500b3252649dcae8230a5f35b7a9b49cabd409d421b13486586e3de11` | 2026-12-23 11:31 |
| sentence-to-image/examples/bkam/ANSWER_KEY.md | 16 | 1432 | `cd7375db1a176a563856343865dc71f91919ae98d0205ffddbe56aa0b34d50ff` | 2026-12-23 11:31 |
| sentence-to-image/examples/bkam/MUTE_READ.md | 125 | 6420 | `65242947e1e15a025033414fd39ea8f6ab75f2fddc7f4b05f729f6682fd4c515` | 2026-12-23 11:31 |
| sentence-to-image/examples/bkam/PROMPTS.md | 271 | 23310 | `787e42eba5eb9abf5aff0b14bae7546ee6424e9c7d6076b60dc628470c115a8e` | 2026-12-23 11:31 |
| sentence-to-image/examples/bkam/README.md | 94 | 5814 | `f16ff305fa43d37d86e83197aba4e15b08ad54f6e15774a2d7bc4c08cbefd912` | 2026-12-23 11:31 |
| sentence-to-image/examples/bkam/build_frames.py | 371 | 26324 | `fae8a85a57b879dfade7a655a35dfb75682b40264d863f7230ecc43c220ff001` | 2026-12-23 11:31 |
| sentence-to-image/examples/bkam/frames.json | 865 | 47808 | `337a5a33d1664f7d8b6b8b258df12334ae57f752309d4ec4c1388c5310afdfbb` | 2026-12-23 11:31 |
| sentence-to-image/examples/bkam/proof/s01b_fear_grip.jpg | - | 328741 | `6541678304cf2f18382d9b84105f9eefb9393fe23a88f618216ce5828307b2a9` | 2026-12-23 11:31 |
| sentence-to-image/examples/bkam/proof/s08a_price_away.jpg | - | 312013 | `52d006ea8565860e84b8bb7557d834d25ea27d2de09b66d185092d611b02201e` | 2026-12-23 11:31 |
| sentence-to-image/scripts/check_frames.py | 194 | 8111 | `d93cb37a373d005e1c2f894a9699f2ae0da49af698b7009ceacaed798903e919` | 2026-12-23 11:31 |
| shared-video-craft/SKILL.md | 66 | 6042 | `bd8269ec4b1eab9377b25b7f6e9a5592c5cd35f1933eca3dc3126e5f0fae7ab0` | 2026-12-23 11:31 |
| shorts-playbook/SKILL.md | 127 | 18604 | `1734b1f5278cbd36cbdd3013dbccaa64334babec59f6845b25fc51b8455411e9` | 2026-12-23 11:31 |
| shorts-stuck-diagnosis/SKILL.md | 183 | 12815 | `9235def9b555e6f30c0c7b6e7f583fc5fb4e046f68594aae00ae345680769ff9` | 2026-12-23 11:31 |
| sir-al-ishraq/SKILL.md | 334 | 37365 | `c192050b8e2c9698b3505c5d335e4aa1335bfdea24d3b01a9232543b21cc54f3` | 2026-12-23 11:31 |
| sound-and-music/SKILL.md | 124 | 11362 | `a0ebc8d781179eda7a64ee4b75dbb4ccd1beced11940faaf5a5dedb00dc3575c` | 2026-12-23 11:31 |
| sound-and-music/evals/evals.json | 24 | 1002 | `79e1fb1def6d73fc49eeae0244414f7725265439329533146ec74287e53c866e` | 2026-12-23 11:31 |
| sound-and-music/references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-23 11:31 |
| sound-library-sfx/SKILL.md | 129 | 7807 | `811629e241d1fb66fecc17d50904d47943818d87402f45e959e13ffac0d15a5e` | 2026-12-23 11:31 |
| sound-library-sfx/catalog.json | 1351 | 43682 | `f089d0b789e9d2645a0b6489ae94bd23057b65ce9c03ae5f418df5732a4d0da8` | 2026-12-23 11:31 |
| sound-library-sfx/references/sources-evaluated.md | 37 | 3382 | `ba821052404514fc164c45582b5812b7d95b9198726073f0c8330f4419d45e0c` | 2026-12-23 11:31 |
| sound-library-sfx/references/taxonomy-ar-en.md | 26 | 1678 | `884564074f677fb00146f5256e45b6dec6b8ebee23924bd200a349e4fceda231` | 2026-12-23 11:31 |
| sound-library-sfx/scripts/fetch_sound.py | 73 | 4153 | `c7a2fbb897c7f63cf57c9810f728299f92a4a1895b2807118b7a835012a1e1e8` | 2026-12-23 11:31 |
| sound-library-sfx/scripts/mix_layers.py | 70 | 4077 | `0d02a1fa5079bb324a735adb16ac95e0b9f954453430f0fd8d24b2fd6bae7854` | 2026-12-23 11:31 |
| sound-library-sfx/scripts/search_sounds.py | 22 | 1028 | `3caac705e97a8a874511d6bd298da8ded05cb324d6b382c0cf98b0d19f0939d3` | 2026-12-23 11:31 |
| sound-library-sfx/scripts/synth_library.py | 190 | 14055 | `92e9ea027379eb42cfed67268b7984684214b93d666c2223da0e23e5a284383c` | 2026-12-23 11:31 |
| story-and-hook/SKILL.md | 262 | 57823 | `ca66793177e62d701bdb53a151c631b62ba2c645b949d242fafadeb8ab75060d` | 2026-12-23 11:31 |
| story-and-hook/evals/evals.json | 24 | 1028 | `52d8367dca855e70a06e538936b145656ccf2b2cdcd1a0033478ec65fd9d0585` | 2026-12-23 11:31 |
| story-and-hook/references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-23 11:31 |
| story-and-hook/references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-23 11:31 |
| story-excitement/SKILL.md | 286 | 19982 | `a9c37cbd3a0a05809eeb6346d48df1ffe808bc1d83d52f9a281edaebc15fb8e0` | 2026-12-23 11:31 |
| story-excitement/references/global-story-sources.md | 247 | 26263 | `db41d2de415e4693e437857ff7ec76cff34889f713d7f47bd33024443d2cb12a` | 2026-12-23 11:31 |
| story-excitement/references/quranic-devices.md | 160 | 8100 | `bd1cdbbe987589f13095540cce8727ae0b59492e3f0fb761afc165cd99d2e318` | 2026-12-23 11:31 |
| story-excitement/references/true-story-inspiration.md | 86 | 4602 | `76fd39429072029316e3851b524915cbb7bbc4f6f386b497de49813db4ad1cc3` | 2026-12-23 11:31 |
| story-idea-generation/SKILL.md | 488 | 43918 | `d5a65cefe6ecb28107c92c669e3e3e6c308bdc73dc28614358c1b42d1e2dcb77` | 2026-12-23 11:31 |
| story-voice-casting/SKILL.md | 610 | 35839 | `53bca226722ca4b8386bed0d3e58e3ec3e4c7fc62549ea379ce0a5475dcb49c7` | 2026-12-23 11:31 |
| story-voice-casting/references/audition-and-measurement.md | 120 | 6715 | `75831bc928503e54b5a1bbb39849ca41a7e5c6097984ce0a4e2fc47da1396fc7` | 2026-12-23 11:31 |
| story-voice-casting/references/casting-profiles.md | 109 | 7263 | `63f3a846cbd81355eb303063913e4b622b99d48e69dc24e1223a5873613bd5f9` | 2026-12-23 11:31 |
| story-voice-casting/references/thoughts-city-casting.md | 139 | 9836 | `90f2798c98d989c8d25147ca6e35e1a39c9d5d24f0b879d8320158c3bbc73ec9` | 2026-12-23 11:31 |
| studio-standard/SKILL.md | 174 | 27017 | `3ce87ccf1a7b1ce671f9de553e262669b5463204f9bf1a9f7572895bcf220c5c` | 2026-12-23 11:31 |
| studio-standard/evals/evals.json | 24 | 1151 | `34f908a0f877ecf79f3ad88111ea639bcdfffaa86c346c2e3a41e47387135785` | 2026-12-23 11:31 |
| studio-standard/references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-23 11:31 |
| studio-standard/references/evidence-tags.md | 57 | 3837 | `ca0a8fbf87efe27ae1882907c979c6cefb93ca1a51e31310beb8d86b7f935d5c` | 2026-12-23 11:31 |
| studio-standard/references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-23 11:31 |
| success-factors/SKILL.md | 215 | 16380 | `8e536fed85b321624499a0a8dd72f4443860863218574593b35b0027e28a8997` | 2026-12-23 11:31 |
| success-factors/evals/evals.json | 24 | 961 | `da1774bf55493f38c744f172e66253817daf457a9abc575e97d4a7bd9f965e6e` | 2026-12-23 11:31 |
| success-factors/references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-23 11:31 |
| symptom-cause-fix-diagnostics/SKILL.md | 292 | 16060 | `f87dca7a37238ab58941bc50a004d9b27bdc3b49dc1226c64103c731e28cf1f1` | 2026-12-23 11:31 |
| titan-business-growth/SKILL.md | 227 | 18321 | `2c7e73d4fef4d0bb00aeacf63c60dedf2e721b41a65900385e75d882466a3dba` | 2026-12-23 11:31 |
| titan-business-growth/briefs/shorts-studio.brief.json | 325 | 16295 | `14a4b916cede2298520c9714d424affb79093abcf5705ea051ea625f6329490b` | 2026-12-23 11:31 |
| titan-business-growth/film_handoff.py | 101 | 4616 | `b019e8a8c4ef08e4bcb143e0c9c7b6c38f2fdc5f11b099436a6df63a5781122c` | 2026-12-23 11:31 |
| titan-business-growth/generate.py | 614 | 27702 | `f22e67e9bcd049900ca470b8c5e4def4ea2ab8503c1933514d530f7fec59b91c` | 2026-12-23 11:31 |
| titan-business-growth/references/attention-and-content.md | 98 | 5946 | `7736bf96db8741ec710a06ee9fe21722d0b9c6e552b900062acb4128c51dd5d7` | 2026-12-23 11:31 |
| titan-business-growth/references/hooks-and-angles.md | 84 | 5232 | `8286608a0bc9920081d5a483cf8bf50538c0cd784b88ae00a51003f0094e8b3a` | 2026-12-23 11:31 |
| titan-business-growth/references/landing-page-copy.md | 81 | 4984 | `86c5e88c6cf2d22c72c2e71f2d0d5e895c6326f14bcfb7340dc81865ffeccc44` | 2026-12-23 11:31 |
| titan-business-growth/references/market-and-competitor-audit.md | 123 | 6167 | `9b0d45be6854914c95249f6c24e0250b0af4457d21eaff7a7822dc6d5f353611` | 2026-12-23 11:31 |
| titan-business-growth/references/objection-handling.md | 71 | 4942 | `c45aafd7ac415e53fedbe61dbbd9bf2a1dfb8a3db9ff6d933beb628c6bf0cad7` | 2026-12-23 11:31 |
| titan-business-growth/references/offer-construction.md | 112 | 6725 | `a0489f257b48d9dc138d960b5f6da365db469a4adf1052927252263bb3ca5ee0` | 2026-12-23 11:31 |
| titan-business-growth/references/output-format.md | 127 | 6303 | `ee6889d50b9c4ddcbde174514d46768d7a7adf3ea9086260dcf179f1ea254cb6` | 2026-12-23 11:31 |
| titan-business-growth/references/pricing-and-guarantees.md | 94 | 6315 | `4fa525b88a78c07040130728fb94574b47b37f24903ba682f5b74d275c85729c` | 2026-12-23 11:31 |
| trend-idea-mining/SKILL.md | 124 | 10489 | `e9c1f9c1b83ad753abb4862b5a6f0ea0bceb3ee7bce936e540a214cffe42c733` | 2026-12-23 11:31 |
| video-deconstruction/SKILL.md | 312 | 20674 | `ba93642df44ba4bc4001e1df13adae8136af9a9449ffc87c18fafdc84b08d5f0` | 2026-12-23 11:31 |
| viral-mechanism-router/SKILL.md | 107 | 7646 | `e2a9f4a4a2308ace5db6ae6a640eff876f6fd34762d463efc043fb902f55c84c` | 2026-12-23 11:31 |
| viral-mechanism-router/references/daily-study-2026-12-20.md | 65 | 3922 | `968854533811bc2dab92d2b56d6d28b62fabede0706562a90f463b77885b9ed6` | 2026-12-23 11:31 |
| viral-mechanism-router/references/daily-study-2026-12-21.md | 77 | 4597 | `8f1730205da413a635f1bde4d7024fde326dd5b2830ba46babaf83c729424de7` | 2026-12-23 11:31 |
| viral-probability-gate/SKILL.md | 446 | 31802 | `ac5ec738a808c8e47ea1a502ac31d30f16f5f33cc0f63f6f152316ad20dc894e` | 2026-12-23 11:31 |
| viral-probability-gate/scripts/measure_video.py | 114 | 6003 | `2bc75b391c6bc52f35817c6521afe906f4fc68464de6ad5aca5e6262b4f86bc1` | 2026-12-23 11:31 |
| viral-skill-taxonomy/SKILL.md | 63 | 4278 | `dc9b9b76abc2167ef420c95afd2d9ccf0d43dce6b4e4bf16eae7c3e71eb2d65e` | 2026-12-23 11:31 |
| viral-skill-taxonomy/references/110-mechanisms.md | 198 | 24237 | `aebbb2587986f1bbda1ff228907fea2275e396a149b7e859da8c4a469cff20a6` | 2026-12-23 11:31 |
| viral-stickman-shorts/SKILL.md | 516 | 49989 | `8312eb6861d185a32c996ac3cb605d2d83dfdb8ec3dceb2997843664a06f5bcd` | 2026-12-23 11:31 |
| viral-thumbnail-design/PROMPT.md | 96 | 5005 | `62834f82a05bb5c7d18177d85c51e32e36bd00ce5fc74dc0fe2ac68043ab0081` | 2026-12-23 11:31 |
| viral-thumbnail-design/SKILL.md | 591 | 36781 | `06cf123efe0eec2b85713972b3af5550844874cd02295b010342747640da224b` | 2026-12-23 11:31 |
| viral-video-analyzer/SKILL.md | 84 | 6140 | `7747ecf10f8bbd9e9eb776a8c0b3a9c7ede7c5b8ffdbdcfeccde42a985133127` | 2026-12-23 11:31 |
| viral-video-analyzer/analyze.py | 92 | 3988 | `5a8926cfbcfbce5e0304005266316a3eafe20fe3febb002f5a789d8da21fb512` | 2026-12-23 11:31 |
| virality-and-algorithm/SKILL.md | 107 | 14944 | `1624c1a09e7c9044f8a854a37381d9ae57de6a229c5992e683f37ea0ace7aefa` | 2026-12-23 11:31 |
| virality-and-algorithm/evals/evals.json | 24 | 962 | `539be666c9e41384a3561f810d9affe0df396263761b226d667a9618fb25a147` | 2026-12-23 11:31 |
| virality-and-algorithm/references/shorts-algorithm-2026-12.md | 53 | 3311 | `d437ae19bf9487b36b391e48ca037383b745a6030456fdd0400aa542b46adccc` | 2026-12-23 11:31 |
| virality-and-algorithm/references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-23 11:31 |
| virality-score-gate/SKILL.md | 132 | 7903 | `faac6f83df2dc5d008632adfbdf52080002cc0f14893995a7913aeb60edaacc1` | 2026-12-23 11:31 |
| virtues-golden-mean/SKILL.md | 93 | 10721 | `1d787084554c50afc20ea85be4c56a1cbc7cda347ddc1c30cbc4195bdf94820f` | 2026-12-23 11:31 |
| voice-and-captions-sync/SKILL.md | 78 | 7330 | `feecba677a2f4305442fcb15daa4870437d2fa2297e69ce2a58d7b1984360ce5` | 2026-12-23 11:31 |
| voice-casting-and-narration/SKILL.md | 104 | 9692 | `1791a079763d18b39bda6b48cf0448ec5af71fbcd297c09adc1f8a5347d15df4` | 2026-12-23 11:31 |
| youtube-agent-11/SKILL.md | 81 | 5438 | `a5542a29e0c84a4afff1fe08d892653aa12e664731b330501d2b2f4eec9c33d9` | 2026-12-23 11:31 |

## Verify

```
cd skills && python3 build_manifest.py --check
```

`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.
