# الفهرس

خريطة الريبو. سطر واحد لكل مهارة ووركفلو وسكربت ومستند: بيعمل إيه، محتاج إيه، بيطلع إيه، إمتى تستخدمه وإمتى لأ، وهل هو إلزامي ولا اختياري.

الملف ده متولّد من [`INDEX.json`](INDEX.json) بـ`python3 docs/build_index.py`. متعدّلهوش بإيدك: عدّل الـJSON وشغّل السكربت. النسخة الإنجليزية: [`INDEX.md`](INDEX.md). وللموديل: [`AGENTS.md`](AGENTS.md).

**إلزامي** يعني فيلم بيتخطاه بيترفض أو مش فيلم استوديو. **اختياري** يعني حمّله لما الشغل يحتاجه. ولو اتنين بيتقاطعوا، الخريطة بتقول مين بيكسب.

## أقصر طريق

```
python3 studio doctor                     # الماكينة دي تقدر ترندر وتفحص؟
python3 studio demo                       # يرندر الفيلم المرفق ويحكم عليه
```

وبعدها لفيلمك: `build/deconstruct.py` ← `build/plan.py` ← المواصفة ← `build/spec_check.py` ← `build/<film>.py` ← `build/motion_qa.py` ← `gate.py` ← `build/score.py`. كل خطوة بأمرها فى المرحلتين ٤ و٦ تحت.

## المراحل

| المرحلة | عدد المداخل |
| --- | --- |
| ابدأ من هنا | 9 |
| ١. الفكرة والنص | 18 |
| ٢. الشكل | 21 |
| ٣. الحركة | 6 |
| ٤. البناء | 25 |
| ٥. المونتاج والصوت | 9 |
| ٦. الحكم | 16 |
| ٧. بعد الفيلم | 7 |
| الطاقم والخط | 9 |
| السجلات والمكتبة | 14 |

## ابدأ من هنا

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/bounded-hill-climbing/SKILL.md`](skills/bounded-hill-climbing/SKILL.md) | بوابة الفيرال الأولى وبطولات مرشحين محدودة الميزانية في كل مرحلة وعلى الفيلم كله في الآخر. | المشاهد الأول ودليل الطلب ووعد واحد ومرشحات التغليف والهوك → ملف V0 موقع وقرار وledger وحكم على الفيلم كله | قبل السكربت والرندر وفي كل مرحلة مهمة. **مش** لـ: للوب طويل أو وعد بفيرال مضمون | **إلزامي** |
| [`README.md`](README.md) | الباب الرئيسي: الاستوديو بيعمل إيه، الأمرين، الأرقام المنشورة، الفحوصات، واللى مش بيعمله. |  | أول حاجة يقرأها الإنسان | **إلزامي** |
| [`INDEX.md / INDEX.ar.md`](INDEX.md) | الخريطة دي: كل مهارة ووركفلو وسكربت ومستند، سطر لكل واحد، مرتبة بترتيب الشغل، ومين بيكسب لما اتنين يتقاطعوا. |  | لما تكون جديد أو بتدور على الملف المسؤول عن حاجة | **إلزامي** |
| [`INDEX.json`](INDEX.json) | الفهرس المقروء للآلة: مدخل لكل مهارة ووركفلو وسكربت ومستند. ملفى INDEX بيتولّدوا منه. |  | لما موديل يقرأ الريبو | **إلزامي** |
| [`AGENTS.md`](AGENTS.md) | مدخل مكتوب للموديل: الترتيب، الافتراضات الإلزامية، مين بيملك كل مرحلة، الأوامر، واللى أى تعديل ممنوع يكسره. |  | لما موديل يفتح الريبو | **إلزامي** |
| [`AGENT_PLAYBOOK.md`](AGENT_PLAYBOOK.md) | ذاكرة هندسية دائمة: قانون القياس أولًا، السبع مراحل، وقواعد منع الفشل، والفحص الذاتى قبل وبعد الرندر. |  | قبل بناء أو تدقيق أى فيلم | **إلزامي** |
| [`LICENCES.md`](LICENCES.md) | إيه المرخّص وإيه لأ: الأوديو CC0، الخطوط SIL وBitstream، ومفيش ترخيص كود لسه. |  | قبل أى إعادة توزيع | اختياري |
| [`skills/viral-skill-taxonomy/SKILL.md`](skills/viral-skill-taxonomy/SKILL.md) | الـ١١٠ ميكانيزم في صفحة واحدة على ١١ مجال، وكل واحد بقاعدته وبوابته والمهارة اللي بتملكه هنا، و١٩ مالهمش مالك. بيوجّه ومش بيملك أى رقم. |  | لما تحتاج الميكانيزم المناسب للقطة، أو تعرف إذا كان ليه مالك هنا أصلًا. | اختياري |
| [`skills/sir-al-ishraq/SKILL.md`](skills/sir-al-ishraq/SKILL.md) | عقد قناة سر الإشراق: تجميع وموازنة من تلات ريبوهات، لكل مرحلة مالكها والريبو اللي جاية منها واللي اتغيّر، والبالانس لما ريبو يخبط في التاني. وأربع فيتوات فوق التلاتة: الآية حرف بحرف، مفيش صوت غنائي تحت تلاوة، التوفو على كل سطر عربي، والحجاب في كل كادر فيه ست. |  | قبل أي فيلم على القناة، وأي تغيير فيها | **إلزامي** |

## ١. الفكرة والنص

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/studio-standard/SKILL.md`](skills/studio-standard/SKILL.md) | سقف البيت: الوضوح بكلامه، الخمس معايير C1-C5، العشر قواعد غير القابلة للتفاوض، وجدول الطاقم. |  | أول حاجة قبل أى مهارة تانية | **إلزامي** |
| [`skills/story-and-hook/SKILL.md`](skills/story-and-hook/SKILL.md) | الكاتب والمخرج الأول: الفكرة فى سطر، الخطّاف فى أول ثانية، البيت شيت، وقواعد الكابشن. |  | قبل أى أصل | **إلزامي** |
| [`skills/attention-and-curiosity/SKILL.md`](skills/attention-and-curiosity/SKILL.md) | ليه الغريب بيقف ويكمل لآخر الفيديو: الفضول كفجوة معلومات، خطاف أول ثانية ونص، إعادة خطاف في النص، حلقات مفتوحة، وتوقيت المكافأة، مع تشيك ليست لكل فيلم. |  | وقت الفكرة وخطة المشاهد، ومرة تانية كناقد قبل التغليف | **إلزامي** |
| [`skills/creative-script/SKILL.md`](skills/creative-script/SKILL.md) | منين جت الفكرة وإزاى تتقال: قانون المصدر (فيديو مسمى ومقاس، مفيش فكرة مخترعة) والسطر بالمصرى. |  | فيلم جديد ولسه مفيش فكرة | اختياري |
| [`skills/search-demand/SKILL.md`](skills/search-demand/SKILL.md) | منين يجي الموضوع لما مفيش حد بيدور عليه: سحب بتاريخ من اقتراحات يوتيوب وجوجل وتريندز مصر، والجدول اللى الـbrief بيختار منه الموضوع، والعبارة اللى العنوان بيبدأ بيها، وفحص بيثبت إن كلام العنوان الأول اتقاس فعلاً. مجاني، بدون مفتاح. |  | قبل ما تتكتب فكرة الفيلم، وقبل ما يتحدد العنوان | **إلزامي** |
| [`skills/scene-description/SKILL.md`](skills/scene-description/SKILL.md) | مواصفة اللقطة: JSON لكل لقطة بأرقام بالإطارات وإحداثيات، بتتكتب قبل كود البناء. |  | بعد الخطة وقبل الرندر | **إلزامي** |
| [`skills/studio-standard/references/brand-context.md`](skills/studio-standard/references/brand-context.md) | البريف الدائم، ملك studio-standard: المسارين، سقفه بكلامه، اللى بيحتفظ بيه واللى عمره ما بياخده، والصوت. |  | قبل أى سطر أو أى فريم | **إلزامي** |
| [`skills/creative-script/references/ar-ai-tells.md`](skills/creative-script/references/ar-ai-tells.md) | بلاك ليست علامات الذكاء الاصطناعى فى المصرى، ملك creative-script، والنسخة اللى البوابة بتقراها جوه نفس المجلد. |  | كل كابشن وعنوان وسطر على الشاشة | **إلزامي** |
| [`skills/2d-documentary/SKILL.md`](skills/2d-documentary/SKILL.md) | لين المستندى 16:9: خمس خطوات وسبع بوابات، وحوار الشخصيات المقطوعة 2D جوه مجموعات Three.js 3D حقيقية، وكاميرا عايمة، وقياسات الأمان، وميزانيات المؤثرات، وفحص التسليم. |  | أى فيلم مستندى أو شرح مش رأسي | اختياري |
| [`skills/hollywood-story-craft/SKILL.md`](skills/hollywood-story-craft/SKILL.md) | حرفة هوليوود: القصة الأول، الجاذبية، رغبة الشخصية وعيبها. |  | وقت كتابة القصة قبل أي رسم | اختياري |
| [`skills/kids-story-structure/SKILL.md`](skills/kids-story-structure/SKILL.md) | بنية حلقة الأطفال ٣-١٠: خطاف، أمان، سؤال وسكتة، منعطف قصير، هبوط هادي. |  | مع حرفة هوليوود في حلقة أطفال | اختياري |
| [`skills/masha-engagement-deconstruction/SKILL.md`](skills/masha-engagement-deconstruction/SKILL.md) | تشريح ماشا والدب: ليه الطفل بيتعلق بيها وإزاي ناخد الشدة للقيم. |  | في كتابة القصة ومراجعتها | اختياري |
| [`skills/virtues-golden-mean/SKILL.md`](skills/virtues-golden-mean/SKILL.md) | الفضائل كوسط بين طرفين، والأخلاق كنتيجة محسوسة مش خطبة. |  | في كتابة القصة ومراجعتها | اختياري |
| [`skills/notanextra-whatif-story-engine/SKILL.md`](skills/notanextra-whatif-story-engine/SKILL.md) | محرك قصص ماذا لو (أمر المالك 2026-12-21): كتابة وإخراج كارتون 6-8 دقائق بصيغة المخاطب بنفس جرامر المرجع المقاس — شخصيات سوداء الرأس ببدل ملونة، مسرح لافندر مسطح، أشعة قطرية، نكت لافتات، كاميرا ثابتة، لقطة 2.9 ثانية. قصص أصلية فقط. |  | لما المالك يطلب كارتون أو قصة زي المرجع | **إلزامي** |
| [`skills/story-excitement/SKILL.md`](skills/story-excitement/SKILL.md) | قانون وبوابة القصة الشيقة (أمر المالك 2026-12-21): كل فيلم قصة يعلن الرهانات والساعة والخطر والانعكاس المزروع وفواصل التشويق ودفتر فجوات الفضول وقمم المشاعر المؤقتة والنهاية المستحقة؛ بطولة هوك وسلّم ري-هوك (شورتس 7-10ث، متوسط 15-22ث، طويل 30-45ث)؛ تدقيق تشويق بالتوقيتات والملل = رفض قبل الرندر. أجهزة مستخلصة من القصص القرآني (أحسن القصص، يوسف 12:3) والقصص الحقيقية المشهورة كإلهام بنيوي فقط بشخصيات أصلية؛ فيتو احترام: لا اختراع أو تغيير لنص قرآني، الآيات موثقة ومنسوبة فقط، لا تصوير للأنبياء افتراضيًا، لا سخرية، والقصص الحقيقية موثقة بمصدرين ومُعاد صياغتها بأصالة. |  | في مرحلة القصة/السكريبت لأي فيلم قصة، قبل قائمة اللقطات والرندر؛ ويعاد التدقيق على النسخة النهائية | **إلزامي** |
| [`skills/viral-mechanism-router/SKILL.md`](skills/viral-mechanism-router/SKILL.md) | بيوجّه ميكانيزم الفيلم حسب النوع والهدف والمدة والمشاهد الأول قبل ما السكربت يتكتب، مع موانع كل ميكانيزم ودراستين مقيسين لـ١٠٠ فيديو. |  | المرحلة صفر ومرحلة الفكرة، قبل السكربت، ولما المالك يطلب أفكار. | **إلزامي** |
| [`skills/keyword-outlier-recommendations/SKILL.md`](skills/keyword-outlier-recommendations/SKILL.md) | بيرتب الكيورد والأوت لاير والعنوان والتاجز بمعادلة معلنة بدل سكور صندوق أسود: سكور كيورد ٠-١٠٠ من الطلب والنمو وصلة النيتش والمنافسة، ومضاعف الأوت لاير وVPH، وسكور عنوان معلن بسكربت. |  | مرحلة الفكرة والتغليف، لما تختار بين صياغات أو بين عناوين. | اختياري |
| [`docs/VIDEO_BRIEF.md`](docs/VIDEO_BRIEF.md) | صفحة تتعبّى لكل فيلم قبل السكربت: المصدر والجمهور والطلب والفكرة والميكانيزمات والتغليف وإعلان الهوك والستوري والاحتفاظ والإحساس والشكل والعربي والصوت والسكورين وحكم البوابة والرفع وأرقام ما بعد النشر. كل سطر بيسمّي المهارة اللي بتملكه، والحقل الفاضي = رسوب. |  | قبل أول سطر سكربت في كل فيلم. | **إلزامي** |

## ٢. الشكل

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/drawing-and-colour/SKILL.md`](skills/drawing-and-colour/SKILL.md) | الفريم المرسوم: طبقات الخلفية، شريط الأرض، ميزانية ألوان الطاقم، والأحجام اللى بتتشاف على موبايل مكتوم. |  | وقت رسم أو تجهيز لقطة | **إلزامي** |
| [`skills/character-design/SKILL.md`](skills/character-design/SKILL.md) | الطاقم: عيلة رسم واحدة، نسب تبان على الموبايل، سيلويت ووش وتعبيرات. |  | قبل تحريك أى شخصية | **إلزامي** |
| [`skills/costume-and-wardrobe/SKILL.md`](skills/costume-and-wardrobe/SKILL.md) | مين الشخص فى لمحة: فرق سيلويت واحد لكل شخصية، علامات الدور، واستمرارية اللبس. |  | فيلم فيه شخصيات متكررة | اختياري |
| [`skills/production-design/SKILL.md`](skills/production-design/SKILL.md) | العالم: الديكور كحجة للميكانيزم، استعارة واحدة، حقيقة البروب، والمقاس، وترتيب العين. |  | بعد النص وقبل لستة اللقطات | **إلزامي** |
| [`skills/cinematography/SKILL.md`](skills/cinematography/SKILL.md) | الكاميرا فين: ست طبقات لكل لقطة، الحجم، الزاوية، العدسة، حركة واحدة مقفولة، والثبات فى الآخر. |  | وقت كتابة اللقطات | **إلزامي** |
| [`skills/lighting/SKILL.md`](skills/lighting/SKILL.md) | مفتاح واحد لكل مشهد مكتوب: الاتجاه، الارتفاع، النعومة، واللى يفضل غامق. |  | فريم فلات أو الشخصية مش منفصلة عن الخلفية | اختياري |
| [`skills/colour-and-grade/SKILL.md`](skills/colour-and-grade/SKILL.md) | خمس ألوان كأدوار، قاعدة الأكسنت، تباين النص، وتدريج لكل فصل. |  | أول الفيلم أو الفريم طينى | اختياري |
| [`skills/depth-texture-3d/SKILL.md`](skills/depth-texture-3d/SKILL.md) | خمس طبقات عمق بقيم وتشبع وضبابية مختلفة، وشمس غروب متوهجة، وأرضية حبيبات صغيرة، وشخصيات بإضاءة حافة وظلال. |  | لما الرسم يبان فلات أو الخلفية مفيهاش عمق | اختياري |
| [`skills/camera-angles/SKILL.md`](skills/camera-angles/SKILL.md) | اقرا زاوية الكاميرا من المصدر، اكتبها فى الخطة كأرقام، وارفض أى لقطة مش مطابقة. |  | قبل تخطيط اللقطة، أو لما الشكل يبقى غلط وهو أصله كاميرا | **إلزامي** |
| [`skills/frame-layout/SKILL.md`](skills/frame-layout/SKILL.md) | حط العدادات والعناوين والحكم والنداء على قواعد مقاسة: نطاقات، مسافات، ومقاس يتظبط على العمود. |  | لما الخط يبقى صغير أو حاجتين يتلخبطوا | **إلزامي** |
| [`build/frame_layout.py`](build/frame_layout.py) | حلّال التوزيع: أعمدة أو صفوف، ومقاسات تتظبط على العمود، وقياس التلخبط. |  | أى فيلم فيه كلام على الشاشة | **إلزامي** |
| [`skills/kids-colour/SKILL.md`](skills/kids-colour/SKILL.md) | ألوان وتباين الأطفال وإيه اللي بيتعبهم، وقواعد إمكانية الوصول. |  | في التصميم والجريد لشغل الأطفال | اختياري |
| [`skills/scene-composition/SKILL.md`](skills/scene-composition/SKILL.md) | تكوين السين (2026-12-19): ثلاث طبقات عمق، قاعدة الأثلاث وخطوط قيادة، مكان البطل ومقاسه، الكراود، الاستمرارية، واختبار القراءة الصامتة. |  | مرحلة الستوري بورد وفريم الإثبات | **إلزامي** |
| [`skills/background-art/SKILL.md`](skills/background-art/SKILL.md) | رسم الخلفية (2026-12-19): منظور، بروبس بتحكي القصة، باليت دافية مقفولة، فصل طبقات بارالاكس، لافتات عربي في طبقة الرندر. |  | مرحلة الشكل قبل الرندر | **إلزامي** |
| [`skills/element-distribution/SKILL.md`](skills/element-distribution/SKILL.md) | توزيع العناصر (2026-12-19): كل عنصر في مكانه الصح في المكان الحقيقي — لجنة الامتحان صفوف بالطول والعرض وممرات ومنظور، مخطط توزيع قبل الرسم، فحص تصادم وخطوط نظر. |  | مرحلة الستوري بورد والشكل | **إلزامي** |
| [`skills/reference-image-pull/SKILL.md`](skills/reference-image-pull/SKILL.md) | أكبر صورة حقيقية ممكن تتسحب من بوست عام: تعديل رابط الـCDN بدل تصوير الصفحة، وبعدها الميتاداتا، والاسكرين شوت آخر حل. وبيسجّل صاحب الصورة. | رابط بوست أو بين أو ثامبنيل أو صفحة قناة → أكبر ملف صورة حقيقي + مصدره وصاحبه | وقت بناء ريفرنس بورد أو ثامبنيل، أو لما الريفيرنس يبان سوفت. **مش** لـ: لصور ورا تسجيل دخول من غير متصفح صاحبها المسجّل، ومش تصريح بإعادة استخدام شغل حد | اختياري |
| [`skills/emotion-prompt-library/SKILL.md`](skills/emotion-prompt-library/SKILL.md) | ورقة لكل إحساس (١٤) فيها الإضاءة والصوت والوش والجسم والصوت والكاميرا واللون، وقالب بيتحوّل لبرومبت توليد. سطر الموسيقى معلَّم لأن مسارات المستودع من غير موسيقى إلا لو المالك طلب سكور. |  | لما إحساس اللقطة يتعلن في السكربت أو الخطة، ووقت التوليد لأى صورة أو كليب. | اختياري |
| [`skills/sentence-to-image/SKILL.md`](skills/sentence-to-image/SKILL.md) | كادر واحد لكل جملة: الوضعية والوش والنظرة والحاجة اللي في الإيد والكاميرا، ويتحوّلوا لبرومبت صورة جاهز للنسخ، مع ميزانية كادر (الجملة الأطول من ٤.٥ ثانية بتتقسم من نقطة التحوّل)، وبوابة «من غير كابشن» بترفض الكادر اللي محتاج الكابشن، وقواعد كت وصل سريع، وفولدر تسليم للمونتاج. فيها قاعدة مؤذن ٢١ ديسمبر و٥٠ قاعدة مصدرها موثّق R01-R50 في SOURCES.md. | السكريبت بتوقيتاته، صورة ريفنس الشخصية واللوك، هوية القناة والمناطق الآمنة → build/frames/<film>/frames.json، صورة PNG لكل كادر باسم sNN_slug.png، ملف PROMPTS.md، وcontact sheet | بعد السكريبت وقبل توليد أي صورة أو دفع أي تكلفة، وأي فيلم بيطلع كابشن فوق صور مش ليها علاقة. **مش** لـ: مش بيكتب السكريبت ولا بيختار اللبس ولا بيرندر الفيلم ولا بيضيف الصوت؛ الرندر مسؤولية مالك الرندر | **إلزامي** |
| [`skills/character-beauty-law/SKILL.md`](skills/character-beauty-law/SKILL.md) | قانون جمال الشخصية، نسخة standalone صريحة (أمر المالك 2026-12-21): كل شخصية جميلة أولًا — تناسب، عيون كبيرة معبّرة، سيلويت نضيف على 168px، شعر/حجاب مهندم، لبس أنيق معبّر عن الطبع، وشعر الوجه معلن (البطل الشاب حليق افتراضيًا)؛ روبريك بروف فريم وجه/تناسب/سيلويت/شعر/لبس/لون متوسط ≥8 ولا محور <7 قبل الرندر؛ والريج يحافظ على الجمال المعتمد في أقصى البوزات. مستخرج بلا تعارض من أقسام character-design + character-rigging ويطابق نسخة ai-cinema-director مهيأة للبروف المحلي. |  | مرحلة الكاست/التصميم لأي فيلم فيه شخصيات، قبل الرندر الكامل | **إلزامي** |
| [`skills/natural-colour-palettes/SKILL.md`](skills/natural-colour-palettes/SKILL.md) | مكتبة الباليتات الطبيعية، نسخة standalone صريحة (أمر المالك 2026-12-21): 8 عائلات مستوحاة من الطبيعة بهيكسات مقفلة 60/30/10، قانون الألوان الحيوية (L50≥52، كروما p90≥52، هايلايت 2-5% فوق L90، دفء b*≈+16، ظلال بنفسجية مشبعة، بلا ACES على اللون المرسوم)، حيوية طبيعية بكروما هرمية، تورنمنت باليت 5-8 إلى 3، وجريد متماسك؛ ومرجع palette-families للرامبات. مستخرجة بلا تعارض من أقسام palette-and-costume-casting وتطابق نسخة ai-cinema-director مهيأة لقفل هيكس وقياس محلي. |  | مرحلة الإخراج الفني قبل الرندر؛ وتتقاس تاني على الستريب النهائي | **إلزامي** |
| [`skills/platform-text-safe-zones/SKILL.md`](skills/platform-text-safe-zones/SKILL.md) | مكان الكتابة على فيديو 9:16: مناطق آمنة لكل منصة بأرقام البكسل، قوالب أوفرلاي، وبوابة QC. أمر مالك 2026-12-21 (ريل عبدالرحمن خالد، والشرح مستثنى): هوك النص فوق في منطقة الـpill x140-760 وy300-420 (سطرين معلنين ممكن يوصلوا y560، وممنوع ينزل تحت خط العين)؛ قفل خط العين y640 والباند 600-700 ومركز الصندوق في ±20px عبر القطع والزووم؛ الكابشن وسط-تحت y990-1240؛ المنطقة الخضراء x120-888 وy288-1248 (تحت y840 من x120 لـ780)؛ والمنطقة الحمرا — فوق y<288، تحت y1248-1920، والريل اليمين x780-1080 تحت y840 — فيتو صريح مش تحذير. | فريم الماستر 1080x1920 المقاس وكل صندوق نص متحدد hook أو eyes أو caption → حكم مكان لكل صندوق من qc_safe_zones.py؛ أي صندوق في المنطقة الحمرا يفشل | وقت التخطيط والـQC قبل الرندر، لأي لاين بيحرق نص. **مش** لـ: مش مصدر تاني للقواعد: السكيل هو الحاكم عند أي تعارض، ومش للشرح/الإكسبلينر | **إلزامي** |

## ٣. الحركة

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/movement-and-animation/SKILL.md`](skills/movement-and-animation/SKILL.md) | حركة جسم يقدر يعملها: من وضع لوضع، تلامس، وزن، تباطؤ، واستباق. |  | أى حاجة بتتحرك | **إلزامي** |
| [`skills/performance-and-emotion/SKILL.md`](skills/performance-and-emotion/SKILL.md) | التمثيل والإيموشن من غير حوار: وش وعين وحواجب وخط جسم وتوقيت. |  | لما تكتب اللقطات وفي المراجعة | اختياري |
| [`skills/background-motion/SKILL.md`](skills/background-motion/SKILL.md) | حركة الخلفية (2026-12-19): دقة الساعة، المروحة، الأعلام، طيارة الورق، حياة الكراود — أرقام وميزانية هدوء وربط بالصوت. |  | مرحلة تصميم الحركة | **إلزامي** |
| [`skills/faces-expressions/SKILL.md`](skills/faces-expressions/SKILL.md) | الوشوش (2026-12-19): وش الاستيك مان الأسود + ريغ وش البطل؛ رقبة لاصقة بدون فجوة، العين تتحرك قبل الراس، رمشة كل ٢-٤ ثواني. |  | تصميم الشخصية وكل بيت تمثيل | **إلزامي** |
| [`skills/hollywood-camera-movement/SKILL.md`](skills/hollywood-camera-movement/SKILL.md) | تحريك الكاميرا زي هوليوود 3D: كادر وعدسات وحركات مرقمة ووصفات لكل نوع (ملحمي/رومانسي/الكل) وبارالاكس محلي، من أفضل 100 مصدر تصوير. |  | كل فيلم كارتون افتراضيًا في الخطة والرندر والمونتاج | **إلزامي** |
| [`skills/anti-robotic-natural-motion/SKILL.md`](skills/anti-robotic-natural-motion/SKILL.md) | قانون الحركة الطبيعية ضد الروبوتية، نسخة standalone صريحة (قانون المالك 2026-12-21): ease في كل حتة، بلا حركة خطية ثابتة السرعة، anticipation/overshoot/settle، أقواس مش خطوط مستقيمة، overlap وfollow-through (الإيدين ورا الجذع 2-4 فريم)، حركة ثانوية، نقل وزن وتنفس في الـidle (بلا تجميد >0.5ث)، توقيت متنوع، العين والراس يقودوا؛ وبوابة QC بفريمات متعينة. مستخرج بلا تعارض من قسم character-rigging ويطابق نسخة ai-cinema-director مهيأة لمنحنيات الريج المحلي. |  | تخطيط/رندر/QC أي شخصية بتمثّل؛ وبروف الريج قبل الرندر الكامل | **إلزامي** |

## ٤. البناء

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/render-pipeline/SKILL.md`](skills/render-pipeline/SKILL.md) | الطريق من التايم لاين للفيلم: فريمات حتمية، كابشن عربى صح، صوت، وترميز وتسليم. |  | كتابة أو إصلاح كود البناء | **إلزامي** |
| [`studio`](studio) | الأمرين اللى أى حد محتاجهم: doctor بيفحص الماكينة، demo بيرندر الفيلم المرفق ويحكم عليه. |  | أول تشغيل بعد الكلون | **إلزامي** |
| [`build/studio.py`](build/studio.py) | محرك الفريمات: الكانفس، الألوان، الخط، IK، الأشكال، وتسجيل التليمترى. |  | كتابة فيلم أو تعديل رسم الشكل | **إلزامي** |
| [`build/kit.py`](build/kit.py) | بروبات مشتركة للأفلام: صناديق، سير، أبواب، لمبات، عدادات. |  | فيلم محتاج جسم موجود قبل كده | اختياري |
| [`build/cmplib.py`](build/cmplib.py) | طاقم ومسرح مسار المقارنة: الجسم المصمت الافتراضى، والتخانة ١.٣٥، وظل التلامس، والمسرح بتلات مستويات. |  | بناء فيلم مقارنة بلوحتين | **إلزامي** |
| [`build/motion.py`](build/motion.py) | الريج مبنى على قواعد الحركة: أهداف مش زوايا، أقدام مزروعة، مفتاح كل ٣ فريمات. |  | الحركة طايرة أو بتزحلق | اختياري |
| [`build/audio.py`](build/audio.py) | ميكسر الصوت: بيد واحد، فولى، صمت مقصود، و-١٤ LUFS. |  | فيلم فيه صوت | اختياري |
| [`build/layout_log.py`](build/layout_log.py) | بيسجّل كل ليبل وبروب ومفصل وقت الرندر، عشان البوابة تقيس بدون OCR. |  | دايمًا مع الرندر | اختياري |
| [`build/plan.py`](build/plan.py) | خطوة الخطة: بتكتب بلان الفيلم من الفكرة والخطّاف ومصدر مقاس، وبترفض مصدر المكتبة ما قاستهوش. |  | قبل المواصفة | **إلزامي** |
| [`build/deconstruct.py`](build/deconstruct.py) | بيحوّل فيديو مرجعى لبروفايل مقاس: الطول، القطعات، طاقة الحركة، مكان الـpayoff، وأول فريم. |  | مصدر جديد بيدخل المكتبة | **إلزامي** |
| [`skills/video-deconstruction/SKILL.md`](skills/video-deconstruction/SKILL.md) | تفكيك اى فيديو مرجعى فريم فريم عبر 8 وحدات: القصة والسيكولوجيا، الاحتفاظ، العمق والاضاءة، الكاميرا، اتجاه الشخصيات، الميكانيكا، النص والصوت، لانتاج مواصفات دقيقة وبرومبتات اعادة انتاج. |  | المرحلة 1 من البايبلاين، قبل build/deconstruct.py | **إلزامي** |
| [`build/spec_check.py`](build/spec_check.py) | بوابة قبل الرندر: فحص الكود والمواصفة، تزامن العداد، حدود الكابشن، والوقت الميت. |  | بعد المواصفة وقبل الرندر | **إلزامي** |
| [`build/film1..7,10,11,12.py, build/stick1.py`](10) | ملف لكل فيلم، مكتوب على مواصفته. film7 هو المرجع لفيلم جديد. |  | بعد ما المواصفة تعدى | **إلزامي** |
| [`build/plans/`](build/plans/) | خطة كل فيلم، ونسخها المفحوصة اللى البوابة بتقارن بيها. مواصفة اللقطات بتتكتب محليًا في build/specs/ وbuild/ishraq/ ومش بتتحفظ في الريبو: المواصفة هي الفيلم، والريبو ده public. |  | دايمًا قبل الرندر | **إلزامي** |
| [`audio-library/`](audio-library/) | ٨ أصوات وبيد CC0، وaliases.json بيوصّل مسارات الإنتاج بيها عشان الكلون النضيف يرندر. |  | رندر بدون مكتبة إنتاج | اختياري |
| [`fonts/`](fonts/) | خطوط نوتو عربى وDejaVu بتراخيصها. تشكيل العربى محتاج libraqm ومعاهم. |  | دايمًا | اختياري |
| [`build/camera.py`](build/camera.py) | موديل الكاميرا الواحد: يقرا اللقطة من الخطة ويرجّع الصفوف، ويقيس نفس الحاجات من الفريم. |  | أى فيلم له بلوك كاميرا | **إلزامي** |
| [`engine/2d-documentary/`](engine/2d-documentary/) | محرك الخطوة الخامسة للين المستندى: Remotion و @remotion/three، مجموعة واحدة، وريج شخصية بأربع زوايا وتسع تعبيرات، ومشهد واحد، وكاميرا عايمة، وحاسبة مسافات. |  | لإثبات مشهد قبل تصوير الفيلم كله | اختياري |
| [`build/tunnels1.py`](build/tunnels1.py) | فيلم الأربع أنفاق: أربع لوحات متساوية، كادر واحد ثابت، أربع شخصيات على نفس الصخر بأربع سرعات، وهيدر بيتقلب عند ٢٩ ثانية. رسم Pillow وصوت متولّد بالكود. |  | مقارنة رباعية في كادر واحد | example |
| [`skills/3d-to-ai-pipeline/SKILL.md`](skills/3d-to-ai-pipeline/SKILL.md) | تثبيت الشخصية والوضعية والكاميرا في 3D قبل التوليد بالذكاء الاصطناعي. |  | في كل لقطة قبل التوليد | اختياري |
| [`skills/explainer-motion-graphics/SKILL.md`](skills/explainer-motion-graphics/SKILL.md) | أدابتر الشرح والموشن جرافكس (2026-12-19): بايبلاين storytelling-explainer + لغة الموشن الرقمية مدموجين في wow — بوابة Stage 0 للشرح، بوابة اعتماد صورة البداية، طبقات L0-L4، كاميرا 2.5D، صوت ذهبي، ودفتر أصوات عناصر متعدد الطبقات. إلزامي لأي فيلم شرح 16:9. |  | أي فيلم شرح، قبل السكربت والرندر | **إلزامي** |
| [`skills/character-rigging/SKILL.md`](skills/character-rigging/SKILL.md) | ريج شخصيات v2 (رفض المالك 2026-12-21): ريج دمية مفصلية + محرك PIL شغال scripts/rig_engine.py (مفاصل، مشي/إيماءات/فيزيم عربي/رمش/تعابير، بروب على عظمة الإيد، سينات مرسومة FG/MG/BG)؛ موجّه لينات، بوابة لهجة مصرية قاهرية، بريسيت ألوان، ري-هوك للميد-فورم، سيف زون موحدة؛ أنيميشن كامل فقط وكليب إثبات ريج قبل الرندر. |  | أي شخصية بتمثّل (افتراضي)، قبل الرندر | **إلزامي** |
| [`skills/professional-rig-anatomy/SKILL.md`](skills/professional-rig-anatomy/SKILL.md) | Professional rig anatomy (owner v3 rejection 2026-12-21): declared H proportions, true joint pivots, palm/thumb orientation veto, feet grounding/contact shadow, gap=0px, Disney-12 measurable natural movement. |  | any character film, before render | **إلزامي** |
| [`skills/camera-framing-distribution/SKILL.md`](skills/camera-framing-distribution/SKILL.md) | Camera framing distribution gate (2026-12-21): wide/full >=25% runtime, medium >=35%, MCU <=25%, close <=15%, tight streak <=2, eye-line y640, hook y300-420, captions y990-1240. |  | shot list + final cut | **إلزامي** |
| [`skills/drawing-beauty-proof-gate/SKILL.md`](skills/drawing-beauty-proof-gate/SKILL.md) | Drawing beauty proof gate (2026-12-21): lineup/turnaround/hand/pose/expression/start-frame proof, avg>=8/no axis<7, anatomy+palm>=8, owner start-frame approval. |  | before generation/render spend | **إلزامي** |

## ٥. المونتاج والصوت

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/edit-and-rhythm/SKILL.md`](skills/edit-and-rhythm/SKILL.md) | المونتاج: طول اللقطة، الثبات، معنى الانتقال، شبكة الإيقاع، وحجم الخط. |  | وقت ضم اللقطات | **إلزامي** |
| [`skills/sound-and-music/SKILL.md`](skills/sound-and-music/SKILL.md) | تلات طبقات (بيد، فولى، نقطة)، خريطة الكيو من توقيتات الحركة، والصمت كأداة، و-١٤ LUFS. |  | أى فيلم فيه صوت | اختياري |
| [`skills/voice-and-captions-sync/SKILL.md`](skills/voice-and-captions-sync/SKILL.md) | تعليق صوتى بالذكاء الاصطناعى مع توقيتات الكلمات، وسقف سرعة 1.08x، وكابشن عربى صحيح الاتجاه. |  | لما الفيلم فيه سرد أو كابشن متزامن مع الكلام | اختياري |
| [`skills/audio-synthesis-foley/SKILL.md`](skills/audio-synthesis-foley/SKILL.md) | موسيقى ومؤثرات صوتية أصلية 100% مولّدة برمجياً بدون أصول خارجية. |  | لما الفيلم محتاج موسيقى أو مؤثرات ومفيش أصل مرخّص | اختياري |
| [`skills/sound-library-sfx/SKILL.md`](skills/sound-library-sfx/SKILL.md) | مكتبة أصوات شاملة: أي صوت (خطوات، دقة ساعة، انتقالات، ورق، سير، ختم، رسايل، أجواء) من مكتبة CC0 ومصادر مرخصة، في ليرز منفصلة جنب صوت الراوي. |  | في مرحلة الصوت لكل فيلم قبل الرندر النهائي | **إلزامي** |
| [`skills/montage-editing/SKILL.md`](skills/montage-editing/SKILL.md) | مونتاج احترافي: قائمة قرارات قص قصصية، قاعدة ميرش الستة، أنواع مونتاج آيزنشتاين، قص على الحركة، J/L cuts، إيقاع، وكل طبقات الصوت مع بعض من غير حذف الراوي أو الأصوات. |  | في مرحلة المونتاج لكل فيلم قبل الرندر النهائي | **إلزامي** |
| [`skills/quran-and-hadith/SKILL.md`](skills/quran-and-hadith/SKILL.md) | الآية بصوت الشيخ مشاري راشد العفاسي بتحقق، والحديث بنص ومصدر. |  | في مرحلة الصوت وقبل الـ QA | اختياري |
| [`skills/voice-casting-and-narration/SKILL.md`](skills/voice-casting-and-narration/SKILL.md) | اختيار أصوات مختلفة فعلاً بدل راوي واحد مسطح، وفحصها بأرقام. |  | في مرحلة الصوت وقبل المونتاج | اختياري |
| [`skills/emotional-voice-storytelling/SKILL.md`](skills/emotional-voice-storytelling/SKILL.md) | حكي صوتي بمشاعر (2026-12-14): أفضل 20 حكواتي و20 كتاب حكي، خريطة قوس المشاعر لكل نبضة، توصيف مشاعر الشخصية وهى بتتكلم (حالة داخلية، جسم، نفس، سرعة، حدة، حجم، وقفات، تأكيد)، ورقة توجيه صوت، وآليات اندماج الدماغ. إلزامي في السكريبت والخطة والصوت والبوابة. |  | كل فيلم، جنب creative-script وperformance-and-emotion وsound-and-music | **إلزامي** |

## ٦. الحكم

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/qa-gate/SKILL.md`](skills/qa-gate/SKILL.md) | آخر بوابة قبل التسليم: بتشغّل الفحوصات المقاسة على الملف المرمّز وبترفض توقّع بوابة ما اتفحصتش. |  | قبل كل تسليم وبعد أى تعديل | **إلزامي** |
| [`gate.py`](gate.py) | قاضى الفيلم: ٣١ فحص مقاس على الملف المرمّز. الفيلم اللى ملوش فيديو مصدر بيشتغل بـ--exemption: إعفاء مسمّى ومثبّت بالـsha256 بيحل محل البروفايل الغايب بالسبيك، والحكم بيطلع EXEMPTED بكود ٣، وREFUSED بكود ١ لو فيه فشل. |  | بعد الرندر وتدقيق الحركة | **إلزامي** |
| [`measure.py`](measure.py) | قياس مستقل للملف المرمّز، مكتوب من الأول عشان مايشاركش كود البناء. |  | لما ماتثقش فى أرقام البانى | اختياري |
| [`build/motion_qa.py`](build/motion_qa.py) | تدقيق الحركة: خلوص الركبة، زحلقة القدم، نوافذ الدوران، تماثل ٩٠°، وسترب فريمات لازم حد يبص عليه. |  | بعد كل رندر | **إلزامي** |
| [`build/density_check.py`](build/density_check.py) | بوابة الكثافة: كثافة الحواف، ألوان، الخط المضيء فى الجسم، ومقاس الشخصية مقابل الأصل. |  | قبل التغليف على كل فيلم | **إلزامي** |
| [`build/score.py`](build/score.py) | بيقارن الفيلم ببروفايل أصله ويطبع كارت نتيجة. |  | بعد البوابة | **إلزامي** |
| [`build/pose_audit.py`](build/pose_audit.py) | تدقيق هندسة الريج من لوج الحركيات: ركب، حوض، رجل خلفية، خطوة، دوران. |  | وضعية شكلها غلط | اختياري |
| [`build/silhouette.py`](build/silhouette.py) | شكل جسم الأصل كهدف: تقاطع السيلويت بينه وبين بتاعنا فى نفس اللحظة. |  | الشكل بيبان غلط وعايز تعرف قد إيه | اختياري |
| [`build/fidelity.py`](build/fidelity.py) | فحصين العين بتعملهم، بالأرقام، اتضافوا بعد ما فيلم البوابة قالت عليه CLEAN واترفض. |  | بعد رفض البوابة ماشافتهوش | اختياري |
| [`skills/qa-gate/check.py`](skills/qa-gate/check.py) | بوابة الإيقاع والخطّاف بالأرقام: طاقة الفريم، أول كابشن، عدد الكابشنات. |  | عايز أرقام الإيقاع بدون البوابة الكاملة | اختياري |
| [`skills/success-factors/SKILL.md`](skills/success-factors/SKILL.md) | مية عامل بينجحوا الشورت، كل واحد قاعدة وفحص، وتقييم بالمجموعات. |  | وقت التخطيط وقبل التسليم | اختياري |
| [`skills/virality-and-algorithm/SKILL.md`](skills/virality-and-algorithm/SKILL.md) | الناقد: بيقرأ الفيلم النهائى على أنماط مقاسة من فيديوهات فوق ١٣ مليون، ويقدر يرفضه. |  | بعد البوابة الفنية وقبل التغليف | اختياري |
| [`build/exemptions/tunnels1.exemption.json`](build/exemptions/tunnels1.exemption.json) | إعفاء مسمّى بمثابة سبيك مكتوب: بيقول ليه مفيش فيديو مصدر، وبيثبّت السبيك بالـsha256، وبيحدد الفحوص اللى بتتحول للسبيك. البوابة بترفض الإعفاء القديم أو السبيك المعدّل. |  | فيلم مبني على سبيك مكتوب مش على فيديو مقاس | **إلزامي** |
| [`skills/safety-and-ethics/SKILL.md`](skills/safety-and-ethics/SKILL.md) | الأمان النفسي والتصميم الأخلاقي: مفيش تخويف ولا إدمان مقصود. |  | من الـ brief لحد النشر | اختياري |
| [`skills/virality-score-gate/SKILL.md`](skills/virality-score-gate/SKILL.md) | الدرجة الرقمية للفيلم قبل وبعد الرندر: سكور من ٠ لـ١٠٠ بمجال، وحكم PASS/FIX/REJECT، وإصلاحات مرتبة برافعة واحدة، من المحلل المدمج في tools/virality-analyzer/. مقروءة فقط لحد ما تتعاير على أفلام منشورة في المسار. |  | عند تثبيت السكربت والتغليف قبل أى صرف، وعلى الملف النهائي قبل الرفع، وبعد النشر للمعايرة. | **إلزامي** |
| [`tools/virality-analyzer/virality/__main__.py`](tools/virality-analyzer/virality/__main__.py) | الـCLI اللي بيشغّل بوابة الدرجة: مكتبة قياسية وffmpeg، بدون مفتاح ولا نت. بيقيّم سكربت قبل الرندر أو ملف نهائي بعده، ويرتب نسخ، ويقرا CSV الاحتفاظ، وكود الخروج هو الحكم. |  | كل مرة skills/virality-score-gate/SKILL.md يقول شغّله. | اختياري |

## ٧. بعد الفيلم

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/marketing-and-distribution/SKILL.md`](skills/marketing-and-distribution/SKILL.md) | التغليف: العنوان، فريم الثمبنيل، الوصف، الهاشتاج. كل قاعدة مستندة على تيرداون بالـid. |  | بعد المونتاج وقبل أى رفع | **إلزامي** |
| [`skills/viral-thumbnail-design/SKILL.md`](skills/viral-thumbnail-design/SKILL.md) | تصميم الثمبنيل والتغليف بترتيب أولويات (الهوك وفريم صفر، العنوان، الثمبنيل المخصص، ثم الجمال): ١٠ قواعد أساسية ومرجع مصنّف بالأدلة، اختبارات فجوة الفضول، قاعدة العناصر الثلاثة، صندوق أمان واحد حاكم، خطوط sticker-lift، اختبارات الطابع والأبيض والأسود، حرفة النسبة الذهبية، وقياس صحيح حسب الصيغة (Test & Compare للطويل فقط). |  | قبل كتابة السكربت أو الرندر، ومرة تانية وقت التغليف | **إلزامي** |
| [`skills/titan-business-growth/SKILL.md`](skills/titan-business-growth/SKILL.md) | بريف بيزنس بيتحوّل لخطة تسويق وخطة فيلم: سوق، عرض، سعر، اعتراضات، سرد، خطّافات، صفحة هبوط. |  | بيزنس محتاج تمركز وعروض مسعّرة | اختياري |
| [`skills/titan-business-growth/generate.py`](skills/titan-business-growth/generate.py) | بيولّد خطة التسويق من البريف، والـCI بيشغّله بـ--check عشان أى انحراف يفشّل البيلد. |  | البريف اتغيّر | اختياري |
| [`skills/titan-business-growth/film_handoff.py`](skills/titan-business-growth/film_handoff.py) | الملف الوحيد فى المهارة اللى يعرف إن فيه خط أفلام: بيحوّل الخطة لبريف فيلم. |  | خطة تسويق لازم تغذّى فيلم | اختياري |
| [`docs/PRE_PUBLISH_CHECKLIST.md`](docs/PRE_PUBLISH_CHECKLIST.md) | البوابة الأخيرة قبل أى رفع، في عشرة بنود: الفيلم بيعدّي بوابته، الطلب ورا الفكرة، الهوك المعلن، فريم صفر والثمبنيل وعد واحد، الشكل وقاعدة الحجاب في المسار، العربي المكتوب والمنطوق، الصوت وقاعدة الموسيقى، الدرجة المسجلة، سلامة الرفع، والتقرير. بند مش متأشّر يعني مفيش رفع. |  | قبل كل رفع، يدوي أو مجدول. | **إلزامي** |
| [`docs/CALIBRATION_LOG.md`](docs/CALIBRATION_LOG.md) | سطر لكل فيلم منشور: سكور قبل وبعد والمجال، وبعدين أرقام ٤٨ ساعة و٧ أيام من الأناليتكس. الأوزان بتتحرك بس فوق أرضية ٥٠٠ مشاهدة، برافعة واحدة. |  | بعد كل نشر، عند ٤٨ ساعة و٧ أيام. | **إلزامي** |

## الطاقم والخط

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`agents/README.md + agents/<role>/`](agents/README.md) | الطاقم: ٣٨ دور فى ١٣ قسم، لكل دور PROMPT.md وSKILL.md وفحص. دور بلا فحص مش دور. |  | فيلم كبير يتقسم، أو عايز تعرف مين مسؤول عن إيه | **إلزامي** |
| [`skills/agent-design/SKILL.md`](skills/agent-design/SKILL.md) | ترتيب الشغل وعقود التسليم: أصل واحد، مالك واحد، فورمات واحد، وفحص عند كل وصلة. |  | تجهيز خط أو سلسلة | اختياري |
| [`workflows/studio-pipeline/PIPELINE.md, pipeline.json`](workflows/studio-pipeline/PIPELINE.md) | خط الإنتاج: ١٤ مرحلة، ٣ أفلام يوميًا الساعة ١٢ و٤ و٨ القاهرة، ومالك واحد لكل مرحلة. |  | تشغيل الاستوديو كاستوديو مش فيلم واحد | **إلزامي** |
| [`workflows/studio-pipeline/GATES.md`](workflows/studio-pipeline/GATES.md) | التسع بوابات التنفيذية G0-G8: كل واحدة بتقيس إيه، مالكها، أمرها، وشرط عدّها. |  | عايز أمر البوابة | **إلزامي** |
| [`workflows/studio-pipeline/check_pipeline.py`](workflows/studio-pipeline/check_pipeline.py) | فحوصات الخط نفسها: الخطة، التغليف، وجدول اليوم. |  | تشغيل الخط | **إلزامي** |
| [`workflows/counter-comparison-30m/WORKFLOW.md`](workflows/counter-comparison-30m/WORKFLOW.md) | وصفة مسار واحد: تصوير بصوت، الريج، حدود الركبة بالبكسل، وشكل مقارنة العداد. |  | البناء فى مسار مقارنة العداد | اختياري |
| [`workflows/sir-al-ishraq-pipeline/PIPELINE.md, pipeline.json`](workflows/sir-al-ishraq-pipeline/PIPELINE.md) | خط سر الإشراق: ١٣ مرحلة و١٣ بوابة، مالك واحد وأثر واحد لكل مرحلة، و٣ أفلام في اليوم. |  | تشغيل القناة الدعوية كقناة مش كفيلم واحد | **إلزامي** |
| [`workflows/sir-al-ishraq-pipeline/GATES.md`](workflows/sir-al-ishraq-pipeline/GATES.md) | بوابات الخط الدعوي الـ١٣: كل واحدة بتقيس إيه، مالكها، أمرها، وشرط عدّها، وبترفض إيه. |  | عايز أمر بوابة على القناة | **إلزامي** |
| [`workflows/sir-al-ishraq-pipeline/ishraq_gate.py`](workflows/sir-al-ishraq-pipeline/ishraq_gate.py) | بوابة الخط الدعوي: بتقرا الأرقام من rules.json وبترفض أي خرق لقواعد الآية والنشيد والموسيقى والحجاب والكابشن واللودنس، وبتفشل بـ٢ لما مش قادرة تقيس. |  | كل مرحلة على الخط، ومرة على الفيلم كله | **إلزامي** |

## السجلات والمكتبة

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/MANIFEST.md + skills/build_manifest.py`](skills/MANIFEST.md) | هوية المكتبة: هاش لكل ملف وديجست واحد البوابة بتستشهد بيه. |  | بعد أى تعديل جوه skills/ | **إلزامي** |
| [`skills/rules.json + gate_rules.src.json + build_rules.py`](skills/rules.json) | القواعد المقروءة للآلة: الحدود المكتوبة بسببها، وكل درس متحوّل من ملفات المهارات. |  | بعد إضافة حد أو درس | **إلزامي** |
| [`skills/CHANGELOG.md`](skills/CHANGELOG.md) | اللى اتغيّر فى المكتبة نسخة بنسخة، بالأرقام. |  | بعد أى تغيير وقبل ما تثق فى رقم | **إلزامي** |
| [`skills/MERGE-2026-12-11.md`](skills/MERGE-2026-12-11.md) | سجل دمج باك ٤٣ تخصص فى المكتبة، وليه النتيجة صفر مهارات جديدة. |  | حد اقترح استيراد باك مهارات تانى | اختياري |
| [`teardowns/INDEX.md, teardowns/PROCESS.md`](teardowns/INDEX.md) | كل فيديو مرجعى اتشرّح: الـid، المشاهدات وقت القراءة، الطول، والمهارات اللى اتغيرت. |  | مصدر جديد بيدخل المكتبة | **إلزامي** |
| [`profiles/`](profiles/) | بروفايل مقاس لكل مصدر: الطول، القطعات، الحركة، الـpayoff، التخطيط. |  | فيلم مبنى على المصدر ده | **إلزامي** |
| [`ref/`](ref/) | فريمات المرجع والتيرداون المكتوب، وشيتات المقارنة بين الأصل وبتاعنا. |  | عايز تشوف القياس اتصوّر على إيه | اختياري |
| [`skills/art-direction/GAP-STUDY.md`](skills/art-direction/GAP-STUDY.md) | الإجابة المقاسة على سؤال ليه الأصل أحلى: ٣ توقيتات لكل فيلم، و٨ حاجات الأصل بيعملها وإحنا لأ. |  | عايز تعرف الرقم جايى منين | اختياري |
| [`docs/infographic.svg/.png/.gif, docs/infographic-narrow.svg, docs/infographic-labels.md`](docs/infographic.svg/.png/.gif) | صورة واحدة للسبع مراحل والحادية والعشرين مهارة، مع سجل بيسمّى الملف اللى يثبت كل نص. |  | عايز الشكل كله فى نظرة | اختياري |
| [`index.html, site/stats.json, docs/architecture.gif, docs/film-preview.gif, docs/landing-page.png`](index.html) | موقع الـPages: صفحة الهبوط فى الروت، وأصول الإنفوجرافيك جانبها، والأرقام اللى الـCI بيولّدها. صفحة الأنظمة اللى بتروح مع وركفلو الشورتس موجودة فى ريبو shorts-studio مش هنا. |  | بتنشر الريبو مش فيلم | اختياري |
| [`build/make_stats.py`](build/make_stats.py) | المكان الوحيد اللى الأرقام المنشورة بتيجى منه: بيكتب stats.json وبلوك الـREADME، و--check بيفشّل الـCI عند أى انحراف. |  | أى حاجة غيّرت عدد | **إلزامي** |
| [`check_package.py`](check_package.py) | بيتأكد إن الباكدج يقدر يعيد إنتاج حكمه: كل import وكل ملف البوابة بتحمّله موجود جواه. |  | قبل شحن الريبو كباكدج | اختياري |
| [`PACKAGE-CONTENTS.md`](PACKAGE-CONTENTS.md) | لقطة لمحتوى الباكدج يوم ١١ ديسمبر ١٧:٠٨. محفوظة كسجل تسليم مش كوصف للريبو. |  | محتاج تعرف اللى اتشحن يومها | مهجور |
| [`skills/references/README.md`](skills/references/README.md) | إشارة مش مكتبة: جدول ببيّن كل ملف مرجعى مشترك مكانه فين دلوقتى، ومالك واحد لكل قاعدة. |  | فاكر اسم ملف مرجعى ومش فاكر مين مالكه | اختياري |

## التقاطعات ومين بيكسب

| المدخل | بيتقاطع مع | مين بيكسب | ليه |
| --- | --- | --- | --- |
| `skills/studio-standard/SKILL.md` | workflows/studio-pipeline/GATES.md | كل واحد بيملك ليسته: studio-standard للسقف (C1-C5)، وGATES.md لللى بيتنفّذ (G0-G8) | كانوا بيتشاركوا حروف G، والـG4 كان يعنى الحرفة فى ملف وتدقيق الحركة فى التانى. studio-standard بقى بيرقّم معاييره C1-C5 وبيقولها، فالحرف بقى معناه واحد. |
| `skills/creative-script/SKILL.md` | story-and-hook | creative-script للفكرة وصياغتها، وstory-and-hook للبنية والتوقيت | الاتنين بيوصفوا الفكرة فى سطر؛ creative-script شايلة قانون المصدر اللى الخطة والبوابة بيفرضوه، وstory-and-hook شايلة الإيقاع والبيتات. |
| `skills/search-demand/SKILL.md` | creative-script | search-demand للطلب والعنوان، وcreative-script للفكرة وصياغتها | creative-script بتاخد الفكرة من فيديو مقاس، وده معناه إن فيلم نجح مش إن في ناس بتدور على الموضوع. search-demand النص التاني للقرار. |
| `skills/depth-texture-3d/SKILL.md` | lighting | depth-texture-3d for layer values and rim light; lighting for the key direction and softness per scene | both touch light on the figure, but depth-texture-3d owns the depth stack and lighting owns the key |
| `skills/depth-texture-3d/SKILL.md` | colour-and-grade | depth-texture-3d for per-layer saturation; colour-and-grade for the final warm grade and black/white points | layer saturation is set while drawing; the grade is applied after |
| `skills/viral-thumbnail-design/SKILL.md` | marketing-and-distribution | viral-thumbnail-design for the thumbnail, cover and Frame 0 poster design and audit; marketing-and-distribution for title, description, tags, handle and the package as a whole | both touch packaging, but the image has one owner and the words around it have another |
| `skills/camera-angles/SKILL.md` | skills/cinematography/SKILL.md | cinematography chooses the angle and the move; camera-angles reads the source's angle, writes it as numbers and holds the render to them | a shot can be well chosen and still be drawn from the wrong side, which is what happened to film10 for three runs |
| `skills/frame-layout/SKILL.md` | skills/drawing-and-colour/SKILL.md | drawing-and-colour owns the faces and the mass; frame-layout owns where words sit and how big they get | type scale and body weight were being traded against each other with no rule to arbitrate |
| `skills/2d-documentary/SKILL.md` | skills/scene-description/SKILL.md | this skill for the documentary lane's beat table and angle list; scene-description for the vertical lane's shot spec | the two lanes have different frame sizes, cameras and gates, and one table for both would hide which rule applies |
| `engine/2d-documentary/` | build/studio.py | studio.py for the vertical lane's panels and figures; this engine for 3D sets and a floating camera | two different rigs on purpose: a flat panel film and a filmed 3D set do not share geometry |
| `build/tunnels1.py` | build-cmplib-py | build-cmplib-py | cmplib owns the cast and the drawing; this file owns this film's choreography |
| `build/exemptions/tunnels1.exemption.json` | gate-py | gate-py | the gate owns the verdict; the exemption document is the evidence it validates |
| `skills/notanextra-whatif-story-engine/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/story-excitement/SKILL.md` | skills/full-cartoon-film-rehook-system/SKILL.md | story-excitement owns whether the story is exciting (8 elements + audit); full-cartoon-film-rehook-system owns long-form hook-ladder scheduling | excitement architecture vs rehook placement are separate gates |
| `skills/palette-and-costume-casting/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/story-voice-casting/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/full-cartoon-film-rehook-system/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/cartoon-sound-layers/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/professional-montage-editing/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/virality-score-gate/SKILL.md` | skills/viral-video-analyzer/SKILL.md | كل واحد بيسأل سؤاله: viral-video-analyzer بيفكّ فيديو مرجعي لأدلة، وvirality-score-gate بيقيّم فيلمنا. | اتجاهين مختلفين. قراءة فيديو منافس تفكيك، وتقييم فيلمنا بوابة. دمجهم يدخّل أرقام منافس في حكمنا. |
| `skills/virality-score-gate/SKILL.md` | skills/viral-probability-gate/SKILL.md | viral-probability-gate بيملك الصياغة وانضباط الأرقام؛ السكور هنا مدخل واحد عنده. | المجال وسقف ٣٥٪ انضباط في الكلام مش قياس. البوابة مينفعش تبدأ تقتبس سكورها كاحتمال. |
| `skills/virality-score-gate/SKILL.md` | gate.py | gate.py بيكسب دايمًا: فيلم REFUSED يفضل مرفوض بأى سكور. | السكور بيقرا بكسلات وكلام، والبوابة بتقرا الملف المشفّر مقابل بروفايل مصدر مقيس. |
| `skills/viral-mechanism-router/SKILL.md` | skills/hook-taxonomy-mandatory/SKILL.md | hook-taxonomy-mandatory بيملك أنواع الهوك وحقول الإعلان. | الراوتر بيختار الميكانيزمات حوالين الهوك، والهوك نفسه له مالك واحد بـ٣٦ نوع. |
| `skills/viral-mechanism-router/SKILL.md` | skills/trend-idea-mining/SKILL.md | trend-idea-mining بيملك مصدر دليل الطلب. | الراوتر بيرتب ميكانيزمات مناسبة للنوع، مش بيقرر إذا كان فيه طلب. |
| `skills/viral-mechanism-router/SKILL.md` | skills/viral-skill-taxonomy/SKILL.md | الراوتر بيختار، وviral-skill-taxonomy هو الفهرس اللي بيختار منه. | جدول ١١٠ ميكانيزم قرار مختلف عن اختيار اللي الفيلم بيستخدمه، والتانى لازم يسمّى كسبان. |
| `skills/keyword-outlier-recommendations/SKILL.md` | skills/search-demand/SKILL.md | search-demand بيملك السحب والملف المؤرخ وقاعدة الـ٧ أيام والصياغة اللي العنوان بيقودها. | السحب دليل مقيس من المنصة، والسكور هنا بيرتب مرشحين جوه ليستتنا. الترتيب مينفعش يبقى بديل عن السحب. |
| `skills/keyword-outlier-recommendations/SKILL.md` | skills/marketing-and-distribution/SKILL.md | marketing-and-distribution بيملك الباكدج: الوصف والتاجز والعنوان في مكانه. | المهارة دي بتسلّمه ليستة تاجز مرتبة وعنوان مسكور، مش بتحدد الباكدج. |
| `skills/emotion-prompt-library/SKILL.md` | skills/emotional-voice-storytelling/SKILL.md | emotional-voice-storytelling بيملك قوس الصوت وورقة التوجيه الصوتي. | الورقة هنا بتلوّن سطر واحد، والقوس على مستوى الفيلم له مالك واحد بـQC بتاعه. |
| `skills/emotion-prompt-library/SKILL.md` | skills/performance-and-emotion/SKILL.md | performance-and-emotion بيملك أداء الجسم في الحركة. | برومبت لقطة ساكنة وأداء متحرك حاجتين مختلفين. المكتبة بتكسب في البرومبت، والمهارة دي في الحركة. |
| `skills/emotion-prompt-library/SKILL.md` | skills/character-design/SKILL.md | character-design وcostume-and-wardrobe وproduction-design بيملكوا الأقفال، وقاعدة الحجاب في المسار بتكسب أى ورقة. | ورقة إحساس بتغيّر وش أو لبس بتكسر قفل معتمد قبله. |
| `skills/viral-skill-taxonomy/SKILL.md` | skills/viral-mechanism-router/SKILL.md | viral-mechanism-router بيختار الميكانيزمات للفيلم، والصفحة دي الفهرس وراه. | فهرس بيقرر كمان يبقى كتاب قواعد تانى. الاختيار محتاج مالك واحد وفحص موانع. |
| `skills/viral-skill-taxonomy/SKILL.md` | skills/studio-standard/SKILL.md | studio-standard بيكسب في كل حاجة: السقف وجدول الطاقم والقواعد غير القابلة للتفاوض. | التصنيف خريطة ميكانيزمات، مش سقف البيت. |
| `tools/virality-analyzer/virality/__main__.py` | skills/virality-score-gate/SKILL.md | المهارة بتملك إمتى تشغّله وإزاي تقرا الحكم، والمدخل ده الكود. | أرتيفاكت واحد ومالك واحد. الكود مش بيقرر إذا كان السكور بيوقف رفع، قرار المالك هو اللي بيقرر. |
| `docs/PRE_PUBLISH_CHECKLIST.md` | skills/marketing-and-distribution/SKILL.md | marketing-and-distribution بيملك الباكدج، والقائمة بتتأكد بس إن كل مالك اتسأل. | قائمة بتكتب الباكدج كمان تبقى مالك تانى للعنوان والتاجز. |
| `docs/PRE_PUBLISH_CHECKLIST.md` | workflows/studio-pipeline/GATES.md | GATES.md بيملك اللي بيشتغل في الخط (G0-G8)، والقائمة دي بتملك اللي لازم يكون صح قبل الرفع. | بوابات الخط بتخلص عند الحكم. الرفع له فشله الخاص: قناة غلط، تكرار، إفصاح ناقص، ملف مش بيترفع. |
| `docs/VIDEO_BRIEF.md` | build/plans/<film>.plan.json | الخطة هي السجل المقروء للآلة اللي build/plan.py بيكتبه وgate.py بيقراه، والبريف الصفحة اللي جانبه للإنسان. | كاتبين على أرتيفاكت واحد أغلى غلطة. البريف مش بيبقى مدخل للبوابة. |
| `docs/CALIBRATION_LOG.md` | skills/virality-score-gate/SKILL.md | المهارة بتقول معنى السكور، والسجل هو اللي بيتقيّم فيه. | سكور بدون نتيجة مسجلة رأي بأرقام عشرية. |
| `skills/hollywood-camera-movement/SKILL.md` | skills/cinematography/SKILL.md | cinematography chooses shot layers; hollywood-camera-movement quantifies move speed/scale/easing and genre recipes | choice vs numeric execution |
| `skills/hollywood-camera-movement/SKILL.md` | skills/camera-angles/SKILL.md | camera-angles measures static angle; hollywood-camera-movement owns movement over time | still contract vs motion |
| `skills/hollywood-camera-movement/SKILL.md` | skills/notanextra-whatif-story-engine/SKILL.md | what-if locked lane keeps locked>=80%; hollywood lane moves by declared budget | lane declaration prevents grammar conflict |
| `skills/character-beauty-law/SKILL.md` | skills/character-design/SKILL.md | character-beauty-law owns the beauty rubric gate; character-design owns construction/traits depth | gate vs construction are separate concerns |
| `skills/natural-colour-palettes/SKILL.md` | skills/palette-and-costume-casting/SKILL.md | natural-colour-palettes owns palette families + vivid measurement; palette-and-costume-casting owns casting costume inside the palette | palette law vs costume casting are separate gates |
| `skills/anti-robotic-natural-motion/SKILL.md` | skills/character-rigging/SKILL.md | anti-robotic-natural-motion owns motion quality law + QC; character-rigging owns rig construction/engine | motion law vs rig mechanics are separate gates |
| `skills/sir-al-ishraq/SKILL.md` | skills/quran-and-hadith/SKILL.md | quran-and-hadith بتملك تنفيذ الآية، وسر الإشراق بيملك المسار وبيشغّلها. | the lane does not re-derive the recitation, the credit or the duck depth: it calls the skill that already has them and turns them into gate checks. |
| `skills/sir-al-ishraq/SKILL.md` | skills/sound-and-music/SKILL.md | sound-and-music للمكس، وسر الإشراق لقانون الموسيقى والنشيد على القناة. | the house skill allows a score; this channel runs none, and its reverb bands are the lane's numbers rather than the house defaults. |
| `skills/sir-al-ishraq/SKILL.md` | workflows/studio-pipeline/pipeline.json | كل خط بيملك مراحله وبواباته، والبوابات متسمّاة IS-* عشان مفيش حرف يبقى له معنيين. | the owner ordered a separate pipeline for this channel on 2026-12-21; the gates are namespaced IS-* so no letter means two things. |

## ثغرات معروفة

اللى الخريطة لقيته غلط، واللى حصل فيه. `مفتوحة` يعنى لسه غلط فى الريبو.

| # | الثغرة | الحالة |
| --- | --- | --- |
| 1 | نظامين ترقيم للبوابات كانوا بيتشاركوا حروف G: الـG4 فى studio-standard كان الحرفة، وفى GATES.md تدقيق الحركة. اتصلحت يوم ١١ ديسمبر: studio-standard بقى بيرقّم معاييره C1-C5 وبيقول إن بوابات الخط ليستة تانية. الحرف بقى معناه واحد. | اتقفلت |
| 2 | README بيقول سبع مراحل (وقائمته المرقّمة ثمانية لأنها بتفصل كتابة المواصفة عن فحصها)، وPIPELINE.md بيقول أربعتاشر، والصورة بترسم سبع. السبع هى مراحل الرندر، والأربعتاشر بتحيطها بالطاقم والتغليف. | مفتوحة |
| 3 | ستاشر ملف مرجعى كانوا مكررين بنفس البايتات بين skills/references/ والمهارة المالكة. اتقرر يوم ١١ ديسمبر: المهارة المالكة تحتفظ بالملف، وskills/references/ بقى جدول إشارة، والملفين اللى كانوا بنفس الاسم motion-escalation.md وفيهم محتوى مختلف بقوا dead-air.md وmotion-levers.md. | اتقفلت |
| 4 | skills/ar-ai-tells.md وskills/brand-context.md كانوا نسخ أقدم وأقصر من ملفات كاملة جوه مهاراتها، وحوالى أربعين ملف بيشاوروا عليهم. بقوا إشارة للملف الأصلى مباشرة. الأربعين إشارة لسه بتمر على إشارة، وده شكلى مش وظيفى. | اتقفلت |
| 5 | تلات مهارات بيشاوروا على mindframe/SALES_LANE.md وRETRO_LOG.md. مفيش مجلد اسمه mindframe فى الريبو. الأرقام والسجل مش موجودين هنا. | مفتوحة |
| 6 | PROCESS.md والـCHANGELOG بيوصفوا أدوات التصوير جوه teardowns/. الريبو مفيهوش أى .js أو .sh هناك، فحد جديد مايقدرش ياخد كابتشر من كلون. | مفتوحة |
| 7 | أول سطر فى teardowns/INDEX.md كان بيشاور على ref/TEARDOWN.md اللى عمره ما كان موجود. السطر بقى بيسمّى اللى موجود فعلًا: وركفلو مسار المقارنة والبروفايل. | اتقفلت |
| 8 | أربع مسارات فى تلات برومبتات كانت بتحمّل skills/ar-ai-tells/SKILL.md وskills/brand-context/SKILL.md، وهما ملفات مرجعية مش مهارات. بقوا بيشاوروا على المسار الصح. | اتقفلت |
| 9 | ملفات الإنفوجرافيك بتقول إنها متولّدة من سكربت بيرسم الصورة. السكربت مش فى الريبو، فالصورة مش قابلة لإعادة التوليد من كلون. | مفتوحة |
| 10 | أفلام ١-٦ بتكتب فى /downloads/studio/out بره الريبو. film7 بيكتب جوه الريبو وهو المرجع لفيلم جديد. | مفتوحة |
| 11 | فيه خطة film9 من غير build/film9.py، ومفيش film8 خالص. خطة بلا بناء فيلم مش مكتمل. | مفتوحة |
| 12 | المكتبة ٢١ مهارة. MANIFEST بيعد ٢٢ صف لأنه بيحسب references/ صف. سجل الإنفوجرافيك بيشرح الفرق. | مفتوحة |
| 13 | مفيش ملف LICENSE فى الروت، فكل الحقوق محفوظة افتراضيًا. LICENCES.md بيقول الترخيص بيتظبط. | مفتوحة |

## الملف ده بيفضل صح إزاى

المصدر هو `INDEX.json`. و`python3 docs/build_index.py` بيولّد الخريطتين، و`--check` بيفشل لو واحدة منهم على الديسك اتختلفت عن الـJSON. أى مهارة أو وركفلو أو سكربت جديد مش فى الـJSON يبقى مش موجود هنا، فضيفه فى نفس الكوميت.
