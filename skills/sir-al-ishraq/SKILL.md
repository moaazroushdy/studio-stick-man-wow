---
name: sir-al-ishraq
description: "عقد تنفيذ قناة سر الإشراق (القناة الدعوية): تجميع وموازنة من تلات ريبوهات - studio-stick-man-wow وviral-video-system وai-cinema-director - في سكيل واحد للقناة. لكل مرحلة: مالكها، الريبو اللي جاية منها، اللي اتاخد، واللي اتغيّر. البوابات: الآية حرف بحرف، مفيش صوت غنائي تحت تلاوة، التوفو على كل سطر عربي، والحجاب في كل كادر فيه ست. حمّله قبل أي فيلم على القناة."
---

# سر الإشراق — عقد القناة

ده مش سكيل جديد من الشجرة، ومش نصايح. ده **عقد تنفيذي**: مدخلات، مراحل، بوابات، ومخرجات.
وهو **تجميع وموازنة** من تلات ريبوهات موجودة، مش اختراع. لما ريبو يقول حاجة والتاني يقول عكسها،
القرار مكتوب هنا بمين كسب وليه (الفقرة ٤). ولما قاعدة من ريبو تخبط في قاعدة من قناتنا، قناتنا تكسب (الفقرة ٠).

القناة: سر الإشراق، @سرالإشراق، على حساب secretofbrightness. المصدر: موقع بصائر. الكادر: تلات شخصيات
ثابتة. الإيقاع: تلات أفلام في اليوم (أمر مالك ٦ ديسمبر). النشر: مباشر من غير مراجعة، وأرضية السكور ٧٨.

---

## ٠. الأربعة اللي فوق كل الريبوهات

دي فيتو، مش بند في قائمة. أي قاعدة في أي ريبو تخالفها **باطلة على القناة دي**، والبوابة ترفض الفيلم
وهو مكتوب عليها رقمها. البوابة اسمها `ishraq_gate.py` وأرقامها في الفقرة ٣.

1. **الآية حرف بحرف.** نص الآية اللي على الشاشة = نص المصحف بالتشكيل، مقارنة `==` مش تطبيع ولا تقريب.
   والتلاوة بصوت الشيخ مشاري بن راشد العفاسي، من ملف متحقق بـ sha256، والاعتماد مكتوب على الشاشة.
   **ومفيش اعتماد لقارئ من غير تلاوة**: لو مفيش ملف تلاوة متحقق، مفيش سطر اعتماد. (تفصيل التنفيذ في
   `skills/quran-and-hadith/`، وده الحاكم على أي قاعدة آيات في أي ريبو تاني.)
2. **مفيش صوت غنائي تحت تلاوة.** النشيد لو اشتغل، بيشتغل في نوافذ مفيهاش آية ولا تلاوة، بأي حال.
   والقرآن مفصول عن أي صوت غنائي فاصل تام، مش خفض صوت.
3. **التوفو على كل سطر عربي.** كل سطر بيتحرق على الشاشة بيتفحص بخطه بالظبط
   (`skills/arabic-video-typography/scripts/check_glyphs.py`). مربع فاضي واحد = فيتو، مش خصم.
4. **الحجاب في كل كادر فيه ست.** محجبة ولبس واسع محتشم، من غير استثناء، ومن غير "نصلحها بعدين".
   كادر ست من غير إعلان الحجاب = مرفوض.

الترتيب: لو ريبو قال "الموسيقى جزء من الصوت" وقناتنا قالت "مفيش موسيقى"، القناة تكسب، والسطر ده
مكتوب في البالانس تحت عشان محدش يرجع يفتح النقاش.

---

## ١. المدخلات: بريف الفيلم

ملف واحد لكل فيلم: `build/ishraq/<film>.spec.json`. **خانة فاضية = البوابة ترفض** (زي قاعدة
`templates/VIDEO_BRIEF.md`: empty field = gate fail). الشكل الكامل في
`workflows/sir-al-ishraq-pipeline/templates/film.spec.template.json`، والخانات:

| البلوك | الخانات | مين يكتبه |
|---|---|---|
| `lane` | `lane: "ishraq"`, `channel: "سر الإشراق"`, `film`, `date`, `slot` | development-producer |
| `source` | `site_post_url`, `fetched_at`, `meaning` (المعنى اللي الفيلم بيوصّله في جملة) | development-producer |
| `idea` | `one_line` (شكل: حد عايز حاجة، بس فيه عقبة، فبيتغيّر إيه), `count: 1` | screenwriter |
| `story` | `kind: true-or-illustrative`, `source_url` (لو حقيقية), `beats[]`, `emotion_sheet`, `excitement{}` | screenwriter |
| `hook` | `types[]`, `source_scene`, `cold_open`, `frame0_text` (≤٤ كلمات), `first_line`, `first_sound`, `open_question`, `stakes`, `payoff_partial_s`, `payoff_full_s` | screenwriter |
| `captions[]` | `text`, `start_s`, `end_s`, `sentences`, `words`, `chars` | screenwriter |
| `verses[]` | `reference`, `text_uthmani`, `evidence` (مسار `verse.json`), `caption_text`, `audio`, `sha256`, `duck_db`, `credit_on_screen` | treatment-writer |
| `hadith[]` | `text`, `source`, `url`, `grading` | treatment-writer |
| `frames[]` | `id`, `caption_id`, `women` (٠ أو قائمة), `hijab`, `modest_clothing`, `action` | director |
| `audio` | `music: []`, `nasheed` (أو `null`), `reverb{}`, `recitation_windows[]`, `narration_windows[]`, `lufs`, `true_peak_dbtp` | mixer |
| `typography` | `font`, `glyph_check: {pass, command, at}`, `boxes[]` (اسم + `role` + x/y/w/h؛ الأدوار التلاتة: `hook`, `eyes`, `caption`) | editor |
| `engine` | `local-render` أو `flow` (+ `credits_plan` لو Flow) | lighting-render |
| `render` | `artifact_path` — مسار الفيلم المشفّر، جوه الريبو أو بره | lighting-render |
| `score` | `channel: {value, scorer, record}` — **الحاكم**، أرضية ٧٨، ولازم وراه ملف سجّله السكورر نفسه · `virality: {transcript?}` — **مسجّل مش حاكم**، البوابة بتشغّله بنفسها | assistant-editor |
| `packaging` | `title`, `thumbnail_promise`, `first_comment`, `site_link` | marketing-manager |
| `publish` | `url`, `attempts`, `visibility`, `checked_on_screen` | social-content-maker |
| `measure` | `24h`, `48h`, `lesson`, `lesson_home` | first-ad |

---

## ٢. المراحل: مالكها، الريبو اللي جاية منها، اللي اتاخد، واللي اتغيّر

المرحلة اللي ملهاش مالك واحد ومخرج واحد مابتحصلش. وكل مرحلة بتكتب أثرها في الريبو، وإلا مش موجودة.

| المرحلة | المالك (`agents/`) | الريبو + السكيل | اللي اتاخد | اللي اتغيّر هنا | البوابة |
|---|---|---|---|---|---|
| IS-0 بريف الفيلم | development-producer | هنا: `docs/VIDEO_BRIEF.md` · viral: `templates/VIDEO_BRIEF.md` | فكرة في جملة، مدة، نسبة، قناة، موسيقى من عدمها؛ وقاعدة الخانة الفاضية | زوّدنا خانة `lane` وخانة `verses[]` وخانة `engine`؛ والقناة ثابتة فمفيش اختيار قناة | IS-0 |
| IS-1 المصدر والطلب | development-producer | viral: Stage 0 + Stage 1 (promise/demand) · هنا: `skills/search-demand/` | وعد القناة، الجمهور الأول، دليل طلب قبل السكربت | المصدر دايماً بوست من موقع بصائر (أمر مالك)، ودليل الطلب من أرقام القناة نفسها مش أداة كيورد خارجية | IS-1 |
| IS-2 الفكرة والستوري | screenwriter | هنا: `story-and-hook` + `story-excitement` + `viral-mechanism-router` · viral: Stage 4 + `emotions/` (١٤ ورقة) · cinema: `01-viral-story-and-hook` + `story-idea-generation` | فكرة واحدة، but/therefore، افتتاح على أكثر مشهد إثارة، عناصر التشويق الثمانية، ورقة إحساس لكل بيت، وراوتر الميكانيزم قبل السكربت | القصة **بتخدم معنى واحد** من الموقع؛ مفيش درس تاني؛ القصة الحقيقية بعزوها والمتخيّلة تتعلن متخيّلة؛ مفيش ربط قصة بآية كسبب نزول من غير مصدر | IS-2 |
| IS-3 الهوك والباكدجينج | marketing-manager | هنا: `hook-taxonomy-mandatory` (٣٦ نوع) + `viral-thumbnail-design` · cinema: Stage 2 | الهوك معلن قبل السكربت بكل خاناته، والوعد واحد على تلات أسطح، و٠ تكرار عنوان/ثمبنيل | الهوك بيتسجل على تشويق القصة كمان مش على الباكدجينج بس؛ وصفر وقفة لموافقة صاحب المشروع (القناة بتنشر مباشر) | IS-3 |
| IS-4 السكربت والكابشن | screenwriter | هنا: `story-and-hook` §٤ + `egyptian-golden-announcer-voice` · cinema: `arabic-tashkeel-prompts` + Stage 3 | سكربت بيتات، كل سطر له بيت بصري، مصري كما يُنطق، تشكيل انتقائي للكلمات الخطرة | **الكابشن جملة أو جملتين** (أمر مالك ٢١ ديسمبر)، مش مجموعات ١-٣ كلمات زي باقي المسارات؛ والأرقام اللي بتحددها `ishraq.caption_*` مش `gate.caption_*` | IS-4 |
| IS-5 الآية والحديث والتلاوة | treatment-writer | هنا: `quran-and-hadith` (النسخة الأعمق) · cinema: `QC_GATES.md` G0.3 + `arabic-tashkeel-prompts` | ملف `verse.json` بالنص والمصدر وsha256، والتلاوة من API/CDN متحقق، والاعتماد على الشاشة، والحديث بنص ومصدر | اتوسّعنا: البوابة بتقارن نص الكابشن بالـ`verse.json` بـ`==`، وبترفض اعتماد من غير ملف تلاوة، وبترفض أي فلتر بيغيّر صوت التلاوة | IS-5 |
| IS-6 الكادرات واللبس | director | هنا: `sentence-to-image` (كادر لكل جملة) + `costume-and-wardrobe` · cinema: `05-character-world-lock-and-accounts` + `character-beauty-law` + `natural-colour-palettes` | كادر واحد لكل جملة، أقفال الشخصية والعالم، روبريك الجمال (متوسط ≥٨ ومفيش محور <٧)، عائلة باليت مقفلة | **إعلان الحجاب لكل كادر ست** بقى خانة إلزامية في الكادر نفسه، والكادر اللي مش معلّن مرفوض | IS-6 |
| IS-7 الرندر | lighting-render | هنا: محرك الاستوديو (Python/ffmpeg) · cinema: Stage 5 (`hollywood-camera-4cam`, `continuity-transition`, `anti-robotic-natural-motion`) | محرك حتمي، آخر فريم = ستارت الفريم اللي بعده، جسور مشاهد، حركة طبيعية مش روبوتية، تنويع زوايا | المحرك بيتعلن في البريف؛ الافتراضي `local-render`، ولو `flow` بتيجي قواعد الكريدت والأكونت من cinema | IS-7 |
| IS-8 الصوت | mixer | هنا: `sound-and-music` + `quran-and-hadith` §٤ · cinema: Stage 7 | طبقات منفصلة، ledger تراخيص، خفض الأمبيانس تحت التلاوة، قياس -14/‎-1 | **مفيش موسيقى نهائي**؛ ريفيرب خفيف على الراوي بس؛ النشيد بشرطين؛ واللودنس باند القناة مش باند الاستوديو | IS-8 |
| IS-9 المونتاج والكابشن المحروق | editor | هنا: `voice-and-captions-sync` + `arabic-video-typography` + `platform-text-safe-zones` (+ `qc_safe_zones.py`) · cinema: `06-prompt-and-asset-qc` | مزامنة الكابشن، RTL كلمات فقط، مناطق أمان، فحص جليف | **بلوكات النص بقت أرتيفاكت** (`typography.boxes`) والبواية بتقيس التلاتة: الهوك، خط العين، الكابشن — على باندات القناة وعلى صندوق المنصة مع بعض، وبترفض بالاسم | IS-9 |
| IS-10 البوابة والسكور | assistant-editor | هنا: سكورر القناة (مع المنتج) + `tools/virality-analyzer` (بيتشغّل من البوابة) + `skills/virality-score-gate` | رقمين من أداتين، كل واحد بمقياسه | **رقمين مش رقم**: `score.channel` هو الحاكم (أرضية ٧٨) ولازم وراه ملف من السكورر نفسه، و`score.virality` بيتقاس بالتحليل على الملف **ومعاه الترانسكريبت** وبيتسجل بس. الأرضية على المحلل مش هتتحدد قبل ١٠ أفلام منشورة | IS-10 |
| IS-11 النشر | social-content-maker | هنا: `docs/PRE_PUBLISH_CHECKLIST.md` · viral: `PRE_PUBLISH_CHECKLIST.md` §٩ | فحص القناة والحساب على الشاشة، فحص التكرار، إفصاح AI، ملف بيشتغل كامل | **محاولة رفع واحدة للملف، مفيش إعادة**، ومفيش "Publish anyway" لو ظهر تحذير الفحص؛ والكليم بيتقرأ وبيتسجل | IS-11 |
| IS-12 القياس والدرس | first-ad | هنا: `docs/CALIBRATION_LOG.md` · viral: Stage 10 · cinema: Stage 11 | stayed/VVSA، APV، مشاركات/حفظ، مقارنة بالتوقع، قرار SEQUEL/REWORK/KILL | الدرس بيرجع **للسكيل ده** بالاسم (`lesson_home`)، مش لسكيل تاني | IS-12 |

---

## ٣. البوابات

كل بوابة بترجع رقم أو رفض. اللي بيقيس حاجة وبيقول "الخطة شكلها حلو" مش بوابة.
الأرقام كلها في `skills/gate_rules.src.json` بالبادئة `ishraq.` (مترجمة في `skills/rules.json`)،
و`ishraq_gate.py` بيرفض يشتغل لو رقم ناقص: قاعدة مش موجودة = "مش قادر أفحص"، مش "عدّى".

| البوابة | بتقيس | الأمر |
|---|---|---|
| IS-0 | البريف كامل ومطابق للمسار، والخانة الفاضية مرفوضة | `python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/<film>.spec.json --stage brief` |
| IS-1 | مصدر من الموقع بتاريخ قراءة، ومعنى واحد مكتوب | `... --stage source` |
| IS-2 | فكرة واحدة، قصة مؤثرة، عناصر التشويق معلنة، مفيش بيت ميت | `... --stage story` |
| IS-3 | هوك معلن كامل، Frame 0 = وعد الثمبنيل، صفر تكرار | `... --stage hook` |
| IS-4 | كابشن جملة/جملتين، عدد كلمات وحروف ودويل في حدود المسار | `... --stage script` |
| IS-5 | الآية حرف بحرف، التلاوة متحقق منها، الاعتماد مقرون بتلاوة، النشيد مش تحت تلاوة | `... --stage verse` |
| IS-6 | كل كادر ست معلّن الحجاب واللبس، كادر لكل جملة | `... --stage frames` |
| IS-7 | المحرك معلن، الملف بيبروب صح، مفيش نص مولّد في الكادر | `... --stage render` |
| IS-8 | مفيش موسيقى، ريفيرب على الراوي بس، خفض التلاوة ≥١٢dB، اللودنس في الباند | `... --stage sound` |
| IS-9 | التوفو عدّى بخطه، وتلات بلوكات النص بأدوارها (هوك/عين/كابشن) جوه باندات المالك وجوه صندوق المنصة | `... --stage edit` |
| IS-10 | البوابة كلها + **سكور القناة** فوق ٧٨ ومعاه سجله، وسكور المحلل مسجّل | `... --stage verdict --record out/<film>.ishraq.json` |
| IS-11 | قناة صح، محاولة واحدة، رابط منشور مقروء من الشاشة | `... --stage publish` |
| IS-12 | أرقام ٢٤/٤٨ ساعة ودرس مكتوب ومكانه | `... --stage measure` |

**رقمين، مش رقم واحد.** سكورر القناة والمحلل اللي في الريبو مش نفس الأداة ولا نفس المقياس، والدليل من
أفلامنا المنشورة: q58 سكوره عند القناة ٨٨.٠ والمحلل بيقيسه ٣٥.٢، وq57 سكوره ٨٦.٤ والمحلل ٤٠.٣. فأرضية ٧٨
لو اتحطت على مقياس المحلل هترفض كل فيلم شغال. عشان كده: `score.channel` هو الحاكم (أرضية ٧٨، ولازم وراه
ملف السكورر)، و`score.virality` بيتسجّل ومش بيحكم. والمحلل بياخد الترانسكريبت اللي البوابة بتكتبه من
الكابشن، لأن من غيره هو نفسه بيقول إن الرقم أضعف من الفيلم. والأرضية الجديدة مش هتتحدد قبل ١٠ أفلام
منشورة عندها الرقمين.

**أماكن الكتابة** (أمر مالك ٢١ ديسمبر، ريل عبدالرحمن خالد): الهوك فوق في y300-420 (وسطرين لـ٥٦٠ بس لو
الفيلم معلّم `two_line`)، والعين على خط y640 بـ±20 بكسل، والكابشن في النص التحتاني y990-1240، كله في
العمود x140-760. والمنطقة الحمرا فيتو: فوق y288، تحت y1248، والريل اليمين تحت y840. الأرقام قواعد في
`gate_rules.src.json` (`ishraq.hook_box_y`, `ishraq.eye_line_y`, `ishraq.caption_box_y`,
`ishraq.text_column_x`)، والقياس على الأرتيفاكت بـ`skills/platform-text-safe-zones/qc_safe_zones.py`.

تفصيل كل بوابة (بترفض إيه وبتمسك إيه) في
[`workflows/sir-al-ishraq-pipeline/GATES.md`](../../workflows/sir-al-ishraq-pipeline/GATES.md).

---

## ٤. البالانس: لما ريبو يقول والتاني يقول عكسه

ده الجزء اللي بيمنع السكيل إنه يبقى مقطوع من الشجرة: كل خلاف اتحسم، ومكتوب فيه مين كسب وليه.
اللي تحت مش آراء، دي قرارات مقفولة، ولو واحدة اتغيّرت تتغيّر هنا بالسطر بتاعها.

| الخلاف | مين كسب | ليه |
|---|---|---|
| الكابشن: هنا ٦ كلمات و٣٢ حرف (`gate.caption_max_words`/`caption_max_chars`) · cinema وviral: مجموعات ١-٣ كلمات · مالك: «كل جملة أو جملتين» | **أمر المالك** (`ishraq.caption_max_sentences: 2`, `caption_max_words: 12`, `caption_max_chars: 60`) | ده نص كلامه عن القناة دي (صوت، ٢١ ديسمبر). الرقمين التانيين اتحسبوا من الكلام نفسه: جملتين عند إيقاع القناة. قواعد البيت فضلت زي ما هي لباقي المسارات، ومحدش خفّضها |
| اللودنس: هنا وviral وcinema: ‎-14 LUFS ±١ وذروة ‎-1.5 | **باند القناة** (`ishraq.lufs: [-17, -15.5]`, `ishraq.peak_dbtp_max: -1.5`) | القناة بتصدر أهدى من كده فعلاً ومقيس: q23 ‎-16.4 LUFS / ‎-1.7 dBTP، وq29 ‎-16.3 / ‎-2.0. لو حكمناها بباند ‎-14 كنا هنرفض أفلام عدّت كل فحوصها. ده [ممارسة] مش [مصدر]، ومكتوب |
| الموسيقى: هنا "مفيش موسيقى" · cinema "بأمر المالك فقط" · viral "audio craft" | **أمر المالك: مفيش موسيقى** (`ishraq.music_allowed: false`) | «مفيش موسيقى» على القناة من ٥ ديسمبر، ومتكررة. الريبوهات التانية بتسمح، والقناة لأ |
| النشيد: مش موجود في أي ريبو · المالك سمّى نشيد وطلب التأكد | **النشيد مسموح بشرطين** (`ishraq.nasheed_allowed: "licence_only"`) | شرط الملكية وشرط الفصل عن التلاوة. الافتراضي `null`. النشيد اللي سمّاه لسه حقوقه غير متحقق منها، فمش افتراضي |
| الافتتاح: viral "process-first" (بيّن الصنعة والنتيجة آخر حاجة) · هنا قانون القصة الشيقة "أكثر مشهد إثارة" (أمر ٢٠ ديسمبر) | **أكثر مشهد إثارة** | مفيش "صنعة" في فيلم دعوي تتفرج عليها؛ والفيلم اللي بيبدأ بشرح بيموت في أول ثانية |
| وقفة الموافقة: هنا G2.5 (استارت فريم معتمد من المالك) · cinema "يكمل للآخر ما يقفش" | **مفيش وقفة موافقة** | القناة بتنشر مباشر من غير مراجعة (أمر مالك ٦ ديسمبر). بس بوابة الاستارت فريم **الداخلية** فضلت: مش بتستنى حد، بتقيس |
| الآيات: cinema "آيات موثقة حرفيًا + عزو" · هنا `quran-and-hadith` | **هنا** | نفس المبدأ، بس عندنا التنفيذ: ملف التلاوة، الـsha256، الخفض ١٢dB، ومنع الاعتماد من غير تلاوة |
| الشخصيات: هنا ريج capsule بلا وش · القناة عندها كاست (شيخ، بنت محجبة، راجل ناجح) | **كاست القناة** | الريج بيتاخد منه الحركة والفيزيكس، مش الوش. والكاست مقفول زي ما هو |
| المدة: ١٥-٦٠ هنا · أفلام القناة ٣٣-٤٥ | **١٥-٥٩** (`ishraq.duration_s`) | سقف الـ٦٠ لسه قاعدة المنتج، والسقف هنا ٥٩ عشان الرقم نفسه ما يبقاش على الخط |
| الرندر: cinema على Flow بكريدت · هنا محرك الاستوديو | **معلن لكل فيلم، الافتراضي local-render** | مش كل فيلم يستاهل كريدت. لو Flow اتعلن، قواعد الكريدت والأكونت بتيجي من cinema زي ما هي |

---

## ٥. الصوت: مفيش موسيقى، ريفيرب خفيف، والنشيد بشرطين

### ٥.١ الريفيرب
الريفيرب بيخلي الصوت في مكان بدل ما يبقى ملزوق على الشاشة. "خفيف" مش كلمة، دي أرقام:

| الحاجة | القيمة | ليه |
|---|---|---|
| `wet_db` | ‎-24 إلى ‎-14 | تحت دي مش مسموع، فوقها الصوت بيبقى غرفة مش حكاية |
| `decay_s` | ٠.٤ إلى ١.٢ | فيلم ٣٠-٤٥ ثانية مش محتاج ذيل كاتدرائية |
| `pre_delay_ms` | ٢٠ إلى ٤٠ | أقل من ٢٠ = سماع مزدوج، أكتر من ٤٠ = انفصال عن الصوت |
| `applies_to` | `["narration"]` بس | **التلاوة ممنوعة عليها أي فلتر**. الآية بتتأخر `adelay` بس |

القاعدة: الريفيرب جزء من طبقة الراوي، ومابيتحسبش طبقة موسيقية، ومابيتلمسش التلاوة ولا النشيد.

### ٥.٢ النشيد
النشيد مش افتراضي. لو اشتغل، لازم الشرطين دول مع بعض:

1. **إنه بتاع مؤذن أو حقوقه متأكد منها.** واحدة من الاتنين: نسخة عملها هو على سونو (ووقتها
   `licence.owner: "moaz"` و`licence.proof` بيشاور على الملف)، أو ترخيص مكتوب (`owner: "licensed"`,
   `source_url` + `proof`). حقوق مش متحقق منها = `owner: "unverified"` = البوابة ترفض.
2. **إنه ما يشتغلش تحت تلاوة، أبدًا.** أي تداخل بين نافذة نشيد ونافذة تلاوة = رفض، ولو بميللي ثانية.

**اللي لسه مفتوح:** المالك سمّى نشيد «يا حصون فيها وجد واشتياق لا يعد يا رسول الله» وطلب التأكد منه.
حقوقه مش متحقق منها هنا، فالسكيل بيسجله كـ`pending-owner-confirmation` وبيحطّه **مش افتراضي**.
الطريق الجاهز لو المؤذن قال إنه بتاعه أو عمل نسخة على سونو: سطر واحد في البريف وبوابة IS-8 بتعدّيه.

---

## ٦. الكابشن

- **جملة أو جملتين في الكارت**، حسب اللي مريح للعين. ده نص كلام صاحب المشروع، مش تفسيرنا.
- الرقم اللي بيحكم: `ishraq.caption_max_sentences: 2` و`ishraq.caption_max_words: 12`
  و`ishraq.caption_max_chars: 60` و`ishraq.caption_dwell_max_s: 5.0`.
- الكارت بيقعد أطول من زمن قراءته بـ٠.٦ ثانية على الأقل، ومابيعديش ٥ ثواني.
- سطر واحد في الكارت. مفيش فقرة، مفيش جملة مقطوعة على كارتين.
- عربي RTL كلمات فقط، والأرقام أرقام (`3` مش `تلاتة`).
- فحص التوفو بخطه بالظبط على كل سطر، قبل الرندر مش بعده.
- آخر كارت هو المعنى، مش تكرار للصورة.
- **كارت الآية مستثنى من سقوف الجملة والكلمات والحروف.** الآية مش كابشن: ممنوع تتقسم ولا تتعاد صياغتها،
  فحدودها الوحيدة إنها = نص المصحف (IS-5) وإن نافذتها بتغطي التلاوة. بيتعلّم في البريف
  بـ`is_verse: true`. (الاستثناء ده طلع من أول تشغيل للبوابة: آية ١٢ كلمة عدّت ٦٠ حرف، والرفض
  كان هيدفع حد يقسمها، وده اللي `quran-and-hadith` بيمنعه.)

---

## ٧. الستوري: القصة اللي بتسند الكلام

صاحب المشروع طلب حاجة محددة: «قصة تؤكد الكلام اللي انت بتقوله، ومؤثرة جدًا، ومحكية بطريقة الاستوري».
يعني القصة مش زينة على درس، القصة هي اللي بتوصّل الدرس.

الشكل اللي بيخرج من الموازنة (المرحلة IS-2):

```
هوك (٠-٢ ث)        أكثر مشهد إثارة، والنتيجة محجوبة
القصة (٢-١٥ ث)     but / therefore، كل بيت بيغيّر حاجة، ورقة إحساس لكل بيت
الالتفاتة          اللحظة اللي المعنى بيبان فيها (الميكانيزم اللي الراوتر اختاره)
المعنى             جملة واحدة، هي فكرة الفيلم
الآية              لو موجودة: بالنص، بالتلاوة، بالاعتماد، لوحدها
الإيكو             سطر واحد بيرجّع للهوك، من غير معلومة جديدة
```

قواعد مابتتكسرش:

- **فكرة واحدة.** فكرة تانية = فيلم تاني. ده أكتر سبب لـ"مش فاهم".
- **مفيش إحساس مزيّف.** الورقة من `emotions/` بتحدد النور والوش والجسم والكاميرا، مش كلمة "مؤثر".
- **الحقيقة قبل الجمال.** قصة حقيقية = مصدرها في البريف. قصة توضيحية = بتتعلن `illustrative`.
  وممنوع تتعلّق بآية كأنها سبب نزولها من غير مصدر. ده فيتو IS-2.
- **الريهوك** في ٤٠-٦٠٪ من الفيلم، والباى أوف الجزئي حوالين ٢٥٪.
- **مفيش راوي بيقرا آية.** الراوي بيحكي القصة، والتلاوة بتيجي في نافذتها.

---

## ٨. الآية والحديث: التنفيذ

القاعدة الحاكمة: [`skills/quran-and-hadith/`](../quran-and-hadith/SKILL.md). اللي بيتغير هنا إن البوابة
بتحوّل الكلام لفحص:

- `verses[].evidence` لازم يكون ملف `verse.json` فيه: `reference`, `text_uthmani`, `source_url`,
  `fetched_at`, و`audio: {path, sha256}`. الملف بيتعمل من `api.alquran.cloud` (نص uthmani + صوت
  `ar.alafasy`) وبيتقارن بالبصمة من everyayah. البوابة بتقارن `caption_text` بـ`text_uthmani` بـ`==`.
- `credit_on_screen` لازم يساوي نص الاعتماد المعتمد في القاعدة (`ishraq.verse_credit`)، ولو موجود
  لازم يكون فيه `audio.sha256` مطابق للملف على القرص. **مفيش اعتماد من غير تلاوة.**
- ممنوع على التلاوة: `time_stretch`, `pitch_shift`, `loop`, أي `filters`. بس `adelay`.
- `duck_db` للتلاوة ≥ ١٢dB، وبيتحسب على الملف المُصدَّر مش على النية.
- الحديث: نص + مصدر + رابط + درجة. ناقص واحد = رفض.

---

## ٨.٥ التفريغ قبل الميكس: الصوت اللي «بيبان» صح مش دليل

قاعدة إلزامية (أمر المالك ٢٢ ديسمبر، بعد ما فيلم كلوزا نزل وفيه أربع سطور من تمانية منطوقة غلط، وأخطرهم
«قال آه» اتسجلت «قال لا» — المعنى اتقلب، ومحدش لاحظ لأن محدش فرّغ الصوت ورجع قارنه بالنص):

- **قبل أي ميكس، كل سطر بيتفرّغ آليًا** (`tools read --file-path <wav>` بيرجّع transcript) ويتكتب
  في `audio.lines[]` جنب السطر: `text`, `wav`, `transcript`, `transcribed_at`, و`kind`
  (`narration` | `verse` | `hadith`).
- **المقارنة بعد التطبيع**: شيل التشكيل وعلامات الترقيم، وحّد الألف/الهمزة/الياء/التاء المربوطة.
- **السطر مرفوض** لو فيه كلمة مقصودة ناقصة، أو كلمة زيادة، أو **نفي/إثبات اتقلب**. السطر بيتسجل من
  جديد، مش بيتصلّح في مكانه.
- **الآية والحديث حاجة تانية**: التفريغ لازم يطابق النص حرف بحرف. أي فرق ولو حرف واحد = **وقف وبلّغ
  المالك**، ممنوع يتصلح لوحده. على قناة دعوية الكلمة المقلوبة في آية مش عيب جودة، ده غلط شرعي بينشر باسمه.
- **الفيلم مايخرجش غير لما كل سطوره تعدّي.** البوابة: `ishraq_gate.py <spec> --stage vo`، وبتشتغل
  جوه `--stage all` و`--stage verdict` قبل `sound`.
- الأرقام: `ishraq.vo_transcript_required: true` و`ishraq.vo_verse_exact: true`.

الموديل بينطق «آه» → «لا»، «بكام» → «بيكام»، «عالي» → «علي». التفريغ هو الحكم، مش السمع.

## ٩. الحجاب

- أي كادر فيه ست: `hijab: "verified"` و`modest_clothing: true`. الكادر اللي مش معلّن مرفوض.
- مفيش كادر ست بيتصلّح بعد الرندر. بيترفض وبيتعاد.
- مفيش كلوز على جسم من غير وش (نفس قاعدة الكادر المحتشم عندنا).
- الخانة دي بتتقرأ في البوابة، والفحص البصري بيتم على الكونتاكت شيت قبل الرندر: البوابة بتمسك الإعلان
  الناقص، والعين بتمسك الإعلان الكداب.

---

## ١٠. المخرجات

| المرحلة | الأثر في الريبو |
|---|---|
| IS-0…IS-4 | `build/ishraq/<film>.spec.json` (كل البلوكات) |
| IS-5 | `assets/verses/<SSSAAA>.json` + ملف التلاوة (مش بيتحط في الريبو: حقوق التلاوة للتالي) |
| IS-6 | `build/frames/<film>/frames.json` + كادر لكل جملة |
| IS-7 | `out/<film>.mp4` |
| IS-8 | `out/<film>.mix.json` + `CREDITS.md` |
| IS-9 | `out/<film>_contact.jpg` + `out/<film>_captions.json` |
| IS-10 | `out/<film>.ishraq.json` (حكم `ishraq_gate.py` + السكور المقيس وفترته ومسار تقرير المحلل) |
| IS-11 | تقرير نشر فيه الرابط ومحاولات الرفع |
| IS-12 | `docs/CALIBRATION_LOG.md` + الدرس في السكيل ده |

التسليم: ١٠٨٠×١٩٢٠، ٣٠fps، H.264، مدة ١٥-٥٩ ثانية، صوت في باند القناة، ومفيش موسيقى.

**مكان الملفات:** السبك والأرتيفاكتس (الكادرات، ملف التلاوة، المكس، الكونتاكت شيت، سجل البوابة) بتعيش
جوه الريبو، لأن الريبو هو الطبقة المشتركة الوحيدة. **الريندر نفسه ممكن يكون بره الريبو** (على جهاز
المنتج، أو في مجلد `out/` مش متتبَّع)، بشرط واحد: الفيلم اللي البوابة بتقيسه موجود، ومساره مسجّل في
`render.artifact_path` في السبك. مسار مش مسجّل = مفيش فيلم = رفض.

---

## ١١. اللي السكيل ده بيرفضه

- فيلم من غير آية متحقق منها وهو بيعرض آية. أو اعتماد لقارئ من غير تلاوة.
- نشيد تحت تلاوة، أو نشيد حقوقه غير متأكدة.
- موسيقى بأي شكل.
- كادر ست من غير حجاب معلّن.
- كابشن ٣ جمل، أو كارت أطول من ٥ ثواني.
- سطر عربي عدّى من غير فحص جليف.
- سكور قناة من غير سجل من السكورر نفسه، أو سكور في السبك مش مطابق للسجل. الرقم اللي وراه ملف بس هو رقم.
- قصة حقيقية من غير مصدر، أو قصة متخيّلة بتتقدم كحقيقة.
- بلوك نص من غير خانة: هوك مش متحدد، أو عين مش على الخط، أو كابشن مش متقاس. اللي مش متقاس مش موجود.
- "أصلحه بعدين". على القناة دي، الرفض قبل الرندر أرخص من الاعتذار بعده.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **سر الإشراق** at every stage and once on the final whole.
- **Candidates:** diverse stories/mechanisms, hook types, thumbnail promises, palettes and camera plans, screened cheaply before production.
- **Objective (frozen before scoring):** meaning carried 30, emotional pull 25, story clarity 20, craft 15, truth/provenance 10.
- **Hard gates:** the four vetoes in §0 (verse letter-exact, no vocal under recitation, tofu, hijab); no invented hadith or verse occasion; one idea.
- **Evidence:** contact sheet, caption cards at phone size, a muted watch of the full film, the `ishraq_gate.py` verdict, the score with its interval.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5-8 screened to beam 3, max 2 refinement rounds per stage + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** one lever at a time, keep only measured improvement above noise, revert losers, log every candidate in `docs/hill-climb-ledger.md`.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise, or the slot's clock.
- **Final whole:** judge the film muted and with sound, at phone size, with the recitation in place; then run the final-whole climb before publish.
- **Viral Front Gate:** Stage 0 seed/persona, demand, one promise, packaging, opening, retention, share/save, emotion and score/gate all pass before script or render.

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every film on this channel declares its hook before the script (`skills/hook-taxonomy-mandatory/SKILL.md`, 36 types).
- Declared: types, source scene, Frame 0, 0-4 word on-screen text, first line, first sound, open question, stakes, partial and full payoff times.
- **STORY LAW:** open at the most exciting scene, withhold the outcome, then return to it for the payoff. Never setup, greeting, logo, title or definition first.
- Muted 2 s: topic + stakes + question.
- On this lane the hook carries a *story*, not a lesson: the promise is a human situation, and the meaning lands at the end. A hook that promises a religious ruling the film does not deliver is worse than a plain one.
- Hill-climb 5-8 hook types to a beam of 3, blind pairwise, then one lever at a time; log predicted against realised (stayed, APV) in the calibration log.
