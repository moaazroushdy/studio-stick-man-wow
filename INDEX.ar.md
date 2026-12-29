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
| ٢. الشكل | 22 |
| ٣. الحركة | 6 |
| ٤. البناء | 25 |
| ٥. المونتاج والصوت | 9 |
| ٦. الحكم | 16 |
| ٧. بعد الفيلم | 7 |
| الطاقم والخط | 47 |
| السجلات والمكتبة | 73 |

## ابدأ من هنا

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`AGENTS.md`](AGENTS.md) | مدخل مكتوب للموديل: الترتيب، الافتراضات الإلزامية، مين بيملك كل مرحلة، الأوامر، واللى أى تعديل ممنوع يكسره. |  | لما موديل يفتح الريبو | **إلزامي** |
| [`AGENT_PLAYBOOK.md`](AGENT_PLAYBOOK.md) | ذاكرة هندسية دائمة: قانون القياس أولًا، السبع مراحل، وقواعد منع الفشل، والفحص الذاتى قبل وبعد الرندر. |  | قبل بناء أو تدقيق أى فيلم | **إلزامي** |
| [`INDEX.json`](INDEX.json) | الفهرس المقروء للآلة: مدخل لكل مهارة ووركفلو وسكربت ومستند. ملفى INDEX بيتولّدوا منه. |  | لما موديل يقرأ الريبو | **إلزامي** |
| [`INDEX.md / INDEX.ar.md`](INDEX.md) | الخريطة دي: كل مهارة ووركفلو وسكربت ومستند، سطر لكل واحد، مرتبة بترتيب الشغل، ومين بيكسب لما اتنين يتقاطعوا. |  | لما تكون جديد أو بتدور على الملف المسؤول عن حاجة | **إلزامي** |
| [`LICENCES.md`](LICENCES.md) | إيه المرخّص وإيه لأ: الأوديو CC0، الخطوط SIL وBitstream، ومفيش ترخيص كود لسه. |  | قبل أى إعادة توزيع | اختياري |
| [`README.md`](README.md) | الباب الرئيسي: الاستوديو بيعمل إيه، الأمرين، الأرقام المنشورة، الفحوصات، واللى مش بيعمله. |  | أول حاجة يقرأها الإنسان | **إلزامي** |
| [`skills/bounded-hill-climbing/SKILL.md`](skills/bounded-hill-climbing/SKILL.md) | بوابة الفيرال الأولى وبطولات مرشحين محدودة الميزانية في كل مرحلة وعلى الفيلم كله في الآخر. | المشاهد الأول ودليل الطلب ووعد واحد ومرشحات التغليف والهوك → ملف V0 موقع وقرار وledger وحكم على الفيلم كله | قبل السكربت والرندر وفي كل مرحلة مهمة. **مش** لـ: للوب طويل أو وعد بفيرال مضمون | **إلزامي** |
| [`skills/sir-al-ishraq/SKILL.md`](skills/sir-al-ishraq/SKILL.md) | عقد قناة سر الإشراق: تجميع وموازنة من تلات ريبوهات، لكل مرحلة مالكها والريبو اللي جاية منها واللي اتغيّر، والبالانس لما ريبو يخبط في التاني. وأربع فيتوات فوق التلاتة: الآية حرف بحرف، مفيش صوت غنائي تحت تلاوة، التوفو على كل سطر عربي، والحجاب في كل كادر فيه ست. |  | قبل أي فيلم على القناة، وأي تغيير فيها | **إلزامي** |
| [`skills/viral-skill-taxonomy/SKILL.md`](skills/viral-skill-taxonomy/SKILL.md) | الـ١١٠ ميكانيزم في صفحة واحدة على ١١ مجال، وكل واحد بقاعدته وبوابته والمهارة اللي بتملكه هنا، و١٩ مالهمش مالك. بيوجّه ومش بيملك أى رقم. |  | لما تحتاج الميكانيزم المناسب للقطة، أو تعرف إذا كان ليه مالك هنا أصلًا. | اختياري |

## ١. الفكرة والنص

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`docs/VIDEO_BRIEF.md`](docs/VIDEO_BRIEF.md) | صفحة تتعبّى لكل فيلم قبل السكربت: المصدر والجمهور والطلب والفكرة والميكانيزمات والتغليف وإعلان الهوك والستوري والاحتفاظ والإحساس والشكل والعربي والصوت والسكورين وحكم البوابة والرفع وأرقام ما بعد النشر. كل سطر بيسمّي المهارة اللي بتملكه، والحقل الفاضي = رسوب. |  | قبل أول سطر سكربت في كل فيلم. | **إلزامي** |
| [`skills/2d-documentary/SKILL.md`](skills/2d-documentary/SKILL.md) | لين المستندى 16:9: خمس خطوات وسبع بوابات، وحوار الشخصيات المقطوعة 2D جوه مجموعات Three.js 3D حقيقية، وكاميرا عايمة، وقياسات الأمان، وميزانيات المؤثرات، وفحص التسليم. |  | أى فيلم مستندى أو شرح مش رأسي | اختياري |
| [`skills/attention-and-curiosity/SKILL.md`](skills/attention-and-curiosity/SKILL.md) | ليه الغريب بيقف ويكمل لآخر الفيديو: الفضول كفجوة معلومات، خطاف أول ثانية ونص، إعادة خطاف في النص، حلقات مفتوحة، وتوقيت المكافأة، مع تشيك ليست لكل فيلم. |  | وقت الفكرة وخطة المشاهد، ومرة تانية كناقد قبل التغليف | **إلزامي** |
| [`skills/creative-script/SKILL.md`](skills/creative-script/SKILL.md) | منين جت الفكرة وإزاى تتقال: قانون المصدر (فيديو مسمى ومقاس، مفيش فكرة مخترعة) والسطر بالمصرى. |  | فيلم جديد ولسه مفيش فكرة | اختياري |
| [`skills/creative-script/references/ar-ai-tells.md`](skills/creative-script/references/ar-ai-tells.md) | بلاك ليست علامات الذكاء الاصطناعى فى المصرى، ملك creative-script، والنسخة اللى البوابة بتقراها جوه نفس المجلد. |  | كل كابشن وعنوان وسطر على الشاشة | **إلزامي** |
| [`skills/hollywood-story-craft/SKILL.md`](skills/hollywood-story-craft/SKILL.md) | حرفة هوليوود: القصة الأول، الجاذبية، رغبة الشخصية وعيبها. |  | وقت كتابة القصة قبل أي رسم | اختياري |
| [`skills/keyword-outlier-recommendations/SKILL.md`](skills/keyword-outlier-recommendations/SKILL.md) | بيرتب الكيورد والأوت لاير والعنوان والتاجز بمعادلة معلنة بدل سكور صندوق أسود: سكور كيورد ٠-١٠٠ من الطلب والنمو وصلة النيتش والمنافسة، ومضاعف الأوت لاير وVPH، وسكور عنوان معلن بسكربت. |  | مرحلة الفكرة والتغليف، لما تختار بين صياغات أو بين عناوين. | اختياري |
| [`skills/kids-story-structure/SKILL.md`](skills/kids-story-structure/SKILL.md) | بنية حلقة الأطفال ٣-١٠: خطاف، أمان، سؤال وسكتة، منعطف قصير، هبوط هادي. |  | مع حرفة هوليوود في حلقة أطفال | اختياري |
| [`skills/masha-engagement-deconstruction/SKILL.md`](skills/masha-engagement-deconstruction/SKILL.md) | تشريح ماشا والدب: ليه الطفل بيتعلق بيها وإزاي ناخد الشدة للقيم. |  | في كتابة القصة ومراجعتها | اختياري |
| [`skills/notanextra-whatif-story-engine/SKILL.md`](skills/notanextra-whatif-story-engine/SKILL.md) | محرك قصص ماذا لو (أمر المالك 2026-12-21): كتابة وإخراج كارتون 6-8 دقائق بصيغة المخاطب بنفس جرامر المرجع المقاس — شخصيات سوداء الرأس ببدل ملونة، مسرح لافندر مسطح، أشعة قطرية، نكت لافتات، كاميرا ثابتة، لقطة 2.9 ثانية. قصص أصلية فقط. |  | لما المالك يطلب كارتون أو قصة زي المرجع | **إلزامي** |
| [`skills/scene-description/SKILL.md`](skills/scene-description/SKILL.md) | مواصفة اللقطة: JSON لكل لقطة بأرقام بالإطارات وإحداثيات، بتتكتب قبل كود البناء. |  | بعد الخطة وقبل الرندر | **إلزامي** |
| [`skills/search-demand/SKILL.md`](skills/search-demand/SKILL.md) | منين يجي الموضوع لما مفيش حد بيدور عليه: سحب بتاريخ من اقتراحات يوتيوب وجوجل وتريندز مصر، والجدول اللى الـbrief بيختار منه الموضوع، والعبارة اللى العنوان بيبدأ بيها، وفحص بيثبت إن كلام العنوان الأول اتقاس فعلاً. مجاني، بدون مفتاح. |  | قبل ما تتكتب فكرة الفيلم، وقبل ما يتحدد العنوان | **إلزامي** |
| [`skills/story-and-hook/SKILL.md`](skills/story-and-hook/SKILL.md) | الكاتب والمخرج الأول: الفكرة فى سطر، الخطّاف فى أول ثانية، البيت شيت، وقواعد الكابشن. |  | قبل أى أصل | **إلزامي** |
| [`skills/story-excitement/SKILL.md`](skills/story-excitement/SKILL.md) | قانون وبوابة القصة الشيقة (أمر المالك 2026-12-21): كل فيلم قصة يعلن الرهانات والساعة والخطر والانعكاس المزروع وفواصل التشويق ودفتر فجوات الفضول وقمم المشاعر المؤقتة والنهاية المستحقة؛ بطولة هوك وسلّم ري-هوك (شورتس 7-10ث، متوسط 15-22ث، طويل 30-45ث)؛ تدقيق تشويق بالتوقيتات والملل = رفض قبل الرندر. أجهزة مستخلصة من القصص القرآني (أحسن القصص، يوسف 12:3) والقصص الحقيقية المشهورة كإلهام بنيوي فقط بشخصيات أصلية؛ فيتو احترام: لا اختراع أو تغيير لنص قرآني، الآيات موثقة ومنسوبة فقط، لا تصوير للأنبياء افتراضيًا، لا سخرية، والقصص الحقيقية موثقة بمصدرين ومُعاد صياغتها بأصالة. |  | في مرحلة القصة/السكريبت لأي فيلم قصة، قبل قائمة اللقطات والرندر؛ ويعاد التدقيق على النسخة النهائية | **إلزامي** |
| [`skills/studio-standard/SKILL.md`](skills/studio-standard/SKILL.md) | سقف البيت: الوضوح بكلامه، الخمس معايير C1-C5، العشر قواعد غير القابلة للتفاوض، وجدول الطاقم. |  | أول حاجة قبل أى مهارة تانية | **إلزامي** |
| [`skills/studio-standard/references/brand-context.md`](skills/studio-standard/references/brand-context.md) | البريف الدائم، ملك studio-standard: المسارين، سقفه بكلامه، اللى بيحتفظ بيه واللى عمره ما بياخده، والصوت. |  | قبل أى سطر أو أى فريم | **إلزامي** |
| [`skills/viral-mechanism-router/SKILL.md`](skills/viral-mechanism-router/SKILL.md) | بيوجّه ميكانيزم الفيلم حسب النوع والهدف والمدة والمشاهد الأول قبل ما السكربت يتكتب، مع موانع كل ميكانيزم ودراستين مقيسين لـ١٠٠ فيديو. |  | المرحلة صفر ومرحلة الفكرة، قبل السكربت، ولما المالك يطلب أفكار. | **إلزامي** |
| [`skills/virtues-golden-mean/SKILL.md`](skills/virtues-golden-mean/SKILL.md) | الفضائل كوسط بين طرفين، والأخلاق كنتيجة محسوسة مش خطبة. |  | في كتابة القصة ومراجعتها | اختياري |

## ٢. الشكل

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`build/frame_layout.py`](build/frame_layout.py) | حلّال التوزيع: أعمدة أو صفوف، ومقاسات تتظبط على العمود، وقياس التلخبط. |  | أى فيلم فيه كلام على الشاشة | **إلزامي** |
| [`skills/background-art/SKILL.md`](skills/background-art/SKILL.md) | رسم الخلفية (2026-12-19): منظور، بروبس بتحكي القصة، باليت دافية مقفولة، فصل طبقات بارالاكس، لافتات عربي في طبقة الرندر. |  | مرحلة الشكل قبل الرندر | **إلزامي** |
| [`skills/camera-angles/SKILL.md`](skills/camera-angles/SKILL.md) | اقرا زاوية الكاميرا من المصدر، اكتبها فى الخطة كأرقام، وارفض أى لقطة مش مطابقة. |  | قبل تخطيط اللقطة، أو لما الشكل يبقى غلط وهو أصله كاميرا | **إلزامي** |
| [`skills/character-beauty-law/SKILL.md`](skills/character-beauty-law/SKILL.md) | قانون جمال الشخصية، نسخة standalone صريحة (أمر المالك 2026-12-21): كل شخصية جميلة أولًا — تناسب، عيون كبيرة معبّرة، سيلويت نضيف على 168px، شعر/حجاب مهندم، لبس أنيق معبّر عن الطبع، وشعر الوجه معلن (البطل الشاب حليق افتراضيًا)؛ روبريك بروف فريم وجه/تناسب/سيلويت/شعر/لبس/لون متوسط ≥8 ولا محور <7 قبل الرندر؛ والريج يحافظ على الجمال المعتمد في أقصى البوزات. مستخرج بلا تعارض من أقسام character-design + character-rigging ويطابق نسخة ai-cinema-director مهيأة للبروف المحلي. |  | مرحلة الكاست/التصميم لأي فيلم فيه شخصيات، قبل الرندر الكامل | **إلزامي** |
| [`skills/character-design/SKILL.md`](skills/character-design/SKILL.md) | الطاقم: عيلة رسم واحدة، نسب تبان على الموبايل، سيلويت ووش وتعبيرات. |  | قبل تحريك أى شخصية | **إلزامي** |
| [`skills/cinematography/SKILL.md`](skills/cinematography/SKILL.md) | الكاميرا فين: ست طبقات لكل لقطة، الحجم، الزاوية، العدسة، حركة واحدة مقفولة، والثبات فى الآخر. |  | وقت كتابة اللقطات | **إلزامي** |
| [`skills/colour-and-grade/SKILL.md`](skills/colour-and-grade/SKILL.md) | خمس ألوان كأدوار، قاعدة الأكسنت، تباين النص، وتدريج لكل فصل. |  | أول الفيلم أو الفريم طينى | اختياري |
| [`skills/costume-and-wardrobe/SKILL.md`](skills/costume-and-wardrobe/SKILL.md) | مين الشخص فى لمحة: فرق سيلويت واحد لكل شخصية، علامات الدور، واستمرارية اللبس. |  | فيلم فيه شخصيات متكررة | اختياري |
| [`skills/depth-texture-3d/SKILL.md`](skills/depth-texture-3d/SKILL.md) | خمس طبقات عمق بقيم وتشبع وضبابية مختلفة، وشمس غروب متوهجة، وأرضية حبيبات صغيرة، وشخصيات بإضاءة حافة وظلال. |  | لما الرسم يبان فلات أو الخلفية مفيهاش عمق | اختياري |
| [`skills/drawing-and-colour/SKILL.md`](skills/drawing-and-colour/SKILL.md) | الفريم المرسوم: طبقات الخلفية، شريط الأرض، ميزانية ألوان الطاقم، والأحجام اللى بتتشاف على موبايل مكتوم. |  | وقت رسم أو تجهيز لقطة | **إلزامي** |
| [`skills/element-distribution/SKILL.md`](skills/element-distribution/SKILL.md) | توزيع العناصر (2026-12-19): كل عنصر في مكانه الصح في المكان الحقيقي — لجنة الامتحان صفوف بالطول والعرض وممرات ومنظور، مخطط توزيع قبل الرسم، فحص تصادم وخطوط نظر. |  | مرحلة الستوري بورد والشكل | **إلزامي** |
| [`skills/emotion-prompt-library/SKILL.md`](skills/emotion-prompt-library/SKILL.md) | ورقة لكل إحساس (١٤) فيها الإضاءة والصوت والوش والجسم والصوت والكاميرا واللون، وقالب بيتحوّل لبرومبت توليد. سطر الموسيقى معلَّم لأن مسارات المستودع من غير موسيقى إلا لو المالك طلب سكور. |  | لما إحساس اللقطة يتعلن في السكربت أو الخطة، ووقت التوليد لأى صورة أو كليب. | اختياري |
| [`skills/frame-layout/SKILL.md`](skills/frame-layout/SKILL.md) | حط العدادات والعناوين والحكم والنداء على قواعد مقاسة: نطاقات، مسافات، ومقاس يتظبط على العمود. |  | لما الخط يبقى صغير أو حاجتين يتلخبطوا | **إلزامي** |
| [`skills/kids-colour/SKILL.md`](skills/kids-colour/SKILL.md) | ألوان وتباين الأطفال وإيه اللي بيتعبهم، وقواعد إمكانية الوصول. |  | في التصميم والجريد لشغل الأطفال | اختياري |
| [`skills/lighting/SKILL.md`](skills/lighting/SKILL.md) | مفتاح واحد لكل مشهد مكتوب: الاتجاه، الارتفاع، النعومة، واللى يفضل غامق. |  | فريم فلات أو الشخصية مش منفصلة عن الخلفية | اختياري |
| [`skills/natural-colour-palettes/SKILL.md`](skills/natural-colour-palettes/SKILL.md) | مكتبة الباليتات الطبيعية، نسخة standalone صريحة (أمر المالك 2026-12-21): 8 عائلات مستوحاة من الطبيعة بهيكسات مقفلة 60/30/10، قانون الألوان الحيوية (L50≥52، كروما p90≥52، هايلايت 2-5% فوق L90، دفء b*≈+16، ظلال بنفسجية مشبعة، بلا ACES على اللون المرسوم)، حيوية طبيعية بكروما هرمية، تورنمنت باليت 5-8 إلى 3، وجريد متماسك؛ ومرجع palette-families للرامبات. مستخرجة بلا تعارض من أقسام palette-and-costume-casting وتطابق نسخة ai-cinema-director مهيأة لقفل هيكس وقياس محلي. |  | مرحلة الإخراج الفني قبل الرندر؛ وتتقاس تاني على الستريب النهائي | **إلزامي** |
| [`skills/platform-text-safe-zones/SKILL.md`](skills/platform-text-safe-zones/SKILL.md) | مكان الكتابة على فيديو 9:16: مناطق آمنة لكل منصة بأرقام البكسل، قوالب أوفرلاي، وبوابة QC. أمر مالك 2026-12-21 (ريل عبدالرحمن خالد، والشرح مستثنى): هوك النص فوق في منطقة الـpill x140-760 وy300-420 (سطرين معلنين ممكن يوصلوا y560، وممنوع ينزل تحت خط العين)؛ قفل خط العين y640 والباند 600-700 ومركز الصندوق في ±20px عبر القطع والزووم؛ الكابشن وسط-تحت y990-1240؛ المنطقة الخضراء x120-888 وy288-1248 (تحت y840 من x120 لـ780)؛ والمنطقة الحمرا — فوق y<288، تحت y1248-1920، والريل اليمين x780-1080 تحت y840 — فيتو صريح مش تحذير. | فريم الماستر 1080x1920 المقاس وكل صندوق نص متحدد hook أو eyes أو caption → حكم مكان لكل صندوق من qc_safe_zones.py؛ أي صندوق في المنطقة الحمرا يفشل | وقت التخطيط والـQC قبل الرندر، لأي لاين بيحرق نص. **مش** لـ: مش مصدر تاني للقواعد: السكيل هو الحاكم عند أي تعارض، ومش للشرح/الإكسبلينر | **إلزامي** |
| [`skills/production-design/SKILL.md`](skills/production-design/SKILL.md) | العالم: الديكور كحجة للميكانيزم، استعارة واحدة، حقيقة البروب، والمقاس، وترتيب العين. |  | بعد النص وقبل لستة اللقطات | **إلزامي** |
| [`skills/reference-image-pull/SKILL.md`](skills/reference-image-pull/SKILL.md) | أكبر صورة حقيقية ممكن تتسحب من بوست عام: تعديل رابط الـCDN بدل تصوير الصفحة، وبعدها الميتاداتا، والاسكرين شوت آخر حل. وبيسجّل صاحب الصورة. | رابط بوست أو بين أو ثامبنيل أو صفحة قناة → أكبر ملف صورة حقيقي + مصدره وصاحبه | وقت بناء ريفرنس بورد أو ثامبنيل، أو لما الريفيرنس يبان سوفت. **مش** لـ: لصور ورا تسجيل دخول من غير متصفح صاحبها المسجّل، ومش تصريح بإعادة استخدام شغل حد | اختياري |
| [`skills/scene-composition/SKILL.md`](skills/scene-composition/SKILL.md) | تكوين السين (2026-12-19): ثلاث طبقات عمق، قاعدة الأثلاث وخطوط قيادة، مكان البطل ومقاسه، الكراود، الاستمرارية، واختبار القراءة الصامتة. |  | مرحلة الستوري بورد وفريم الإثبات | **إلزامي** |
| [`skills/sentence-to-image/SKILL.md`](skills/sentence-to-image/SKILL.md) | كادر واحد لكل جملة: الوضعية والوش والنظرة والحاجة اللي في الإيد والكاميرا، ويتحوّلوا لبرومبت صورة جاهز للنسخ، مع ميزانية كادر (الجملة الأطول من ٤.٥ ثانية بتتقسم من نقطة التحوّل)، وبوابة «من غير كابشن» بترفض الكادر اللي محتاج الكابشن، وقواعد كت وصل سريع، وفولدر تسليم للمونتاج. فيها قاعدة مؤذن ٢١ ديسمبر و٥٠ قاعدة مصدرها موثّق R01-R50 في SOURCES.md. | السكريبت بتوقيتاته، صورة ريفنس الشخصية واللوك، هوية القناة والمناطق الآمنة → build/frames/<film>/frames.json، صورة PNG لكل كادر باسم sNN_slug.png، ملف PROMPTS.md، وcontact sheet | بعد السكريبت وقبل توليد أي صورة أو دفع أي تكلفة، وأي فيلم بيطلع كابشن فوق صور مش ليها علاقة. **مش** لـ: مش بيكتب السكريبت ولا بيختار اللبس ولا بيرندر الفيلم ولا بيضيف الصوت؛ الرندر مسؤولية مالك الرندر | **إلزامي** |
| [`skills/sir-al-ishraq-look/SKILL.md`](skills/sir-al-ishraq-look/SKILL.md) | الستايل البيتي لقناة سر الإشراق، مستخرج من الأفلام اللي صاحبها وافق عليها والفيلم اللي مسحه: صورة سينمائية واقعية هي الافتراضي، و3D متحرك لفيلم الحكاية، وفيكتور كرسم توضيحي بس؛ والتيلز اللي خلت الفيلم المرفوض يبان مرسوم بالكود، والباليت والنور والخط المقاسين، ومعاملة الشخصية، وإيقاع القطع، والممنوعات. | بريف الفيلم ومسار الصورة المعلن، ومعاه فريمات القناة الموافق عليها وكلام المالك نفسه → إعلان شكل لكل فيلم، وفحص L-1..L-10 على الفريمات قبل الرندر | قبل أول فريم في أي فيلم على سر الإشراق، وأي مرة الفريم يتقرا كمخطط مش كمشهد. **مش** لـ: لأفلام كلوزا، ومش لقواعد الآية والصوت والحجاب وبلوكات النص: دي ملك skills/sir-al-ishraq | **إلزامي** |

## ٣. الحركة

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/anti-robotic-natural-motion/SKILL.md`](skills/anti-robotic-natural-motion/SKILL.md) | قانون الحركة الطبيعية ضد الروبوتية، نسخة standalone صريحة (قانون المالك 2026-12-21): ease في كل حتة، بلا حركة خطية ثابتة السرعة، anticipation/overshoot/settle، أقواس مش خطوط مستقيمة، overlap وfollow-through (الإيدين ورا الجذع 2-4 فريم)، حركة ثانوية، نقل وزن وتنفس في الـidle (بلا تجميد >0.5ث)، توقيت متنوع، العين والراس يقودوا؛ وبوابة QC بفريمات متعينة. مستخرج بلا تعارض من قسم character-rigging ويطابق نسخة ai-cinema-director مهيأة لمنحنيات الريج المحلي. |  | تخطيط/رندر/QC أي شخصية بتمثّل؛ وبروف الريج قبل الرندر الكامل | **إلزامي** |
| [`skills/background-motion/SKILL.md`](skills/background-motion/SKILL.md) | حركة الخلفية (2026-12-19): دقة الساعة، المروحة، الأعلام، طيارة الورق، حياة الكراود — أرقام وميزانية هدوء وربط بالصوت. |  | مرحلة تصميم الحركة | **إلزامي** |
| [`skills/faces-expressions/SKILL.md`](skills/faces-expressions/SKILL.md) | الوشوش (2026-12-19): وش الاستيك مان الأسود + ريغ وش البطل؛ رقبة لاصقة بدون فجوة، العين تتحرك قبل الراس، رمشة كل ٢-٤ ثواني. |  | تصميم الشخصية وكل بيت تمثيل | **إلزامي** |
| [`skills/hollywood-camera-movement/SKILL.md`](skills/hollywood-camera-movement/SKILL.md) | تحريك الكاميرا زي هوليوود 3D: كادر وعدسات وحركات مرقمة ووصفات لكل نوع (ملحمي/رومانسي/الكل) وبارالاكس محلي، من أفضل 100 مصدر تصوير. |  | كل فيلم كارتون افتراضيًا في الخطة والرندر والمونتاج | **إلزامي** |
| [`skills/movement-and-animation/SKILL.md`](skills/movement-and-animation/SKILL.md) | حركة جسم يقدر يعملها: من وضع لوضع، تلامس، وزن، تباطؤ، واستباق. |  | أى حاجة بتتحرك | **إلزامي** |
| [`skills/performance-and-emotion/SKILL.md`](skills/performance-and-emotion/SKILL.md) | التمثيل والإيموشن من غير حوار: وش وعين وحواجب وخط جسم وتوقيت. |  | لما تكتب اللقطات وفي المراجعة | اختياري |

## ٤. البناء

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`audio-library/`](audio-library/) | ٨ أصوات وبيد CC0، وaliases.json بيوصّل مسارات الإنتاج بيها عشان الكلون النضيف يرندر. |  | رندر بدون مكتبة إنتاج | اختياري |
| [`build/audio.py`](build/audio.py) | ميكسر الصوت: بيد واحد، فولى، صمت مقصود، و-١٤ LUFS. |  | فيلم فيه صوت | اختياري |
| [`build/camera.py`](build/camera.py) | موديل الكاميرا الواحد: يقرا اللقطة من الخطة ويرجّع الصفوف، ويقيس نفس الحاجات من الفريم. |  | أى فيلم له بلوك كاميرا | **إلزامي** |
| [`build/cmplib.py`](build/cmplib.py) | طاقم ومسرح مسار المقارنة: الجسم المصمت الافتراضى، والتخانة ١.٣٥، وظل التلامس، والمسرح بتلات مستويات. |  | بناء فيلم مقارنة بلوحتين | **إلزامي** |
| [`build/deconstruct.py`](build/deconstruct.py) | بيحوّل فيديو مرجعى لبروفايل مقاس: الطول، القطعات، طاقة الحركة، مكان الـpayoff، وأول فريم. |  | مصدر جديد بيدخل المكتبة | **إلزامي** |
| [`build/film1..7,10,11,12.py, build/stick1.py`](10) | ملف لكل فيلم، مكتوب على مواصفته. film7 هو المرجع لفيلم جديد. |  | بعد ما المواصفة تعدى | **إلزامي** |
| [`build/kit.py`](build/kit.py) | بروبات مشتركة للأفلام: صناديق، سير، أبواب، لمبات، عدادات. |  | فيلم محتاج جسم موجود قبل كده | اختياري |
| [`build/layout_log.py`](build/layout_log.py) | بيسجّل كل ليبل وبروب ومفصل وقت الرندر، عشان البوابة تقيس بدون OCR. |  | دايمًا مع الرندر | اختياري |
| [`build/motion.py`](build/motion.py) | الريج مبنى على قواعد الحركة: أهداف مش زوايا، أقدام مزروعة، مفتاح كل ٣ فريمات. |  | الحركة طايرة أو بتزحلق | اختياري |
| [`build/plan.py`](build/plan.py) | خطوة الخطة: بتكتب بلان الفيلم من الفكرة والخطّاف ومصدر مقاس، وبترفض مصدر المكتبة ما قاستهوش. |  | قبل المواصفة | **إلزامي** |
| [`build/plans/`](build/plans/) | خطة كل فيلم، ونسخها المفحوصة اللى البوابة بتقارن بيها. مواصفة اللقطات بتتكتب محليًا في build/specs/ وbuild/ishraq/ ومش بتتحفظ في الريبو: المواصفة هي الفيلم، والريبو ده public. |  | دايمًا قبل الرندر | **إلزامي** |
| [`build/spec_check.py`](build/spec_check.py) | بوابة قبل الرندر: فحص الكود والمواصفة، تزامن العداد، حدود الكابشن، والوقت الميت. |  | بعد المواصفة وقبل الرندر | **إلزامي** |
| [`build/studio.py`](build/studio.py) | محرك الفريمات: الكانفس، الألوان، الخط، IK، الأشكال، وتسجيل التليمترى. |  | كتابة فيلم أو تعديل رسم الشكل | **إلزامي** |
| [`build/tunnels1.py`](build/tunnels1.py) | فيلم الأربع أنفاق: أربع لوحات متساوية، كادر واحد ثابت، أربع شخصيات على نفس الصخر بأربع سرعات، وهيدر بيتقلب عند ٢٩ ثانية. رسم Pillow وصوت متولّد بالكود. |  | مقارنة رباعية في كادر واحد | example |
| [`engine/2d-documentary/`](engine/2d-documentary/) | محرك الخطوة الخامسة للين المستندى: Remotion و @remotion/three، مجموعة واحدة، وريج شخصية بأربع زوايا وتسع تعبيرات، ومشهد واحد، وكاميرا عايمة، وحاسبة مسافات. |  | لإثبات مشهد قبل تصوير الفيلم كله | اختياري |
| [`fonts/`](fonts/) | خطوط نوتو عربى وDejaVu بتراخيصها. تشكيل العربى محتاج libraqm ومعاهم. |  | دايمًا | اختياري |
| [`skills/3d-to-ai-pipeline/SKILL.md`](skills/3d-to-ai-pipeline/SKILL.md) | تثبيت الشخصية والوضعية والكاميرا في 3D قبل التوليد بالذكاء الاصطناعي. |  | في كل لقطة قبل التوليد | اختياري |
| [`skills/camera-framing-distribution/SKILL.md`](skills/camera-framing-distribution/SKILL.md) | Camera framing distribution gate (2026-12-21): wide/full >=25% runtime, medium >=35%, MCU <=25%, close <=15%, tight streak <=2, eye-line y640, hook y300-420, captions y990-1240. |  | shot list + final cut | **إلزامي** |
| [`skills/character-rigging/SKILL.md`](skills/character-rigging/SKILL.md) | ريج شخصيات v2 (رفض المالك 2026-12-21): ريج دمية مفصلية + محرك PIL شغال scripts/rig_engine.py (مفاصل، مشي/إيماءات/فيزيم عربي/رمش/تعابير، بروب على عظمة الإيد، سينات مرسومة FG/MG/BG)؛ موجّه لينات، بوابة لهجة مصرية قاهرية، بريسيت ألوان، ري-هوك للميد-فورم، سيف زون موحدة؛ أنيميشن كامل فقط وكليب إثبات ريج قبل الرندر. |  | أي شخصية بتمثّل (افتراضي)، قبل الرندر | **إلزامي** |
| [`skills/drawing-beauty-proof-gate/SKILL.md`](skills/drawing-beauty-proof-gate/SKILL.md) | Drawing beauty proof gate (2026-12-21): lineup/turnaround/hand/pose/expression/start-frame proof, avg>=8/no axis<7, anatomy+palm>=8, owner start-frame approval. |  | before generation/render spend | **إلزامي** |
| [`skills/explainer-motion-graphics/SKILL.md`](skills/explainer-motion-graphics/SKILL.md) | أدابتر الشرح والموشن جرافكس (2026-12-19): بايبلاين storytelling-explainer + لغة الموشن الرقمية مدموجين في wow — بوابة Stage 0 للشرح، بوابة اعتماد صورة البداية، طبقات L0-L4، كاميرا 2.5D، صوت ذهبي، ودفتر أصوات عناصر متعدد الطبقات. إلزامي لأي فيلم شرح 16:9. |  | أي فيلم شرح، قبل السكربت والرندر | **إلزامي** |
| [`skills/professional-rig-anatomy/SKILL.md`](skills/professional-rig-anatomy/SKILL.md) | Professional rig anatomy (owner v3 rejection 2026-12-21): declared H proportions, true joint pivots, palm/thumb orientation veto, feet grounding/contact shadow, gap=0px, Disney-12 measurable natural movement. |  | any character film, before render | **إلزامي** |
| [`skills/render-pipeline/SKILL.md`](skills/render-pipeline/SKILL.md) | الطريق من التايم لاين للفيلم: فريمات حتمية، كابشن عربى صح، صوت، وترميز وتسليم. |  | كتابة أو إصلاح كود البناء | **إلزامي** |
| [`skills/video-deconstruction/SKILL.md`](skills/video-deconstruction/SKILL.md) | تفكيك اى فيديو مرجعى فريم فريم عبر 8 وحدات: القصة والسيكولوجيا، الاحتفاظ، العمق والاضاءة، الكاميرا، اتجاه الشخصيات، الميكانيكا، النص والصوت، لانتاج مواصفات دقيقة وبرومبتات اعادة انتاج. |  | المرحلة 1 من البايبلاين، قبل build/deconstruct.py | **إلزامي** |
| [`studio`](studio) | الأمرين اللى أى حد محتاجهم: doctor بيفحص الماكينة، demo بيرندر الفيلم المرفق ويحكم عليه. |  | أول تشغيل بعد الكلون | **إلزامي** |

## ٥. المونتاج والصوت

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/audio-synthesis-foley/SKILL.md`](skills/audio-synthesis-foley/SKILL.md) | موسيقى ومؤثرات صوتية أصلية 100% مولّدة برمجياً بدون أصول خارجية. |  | لما الفيلم محتاج موسيقى أو مؤثرات ومفيش أصل مرخّص | اختياري |
| [`skills/edit-and-rhythm/SKILL.md`](skills/edit-and-rhythm/SKILL.md) | المونتاج: طول اللقطة، الثبات، معنى الانتقال، شبكة الإيقاع، وحجم الخط. |  | وقت ضم اللقطات | **إلزامي** |
| [`skills/emotional-voice-storytelling/SKILL.md`](skills/emotional-voice-storytelling/SKILL.md) | حكي صوتي بمشاعر (2026-12-14): أفضل 20 حكواتي و20 كتاب حكي، خريطة قوس المشاعر لكل نبضة، توصيف مشاعر الشخصية وهى بتتكلم (حالة داخلية، جسم، نفس، سرعة، حدة، حجم، وقفات، تأكيد)، ورقة توجيه صوت، وآليات اندماج الدماغ. إلزامي في السكريبت والخطة والصوت والبوابة. |  | كل فيلم، جنب creative-script وperformance-and-emotion وsound-and-music | **إلزامي** |
| [`skills/montage-editing/SKILL.md`](skills/montage-editing/SKILL.md) | مونتاج احترافي: قائمة قرارات قص قصصية، قاعدة ميرش الستة، أنواع مونتاج آيزنشتاين، قص على الحركة، J/L cuts، إيقاع، وكل طبقات الصوت مع بعض من غير حذف الراوي أو الأصوات. |  | في مرحلة المونتاج لكل فيلم قبل الرندر النهائي | **إلزامي** |
| [`skills/quran-and-hadith/SKILL.md`](skills/quran-and-hadith/SKILL.md) | الآية بصوت الشيخ مشاري راشد العفاسي بتحقق، والحديث بنص ومصدر. |  | في مرحلة الصوت وقبل الـ QA | اختياري |
| [`skills/sound-and-music/SKILL.md`](skills/sound-and-music/SKILL.md) | تلات طبقات (بيد، فولى، نقطة)، خريطة الكيو من توقيتات الحركة، والصمت كأداة، و-١٤ LUFS. |  | أى فيلم فيه صوت | اختياري |
| [`skills/sound-library-sfx/SKILL.md`](skills/sound-library-sfx/SKILL.md) | مكتبة أصوات شاملة: أي صوت (خطوات، دقة ساعة، انتقالات، ورق، سير، ختم، رسايل، أجواء) من مكتبة CC0 ومصادر مرخصة، في ليرز منفصلة جنب صوت الراوي. |  | في مرحلة الصوت لكل فيلم قبل الرندر النهائي | **إلزامي** |
| [`skills/voice-and-captions-sync/SKILL.md`](skills/voice-and-captions-sync/SKILL.md) | تعليق صوتى بالذكاء الاصطناعى مع توقيتات الكلمات، وسقف سرعة 1.08x، وكابشن عربى صحيح الاتجاه. |  | لما الفيلم فيه سرد أو كابشن متزامن مع الكلام | اختياري |
| [`skills/voice-casting-and-narration/SKILL.md`](skills/voice-casting-and-narration/SKILL.md) | اختيار أصوات مختلفة فعلاً بدل راوي واحد مسطح، وفحصها بأرقام. |  | في مرحلة الصوت وقبل المونتاج | اختياري |

## ٦. الحكم

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`build/density_check.py`](build/density_check.py) | بوابة الكثافة: كثافة الحواف، ألوان، الخط المضيء فى الجسم، ومقاس الشخصية مقابل الأصل. |  | قبل التغليف على كل فيلم | **إلزامي** |
| [`build/exemptions/tunnels1.exemption.json`](build/exemptions/tunnels1.exemption.json) | إعفاء مسمّى بمثابة سبيك مكتوب: بيقول ليه مفيش فيديو مصدر، وبيثبّت السبيك بالـsha256، وبيحدد الفحوص اللى بتتحول للسبيك. البوابة بترفض الإعفاء القديم أو السبيك المعدّل. |  | فيلم مبني على سبيك مكتوب مش على فيديو مقاس | **إلزامي** |
| [`build/fidelity.py`](build/fidelity.py) | فحصين العين بتعملهم، بالأرقام، اتضافوا بعد ما فيلم البوابة قالت عليه CLEAN واترفض. |  | بعد رفض البوابة ماشافتهوش | اختياري |
| [`build/motion_qa.py`](build/motion_qa.py) | تدقيق الحركة: خلوص الركبة، زحلقة القدم، نوافذ الدوران، تماثل ٩٠°، وسترب فريمات لازم حد يبص عليه. |  | بعد كل رندر | **إلزامي** |
| [`build/pose_audit.py`](build/pose_audit.py) | تدقيق هندسة الريج من لوج الحركيات: ركب، حوض، رجل خلفية، خطوة، دوران. |  | وضعية شكلها غلط | اختياري |
| [`build/score.py`](build/score.py) | بيقارن الفيلم ببروفايل أصله ويطبع كارت نتيجة. |  | بعد البوابة | **إلزامي** |
| [`build/silhouette.py`](build/silhouette.py) | شكل جسم الأصل كهدف: تقاطع السيلويت بينه وبين بتاعنا فى نفس اللحظة. |  | الشكل بيبان غلط وعايز تعرف قد إيه | اختياري |
| [`gate.py`](gate.py) | قاضى الفيلم: ٣١ فحص مقاس على الملف المرمّز. الفيلم اللى ملوش فيديو مصدر بيشتغل بـ--exemption: إعفاء مسمّى ومثبّت بالـsha256 بيحل محل البروفايل الغايب بالسبيك، والحكم بيطلع EXEMPTED بكود ٣، وREFUSED بكود ١ لو فيه فشل. |  | بعد الرندر وتدقيق الحركة | **إلزامي** |
| [`measure.py`](measure.py) | قياس مستقل للملف المرمّز، مكتوب من الأول عشان مايشاركش كود البناء. |  | لما ماتثقش فى أرقام البانى | اختياري |
| [`skills/qa-gate/SKILL.md`](skills/qa-gate/SKILL.md) | آخر بوابة قبل التسليم: بتشغّل الفحوصات المقاسة على الملف المرمّز وبترفض توقّع بوابة ما اتفحصتش. |  | قبل كل تسليم وبعد أى تعديل | **إلزامي** |
| [`skills/qa-gate/check.py`](skills/qa-gate/check.py) | بوابة الإيقاع والخطّاف بالأرقام: طاقة الفريم، أول كابشن، عدد الكابشنات. |  | عايز أرقام الإيقاع بدون البوابة الكاملة | اختياري |
| [`skills/safety-and-ethics/SKILL.md`](skills/safety-and-ethics/SKILL.md) | الأمان النفسي والتصميم الأخلاقي: مفيش تخويف ولا إدمان مقصود. |  | من الـ brief لحد النشر | اختياري |
| [`skills/success-factors/SKILL.md`](skills/success-factors/SKILL.md) | مية عامل بينجحوا الشورت، كل واحد قاعدة وفحص، وتقييم بالمجموعات. |  | وقت التخطيط وقبل التسليم | اختياري |
| [`skills/virality-and-algorithm/SKILL.md`](skills/virality-and-algorithm/SKILL.md) | الناقد: بيقرأ الفيلم النهائى على أنماط مقاسة من فيديوهات فوق ١٣ مليون، ويقدر يرفضه. |  | بعد البوابة الفنية وقبل التغليف | اختياري |
| [`skills/virality-score-gate/SKILL.md`](skills/virality-score-gate/SKILL.md) | الدرجة الرقمية للفيلم قبل وبعد الرندر: سكور من ٠ لـ١٠٠ بمجال، وحكم PASS/FIX/REJECT، وإصلاحات مرتبة برافعة واحدة، من المحلل المدمج في tools/virality-analyzer/. مقروءة فقط لحد ما تتعاير على أفلام منشورة في المسار. |  | عند تثبيت السكربت والتغليف قبل أى صرف، وعلى الملف النهائي قبل الرفع، وبعد النشر للمعايرة. | **إلزامي** |
| [`tools/virality-analyzer/virality/__main__.py`](tools/virality-analyzer/virality/__main__.py) | الـCLI اللي بيشغّل بوابة الدرجة: مكتبة قياسية وffmpeg، بدون مفتاح ولا نت. بيقيّم سكربت قبل الرندر أو ملف نهائي بعده، ويرتب نسخ، ويقرا CSV الاحتفاظ، وكود الخروج هو الحكم. |  | كل مرة skills/virality-score-gate/SKILL.md يقول شغّله. | اختياري |

## ٧. بعد الفيلم

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`docs/CALIBRATION_LOG.md`](docs/CALIBRATION_LOG.md) | سطر لكل فيلم منشور: سكور قبل وبعد والمجال، وبعدين أرقام ٤٨ ساعة و٧ أيام من الأناليتكس. الأوزان بتتحرك بس فوق أرضية ٥٠٠ مشاهدة، برافعة واحدة. |  | بعد كل نشر، عند ٤٨ ساعة و٧ أيام. | **إلزامي** |
| [`docs/PRE_PUBLISH_CHECKLIST.md`](docs/PRE_PUBLISH_CHECKLIST.md) | البوابة الأخيرة قبل أى رفع، في عشرة بنود: الفيلم بيعدّي بوابته، الطلب ورا الفكرة، الهوك المعلن، فريم صفر والثمبنيل وعد واحد، الشكل وقاعدة الحجاب في المسار، العربي المكتوب والمنطوق، الصوت وقاعدة الموسيقى، الدرجة المسجلة، سلامة الرفع، والتقرير. بند مش متأشّر يعني مفيش رفع. |  | قبل كل رفع، يدوي أو مجدول. | **إلزامي** |
| [`skills/marketing-and-distribution/SKILL.md`](skills/marketing-and-distribution/SKILL.md) | التغليف: العنوان، فريم الثمبنيل، الوصف، الهاشتاج. كل قاعدة مستندة على تيرداون بالـid. |  | بعد المونتاج وقبل أى رفع | **إلزامي** |
| [`skills/titan-business-growth/SKILL.md`](skills/titan-business-growth/SKILL.md) | بريف بيزنس بيتحوّل لخطة تسويق وخطة فيلم: سوق، عرض، سعر، اعتراضات، سرد، خطّافات، صفحة هبوط. |  | بيزنس محتاج تمركز وعروض مسعّرة | اختياري |
| [`skills/titan-business-growth/film_handoff.py`](skills/titan-business-growth/film_handoff.py) | الملف الوحيد فى المهارة اللى يعرف إن فيه خط أفلام: بيحوّل الخطة لبريف فيلم. |  | خطة تسويق لازم تغذّى فيلم | اختياري |
| [`skills/titan-business-growth/generate.py`](skills/titan-business-growth/generate.py) | بيولّد خطة التسويق من البريف، والـCI بيشغّله بـ--check عشان أى انحراف يفشّل البيلد. |  | البريف اتغيّر | اختياري |
| [`skills/viral-thumbnail-design/SKILL.md`](skills/viral-thumbnail-design/SKILL.md) | تصميم الثمبنيل والتغليف بترتيب أولويات (الهوك وفريم صفر، العنوان، الثمبنيل المخصص، ثم الجمال): ١٠ قواعد أساسية ومرجع مصنّف بالأدلة، اختبارات فجوة الفضول، قاعدة العناصر الثلاثة، صندوق أمان واحد حاكم، خطوط sticker-lift، اختبارات الطابع والأبيض والأسود، حرفة النسبة الذهبية، وقياس صحيح حسب الصيغة (Test & Compare للطويل فقط). |  | قبل كتابة السكربت أو الرندر، ومرة تانية وقت التغليف | **إلزامي** |

## الطاقم والخط

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`agents/README.md + agents/<role>/`](agents/README.md) | الطاقم: ٣٨ دور فى ١٣ قسم، لكل دور PROMPT.md وSKILL.md وفحص. دور بلا فحص مش دور. |  | فيلم كبير يتقسم، أو عايز تعرف مين مسؤول عن إيه | **إلزامي** |
| [`agents/animation-director/SKILL.md`](agents/animation-director/SKILL.md) | Own motion as a system: which carrier moves, from which frame, with what easing, and what keeps moving after the hero stops. |  |  | اختياري |
| [`agents/animator-2d/SKILL.md`](agents/animator-2d/SKILL.md) | Make the body correct: pose to pose, contacts, IK, weight. The figure must stand on the ground it is drawn on. |  |  | اختياري |
| [`agents/animator-3d-motion/SKILL.md`](agents/animator-3d-motion/SKILL.md) | Move solids: rotation, weight, contact. A rolling prop must read as turning in every window, not only at the start. |  |  | اختياري |
| [`agents/assistant-editor/SKILL.md`](agents/assistant-editor/SKILL.md) | Keep the record: names, versions, hashes and the registry that lets a verdict be tied to an artefact months later. |  |  | اختياري |
| [`agents/colorist/SKILL.md`](agents/colorist/SKILL.md) | Own colour: the palette, what each colour means, and the grade that keeps every shot in one film. |  |  | اختياري |
| [`agents/colour-pipeline/SKILL.md`](agents/colour-pipeline/SKILL.md) | Make the colour survive the encode: spaces, matrices, tags, and the numbers ffprobe reports on the delivered file. |  |  | اختياري |
| [`agents/composer/SKILL.md`](agents/composer/SKILL.md) | Write or select the music: mood, length, stems, and a version that ducks under the verdict line. |  |  | اختياري |
| [`agents/compositor/SKILL.md`](agents/compositor/SKILL.md) | Assemble the frame: layer order, alpha, grade, and the composited result the audience actually sees. |  |  | اختياري |
| [`agents/development-producer/SKILL.md`](agents/development-producer/SKILL.md) | Turn one line of intent into a film plan the studio can render, anchored to a source that has already been measured. You choose the subject, the angle and the promise; you never write the film. |  |  | اختياري |
| [`agents/director/SKILL.md`](agents/director/SKILL.md) | Own the shot. Decide what is on screen at 0.0s, where every figure stands, what is already moving, and where the turn lands. The spec is your document. |  |  | اختياري |
| [`agents/dit/SKILL.md`](agents/dit/SKILL.md) | Own the file. The thing that was gated must be the thing that ships: correct encode, correct size, reproducible render, checksum on record. |  |  | اختياري |
| [`agents/dp/SKILL.md`](agents/dp/SKILL.md) | Own the frame: layout, ground line, safe margins, and whether the subject separates from the stage. The viewer must find the figure before they read a word. |  |  | اختياري |
| [`agents/editor/SKILL.md`](agents/editor/SKILL.md) | Own the cut: where shots change, how long they hold, and whether the film breathes or dies between two frames. |  |  | اختياري |
| [`agents/first-ac/SKILL.md`](agents/first-ac/SKILL.md) | Keep the subject readable at phone size: scale, separation and focus. In a code-rendered film this is the figure's size on frame and its contrast against the set. |  |  | اختياري |
| [`agents/first-ad/SKILL.md`](agents/first-ad/SKILL.md) | Own the order of work and the day's slate. Three films a day on Closa means three slots that each finish with a gate verdict, not three films in progress. |  |  | اختياري |
| [`agents/gaffer/SKILL.md`](agents/gaffer/SKILL.md) | Decide what is lit, from where, and how much. Protect the text: when a verdict enters over a lamp, the lamp dims. |  |  | اختياري |
| [`agents/key-art-designer/SKILL.md`](agents/key-art-designer/SKILL.md) | Own the frame that sells the film: the poster frame and the thumbnail, legible at 120 pixels wide. |  |  | اختياري |
| [`agents/lighting-render/SKILL.md`](agents/lighting-render/SKILL.md) | Turn geometry into frames: lights, shadows, render order, determinism. The same script must give the same pixels twice. |  |  | اختياري |
| [`agents/line-producer/SKILL.md`](agents/line-producer/SKILL.md) | Own the cost and the clock: what a film takes to render and gate, and whether three a day is a measurement or a wish. |  |  | اختياري |
| [`agents/location-recordist/SKILL.md`](agents/location-recordist/SKILL.md) | Capture real sound when a film needs it: dialogue, room tone, the take log. In this studio most films are silent by decision, so this role is mostly dormant - and says so instead of pretending. |  |  | اختياري |
| [`agents/marketing-manager/SKILL.md`](agents/marketing-manager/SKILL.md) | Own how the film arrives: the title, the promise, the posting slot and the packaging. A strong film with a dead title is a wasted render. |  |  | اختياري |
| [`agents/mixer/SKILL.md`](agents/mixer/SKILL.md) | Deliver the mix: -14 LUFS integrated, true peak -1.0 dBTP, no clipping, and a balance that survives a phone speaker. |  |  | اختياري |
| [`agents/modeller/SKILL.md`](agents/modeller/SKILL.md) | Build the objects: figures, props, the set's solids. Clean geometry that the rig, the light and the roll can use. |  |  | اختياري |
| [`agents/motion-graphics/SKILL.md`](agents/motion-graphics/SKILL.md) | Typeset the film: captions, labels, counters. Readable at phone size, clear of the platform's UI, in step with the picture. |  |  | اختياري |
| [`agents/music-supervisor/SKILL.md`](agents/music-supervisor/SKILL.md) | Own rights and provenance for every sound in the film: what it is, where it came from, and what it may be used for. |  |  | اختياري |
| [`agents/producer/SKILL.md`](agents/producer/SKILL.md) | Own the decision to make the film: scope, slate, budget and the yes or no. Nothing renders without a plan you approved. |  |  | اختياري |
| [`agents/production-coordinator/SKILL.md`](agents/production-coordinator/SKILL.md) | Make the room ready: fonts, audio library, ffmpeg, disk, the machine. A slot is lost to a missing dependency, never to a missing idea. |  |  | اختياري |
| [`agents/production-designer/SKILL.md`](agents/production-designer/SKILL.md) | Build the world of the film: the set, the props, the depth, and where the eye lands. You own how much is on the frame, which is the number the gate now measures. |  |  | اختياري |
| [`agents/roto-matchmove/SKILL.md`](agents/roto-matchmove/SKILL.md) | Separate figure from set: masks, mattes and the tracking that keeps an element locked to its place. |  |  | اختياري |
| [`agents/screenwriter/SKILL.md`](agents/screenwriter/SKILL.md) | Write the film's words: the caption script and every on-screen line, in spoken Egyptian Arabic, so a stranger scrolling muted understands the conflict before one second passes. |  |  | اختياري |
| [`agents/set-builder/SKILL.md`](agents/set-builder/SKILL.md) | Build it in geometry: ground line, walls, props, clearance. Every element sits where it can be seen and collides with nothing. |  |  | اختياري |
| [`agents/social-content-maker/SKILL.md`](agents/social-content-maker/SKILL.md) | Turn one film into the posts around it: the description that earns a comment, the tags in both languages, the cut for each platform. |  |  | اختياري |
| [`agents/sound-designer/SKILL.md`](agents/sound-designer/SKILL.md) | Build the film's sound world: a bed, foley on every visible action, and silence where silence is the point. |  |  | اختياري |
| [`agents/storyboard-previz/SKILL.md`](agents/storyboard-previz/SKILL.md) | Show the film before it exists. Turn the spec into a strip of frames the director can reject in a minute instead of after a render. |  |  | اختياري |
| [`agents/texture-shader/SKILL.md`](agents/texture-shader/SKILL.md) | Give surfaces their material: strata, grain, wear, and the asymmetry that makes a turn visible. |  |  | اختياري |
| [`agents/treatment-writer/SKILL.md`](agents/treatment-writer/SKILL.md) | Write the client-facing treatment: the promise, the structure in five beats, the visual references, and what the viewer sees at second zero. It is a sales document that must not sell more than the studio can deliver. |  |  | اختياري |
| [`agents/vfx-supervisor/SKILL.md`](agents/vfx-supervisor/SKILL.md) | Own what changes state: morphs, transitions, the end card, and the rule that every picture change is heard. |  |  | اختياري |
| [`agents/wardrobe-makeup/SKILL.md`](agents/wardrobe-makeup/SKILL.md) | Decide what each character wears and what it says before they speak: one drawing family, a colour budget, a silhouette that survives a muted phone. |  |  | اختياري |
| [`skills/agent-design/SKILL.md`](skills/agent-design/SKILL.md) | ترتيب الشغل وعقود التسليم: أصل واحد، مالك واحد، فورمات واحد، وفحص عند كل وصلة. |  | تجهيز خط أو سلسلة | اختياري |
| [`workflows/counter-comparison-30m/WORKFLOW.md`](workflows/counter-comparison-30m/WORKFLOW.md) | وصفة مسار واحد: تصوير بصوت، الريج، حدود الركبة بالبكسل، وشكل مقارنة العداد. |  | البناء فى مسار مقارنة العداد | اختياري |
| [`workflows/sir-al-ishraq-pipeline/GATES.md`](workflows/sir-al-ishraq-pipeline/GATES.md) | بوابات الخط الدعوي الـ١٣: كل واحدة بتقيس إيه، مالكها، أمرها، وشرط عدّها، وبترفض إيه. |  | عايز أمر بوابة على القناة | **إلزامي** |
| [`workflows/sir-al-ishraq-pipeline/PIPELINE.md, pipeline.json`](workflows/sir-al-ishraq-pipeline/PIPELINE.md) | خط سر الإشراق: ١٣ مرحلة و١٣ بوابة، مالك واحد وأثر واحد لكل مرحلة، و٣ أفلام في اليوم. |  | تشغيل القناة الدعوية كقناة مش كفيلم واحد | **إلزامي** |
| [`workflows/sir-al-ishraq-pipeline/ishraq_gate.py`](workflows/sir-al-ishraq-pipeline/ishraq_gate.py) | بوابة الخط الدعوي: بتقرا الأرقام من rules.json وبترفض أي خرق لقواعد الآية والنشيد والموسيقى والحجاب والكابشن واللودنس، وبتفشل بـ٢ لما مش قادرة تقيس. |  | كل مرحلة على الخط، ومرة على الفيلم كله | **إلزامي** |
| [`workflows/studio-pipeline/GATES.md`](workflows/studio-pipeline/GATES.md) | التسع بوابات التنفيذية G0-G8: كل واحدة بتقيس إيه، مالكها، أمرها، وشرط عدّها. |  | عايز أمر البوابة | **إلزامي** |
| [`workflows/studio-pipeline/PIPELINE.md, pipeline.json`](workflows/studio-pipeline/PIPELINE.md) | خط الإنتاج: ١٤ مرحلة، ٣ أفلام يوميًا الساعة ١٢ و٤ و٨ القاهرة، ومالك واحد لكل مرحلة. |  | تشغيل الاستوديو كاستوديو مش فيلم واحد | **إلزامي** |
| [`workflows/studio-pipeline/check_pipeline.py`](workflows/studio-pipeline/check_pipeline.py) | فحوصات الخط نفسها: الخطة، التغليف، وجدول اليوم. |  | تشغيل الخط | **إلزامي** |

## السجلات والمكتبة

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`PACKAGE-CONTENTS.md`](PACKAGE-CONTENTS.md) | لقطة لمحتوى الباكدج يوم ١١ ديسمبر ١٧:٠٨. محفوظة كسجل تسليم مش كوصف للريبو. |  | محتاج تعرف اللى اتشحن يومها | مهجور |
| [`build/make_stats.py`](build/make_stats.py) | المكان الوحيد اللى الأرقام المنشورة بتيجى منه: بيكتب stats.json وبلوك الـREADME، و--check بيفشّل الـCI عند أى انحراف. |  | أى حاجة غيّرت عدد | **إلزامي** |
| [`check_package.py`](check_package.py) | بيتأكد إن الباكدج يقدر يعيد إنتاج حكمه: كل import وكل ملف البوابة بتحمّله موجود جواه. |  | قبل شحن الريبو كباكدج | اختياري |
| [`docs/infographic.svg/.png/.gif, docs/infographic-narrow.svg, docs/infographic-labels.md`](docs/infographic.svg/.png/.gif) | صورة واحدة للسبع مراحل والحادية والعشرين مهارة، مع سجل بيسمّى الملف اللى يثبت كل نص. |  | عايز الشكل كله فى نظرة | اختياري |
| [`docs/motion-graphics-style-clone/SKILL.md`](docs/motion-graphics-style-clone/SKILL.md) | Motion-Graphics Style Clone — reverse-engineer any reference vertical video (9:16, 20-90s) frame-by-frame into a reusable style package (forensic report, HEX palette, typography, numeric motion language with easing/stagger/overshoot,… |  |  | اختياري |
| [`docs/skills/abdo-builds-things/agent-qc-before-delivery/SKILL.md`](docs/skills/abdo-builds-things/agent-qc-before-delivery/SKILL.md) | الوكيل لا يشاهد الفيديو مثلك، لكنه يستطيع فحص فريمات وبيانات إن طلبت منه صراحة. لا تقبل أول نسخة؛ اطلب مراجعة ذاتية موثقة قبل العرض. |  |  | اختياري |
| [`docs/skills/abdo-builds-things/ai-editing-chatcut/SKILL.md`](docs/skills/abdo-builds-things/ai-editing-chatcut/SKILL.md) | عائق النشر عند كثيرين ليس التصوير بل المونتاج. محرر يُدار بالمحادثة مع وكيل يفحص الفيديو ويفهم سياق الكلام يزيل العائق قبل وجود جمهور يبرر توظيف محرر. |  |  | اختياري |
| [`docs/skills/abdo-builds-things/code-cartoon-channel/SKILL.md`](docs/skills/abdo-builds-things/code-cartoon-channel/SKILL.md) | القناة لا تبيع «ذكاء اصطناعي»؛ تبيع قصة. المشاهد يكمل لأن الوقت وقف على الولد في الامتحان ويريد معرفة ما في الورقة، لا لأن نموذجًا رسم. كل قرار إنتاجي يخدم القصة أولًا، والأداة ثانيًا. |  |  | اختياري |
| [`docs/skills/abdo-builds-things/content-money-math/SKILL.md`](docs/skills/abdo-builds-things/content-money-math/SKILL.md) | تكلفة الفيلم = (اشتراكات الشهر ÷ أفلام الشهر) + (ساعاتك × سعر ساعتك) + كريدت إضافي |  |  | اختياري |
| [`docs/skills/abdo-builds-things/design-system-from-reference/SKILL.md`](docs/skills/abdo-builds-things/design-system-from-reference/SKILL.md) | طلب تصميم من الذكاء الاصطناعي كل مرة يخرج مختلفًا؛ كل شاشة بشكل، وكل فيديو بهوية. الحل ليس برومبت أطول بل نظام تصميم مكتوب يُمرر لكل جلسة. |  |  | اختياري |
| [`docs/skills/abdo-builds-things/shorts-proof-of-work/SKILL.md`](docs/skills/abdo-builds-things/shorts-proof-of-work/SKILL.md) | 1. **أفلام AI قصيرة كاملة:** مشهد مصري 90 ثانية، فيلم توأم رقمي، بودكاست في أماكن مستحيلة، مؤثر من صورتك في دقائق — كل شورت إثبات قدرة يراه عميل محتمل. |  |  | اختياري |
| [`index.html, site/stats.json, docs/architecture.gif, docs/film-preview.gif, docs/landing-page.png`](index.html) | موقع الـPages: صفحة الهبوط فى الروت، وأصول الإنفوجرافيك جانبها، والأرقام اللى الـCI بيولّدها. صفحة الأنظمة اللى بتروح مع وركفلو الشورتس موجودة فى ريبو shorts-studio مش هنا. |  | بتنشر الريبو مش فيلم | اختياري |
| [`profiles/`](profiles/) | بروفايل مقاس لكل مصدر: الطول، القطعات، الحركة، الـpayoff، التخطيط. |  | فيلم مبنى على المصدر ده | **إلزامي** |
| [`ref/`](ref/) | فريمات المرجع والتيرداون المكتوب، وشيتات المقارنة بين الأصل وبتاعنا. |  | عايز تشوف القياس اتصوّر على إيه | اختياري |
| [`skills/31-file-level-audit-upgrades/SKILL.md`](skills/31-file-level-audit-upgrades/SKILL.md) | Upgrades from file-level audit of 713 video-skill repos (42,038 skill/pipeline/QC files read) — texture/lighting, sound mix/master, acting, approval + cold-audience tests, publishing package, scene types, rights ledger, derivatives. QC… |  |  | اختياري |
| [`skills/CHANGELOG.md`](skills/CHANGELOG.md) | اللى اتغيّر فى المكتبة نسخة بنسخة، بالأرقام. |  | بعد أى تغيير وقبل ما تثق فى رقم | **إلزامي** |
| [`skills/MANIFEST.md + skills/build_manifest.py`](skills/MANIFEST.md) | هوية المكتبة: هاش لكل ملف وديجست واحد البوابة بتستشهد بيه. |  | بعد أى تعديل جوه skills/ | **إلزامي** |
| [`skills/MERGE-2026-12-11.md`](skills/MERGE-2026-12-11.md) | سجل دمج باك ٤٣ تخصص فى المكتبة، وليه النتيجة صفر مهارات جديدة. |  | حد اقترح استيراد باك مهارات تانى | اختياري |
| [`skills/abdulrhman-cinematic-system/SKILL.md`](skills/abdulrhman-cinematic-system/SKILL.md) | Owner orders 2026-12-26: «تذاكر كل قناته وتتطلع منه كل المهارات لعمل |  |  | اختياري |
| [`skills/accessibility-provenance-incremental/SKILL.md`](skills/accessibility-provenance-incremental/SKILL.md) |  |  |  | اختياري |
| [`skills/agent-storyboard-gate/SKILL.md`](skills/agent-storyboard-gate/SKILL.md) | Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per shot; script/preview approval, contact-sheet self-check, cover workbench,… |  |  | اختياري |
| [`skills/animated-story-studio/SKILL.md`](skills/animated-story-studio/SKILL.md) | Money Degree Animated Story Studio: makes viral flat cel caricature cartoon true-story Shorts in one Claude chat with Higgsfield only (Nano Banana 3 + HappyWan), narrator only, 4 stops from idea to finished edited Short. Any length 30-120… |  |  | اختياري |
| [`skills/anime-dance-route/SKILL.md`](skills/anime-dance-route/SKILL.md) | Anime dance Shorts production route - original character sheet lock, greenscreen/transparent dance generation or code-built beat stage, beat-grid choreography with a clean loop point, lyric/word captions in safe zones, fingerprint… |  |  | اختياري |
| [`skills/arabic-ai-voice-pronunciation/SKILL.md`](skills/arabic-ai-voice-pronunciation/SKILL.md) | **قاف عامية → همزة** in everyday words: قدامك→أُدّامك، فوق→فوء، |  |  | اختياري |
| [`skills/arabic-video-typography/SKILL.md`](skills/arabic-video-typography/SKILL.md) | Arabic on-screen text for video done right — full-glyph fonts, RTL shaping, caption size/safe zones, disclaimer placement, glyph-box QC. Use for any Arabic caption, title, lower-third or disclaimer burned into video. Sister skill:… |  |  | اختياري |
| [`skills/art-direction/GAP-STUDY.md`](skills/art-direction/GAP-STUDY.md) | الإجابة المقاسة على سؤال ليه الأصل أحلى: ٣ توقيتات لكل فيلم، و٨ حاجات الأصل بيعملها وإحنا لأ. |  | عايز تعرف الرقم جايى منين | اختياري |
| [`skills/audience-persona-per-video/SKILL.md`](skills/audience-persona-per-video/SKILL.md) | User order 2026-12-15: "اعملي سكل البرسونا ودي بتتكتب لكل فيديو لوحده: |  |  | اختياري |
| [`skills/auto-reframe/SKILL.md`](skills/auto-reframe/SKILL.md) | Reframe real footage to 9:16 by tracking the largest face with a smoothed window. Real footage only — code-rendered films are already 9:16 and never pass through this skill. Crop from the source and encode once; never re-encode through a… |  |  | اختياري |
| [`skills/beat-sync-editing/SKILL.md`](skills/beat-sync-editing/SKILL.md) | Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spoken word, run beat-synced lyric captions inside safe zones, match music/voice/font to… |  |  | اختياري |
| [`skills/claude-content-team-14/SKILL.md`](skills/claude-content-team-14/SKILL.md) | The 14 free Claude content-team tools verified on GitHub 2026-12-23 — what each really does, licence/maintenance truth, and how to use the useful mechanisms immediately in Moaaz's video style for quality, performance and success analysis.… |  |  | اختياري |
| [`skills/closa-animation-only/SKILL.md`](skills/closa-animation-only/SKILL.md) | قواعد المالك الخمسة لكل فيديو كلوزا: ممنوع الستيك مان، والاتجاه الرسمي البنت وبنت الأنمي، ومفيش ترقيم حلقات، ومفيش تكرار فورمت من غير أرقام، وكل فيديو بجملة أخيرة هي نفس جملة العنوان. |  |  | اختياري |
| [`skills/closa-layers-character-motion/SKILL.md`](skills/closa-layers-character-motion/SKILL.md) |  |  |  | اختياري |
| [`skills/competitor-stack/SKILL.md`](skills/competitor-stack/SKILL.md) | The best-of stack from the heavily starred GitHub repos (verified 2026-12-11) — what to adopt, adapt, and reject — and how each piece plugs into this studio without replacing its measured gate. Study note + integration map; the runnable… |  |  | اختياري |
| [`skills/dub-localize-en-ar/SKILL.md`](skills/dub-localize-en-ar/SKILL.md) | EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, spoken_text pronunciation layer, natural adopted voice, re-cut picture to measured dubbed… |  |  | اختياري |
| [`skills/egyptian-golden-announcer-voice/SKILL.md`](skills/egyptian-golden-announcer-voice/SKILL.md) | عشان، إزاي، دلوقتي`. Keep learned words clean (`قرار، تقنية، لجنة، |  |  | اختياري |
| [`skills/film-style-library-99/SKILL.md`](skills/film-style-library-99/SKILL.md) | Pick one of 99 code-made film styles (15 categories, indexed from Lemo-Opuscar) at film-plan / ad-directing stage, then direct it with our hook, fingerprint and QC rules. Load before choosing a look for any film, Short, documentary or ad. |  |  | اختياري |
| [`skills/fine-arts-character-drawing/SKILL.md`](skills/fine-arts-character-drawing/SKILL.md) | رسم شخصيات بمستوى فنون جميلة — Fine Arts Character Drawing. Construction/anatomy, appeal, light/color, character sheets, AI-art production route, beauty rubric and QC gates for film/explainer characters. Mandatory whenever a film needs… |  |  | اختياري |
| [`skills/flow-automation-guardrails/SKILL.md`](skills/flow-automation-guardrails/SKILL.md) | Guardrails for automating Google Flow (Veo/Omni/Nano Banana) generation from an agent - ToS and credit audit before any automation, account/credit ledger, still-first and preview approval before credit spend, reference-image and… |  |  | اختياري |
| [`skills/highlight-mining/SKILL.md`](skills/highlight-mining/SKILL.md) | Mine a long-form video for Shorts candidates. Transcribe it, classify its content type, rank highlights through an eight-signal virality framework, dedupe overlaps, and return the top N as candidate records — each with a score, a hook… |  |  | اختياري |
| [`skills/hook-taxonomy-mandatory/SKILL.md`](skills/hook-taxonomy-mandatory/SKILL.md) | Mandatory hook gate for EVERY video pipeline and repo. Full hook taxonomy (visual, verbal, text, structural, audio) including anticipation, fake-out, danger, and the story law - open at the most exciting scene (cold open / in medias res),… |  |  | اختياري |
| [`skills/incomplete-list-open-loop/SKILL.md`](skills/incomplete-list-open-loop/SKILL.md) | Empty-table/list retention pattern — show an incomplete titled table, checklist, scale, or evidence board in Frame 0 and fill its rows one by one so viewers stay for completion. Use in viral video, explainer, Closa, ads, presentation,… |  |  | اختياري |
| [`skills/kienobi-content-system/SKILL.md`](skills/kienobi-content-system/SKILL.md) | Owner order 2026-12-26: «هتذاكر كل فيدو فى قناته وتحولها كلها لسكيل |  |  | اختياري |
| [`skills/legendary-viral-shorts/SKILL.md`](skills/legendary-viral-shorts/SKILL.md) | The ads-legendary merger (user order 2026-12-14): all 20 legendary advertising sub-skills distilled into the stickman Shorts pipeline so every film is built like a legendary ad — one idea, hook in 1.5s, curiosity gap, desire ladder,… |  |  | اختياري |
| [`skills/long-form-structure/SKILL.md`](skills/long-form-structure/SKILL.md) | الفيلم بيتبني على عالمين: أسد فوتوغرافي دافي على أسود، وشخصيات خط أبيض متوهجة على أسود ببِركة نور على الأرض. الأسد بيفتح ويقفل وبيفصل، والشخصيات هي اللي بتشيل الكلام. |  |  | اختياري |
| [`skills/mounayri-content-engine/SKILL.md`](skills/mounayri-content-engine/SKILL.md) | Omar El Mounayri content engine — hypothesis/test/retention system, repeatable formats, brand-inside-story, agency/academy funnel. Use for content strategy, short-form formats, brand content, creator funnel. Claims labelled; measured… |  |  | اختياري |
| [`skills/narration-measured-cuts/SKILL.md`](skills/narration-measured-cuts/SKILL.md) | Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repeats picture or dialogue, 10-25s narration blocks against 5-15s original-audio peaks,… |  |  | اختياري |
| [`skills/own-asset-clipper/SKILL.md`](skills/own-asset-clipper/SKILL.md) | Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word timestamps, five-dimension segment scoring, human approval table, boundary snapping to… |  |  | اختياري |
| [`skills/pairwise-qa-gate/SKILL.md`](skills/pairwise-qa-gate/SKILL.md) | Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent in A/B judging with swapped positions, max three visibly-better iterations, real evidence… |  |  | اختياري |
| [`skills/pixar-grade-motion-craft/SKILL.md`](skills/pixar-grade-motion-craft/SKILL.md) | Disney/Pixar-grade drawing + excellent motion graphics for stickman films — measured style bible (5 HEX colours, line, shadow, head ratio, set density), character lock, one-shot-one-motion storyboard, real walk physics (foot plant, ease… |  |  | اختياري |
| [`skills/presentation-opening-video/SKILL.md`](skills/presentation-opening-video/SKILL.md) |  |  |  | اختياري |
| [`skills/product-3d-modeling/SKILL.md`](skills/product-3d-modeling/SKILL.md) | Enterprise 3D product modeling for supplement packaging and rotationally symmetric products: measurement-first, engine selection (CAD lathe vs TRELLIS scan + decal), anisotropic ratio correction, decal surgery, PBR separation, and the… |  |  | اختياري |
| [`skills/raw-to-edited-layers/SKILL.md`](skills/raw-to-edited-layers/SKILL.md) | Owner order 2026-12-26: «حوّله لسكيل ووصّله بريبوّهات الفيديو» from |  |  | اختياري |
| [`skills/reference-match-quality-gate/SKILL.md`](skills/reference-match-quality-gate/SKILL.md) | Reference remake quality gate — owner rejection 2026-12-23 (scoreboard V1 «وحش جدا ومش زي الحقيقة خالص»). A remake is NEVER built from metadata/summary. Frame-by-frame reference study, side-by-side proof frames, spacious staging law,… |  |  | اختياري |
| [`skills/references/README.md`](skills/references/README.md) | إشارة مش مكتبة: جدول ببيّن كل ملف مرجعى مشترك مكانه فين دلوقتى، ومالك واحد لكل قاعدة. |  | فاكر اسم ملف مرجعى ومش فاكر مين مالكه | اختياري |
| [`skills/retention-by-action/SKILL.md`](skills/retention-by-action/SKILL.md) | Retention-by-action viral system studied from Loa Vert @artgrowthclub (2026-12-16): an unresolved visible task carries attention while the idea is delivered; identical-hook side-by-side proof, platform-change urgency, one keyword comment… |  |  | اختياري |
| [`skills/rich-scenic-backgrounds/SKILL.md`](skills/rich-scenic-backgrounds/SKILL.md) | Rich Scenic Backgrounds — خلفيات جامدة مش سودة (owner order 2026-12-23 «الخلفية عايزها جامدة زي الفيديو مش عايز خلفيات سودة اعمل مهارات لدي»). Layered scenic environments like reference films (night track, mountain dawn, storm sea): sky… |  |  | اختياري |
| [`skills/ricksclips-color-and-light/SKILL.md`](skills/ricksclips-color-and-light/SKILL.md) | RicksClips measured colour/light/acting/camera system merged into studio-stick-man-wow (owner order 2026-12-20, colours especially). Load at art/style-bible, start-frame, render and QC stages of any film that wants the warm painted-world… |  |  | اختياري |
| [`skills/roblox-story-system/SKILL.md`](skills/roblox-story-system/SKILL.md) | Premium faceless Roblox-style 3D animated story Shorts channel + video system (user-supplied 2026-12-17). Channel branding steps (name/handle/description/keywords/logo/banner prompts) and video steps (niche menu, formula library for In… |  |  | اختياري |
| [`skills/rules.json + gate_rules.src.json + build_rules.py`](skills/rules.json) | القواعد المقروءة للآلة: الحدود المكتوبة بسببها، وكل درس متحوّل من ملفات المهارات. |  | بعد إضافة حد أو درس | **إلزامي** |
| [`skills/shared-video-craft/SKILL.md`](skills/shared-video-craft/SKILL.md) | المصدر: دراسة كتالوج awesome-claude-video-skills (708 إدراجًا، جوهر فقط). |  |  | اختياري |
| [`skills/shorts-playbook/SKILL.md`](skills/shorts-playbook/SKILL.md) | The six Shorts modules as one connected assembly line — algorithm gate, hook formula, pacing, engagement, titles/thumbnails, upload strategy — and how each maps onto the studio's measured rules. Standing instruction from the user… |  |  | اختياري |
| [`skills/shorts-stuck-diagnosis/SKILL.md`](skills/shorts-stuck-diagnosis/SKILL.md) | User order 2026-12-15: "عندي المشكلة دي في فيديوهاتي" — study everyone |  |  | اختياري |
| [`skills/story-idea-generation/SKILL.md`](skills/story-idea-generation/SKILL.md) | توليد أفكار قصص حقيقية وواقعية بس تخلّي المخ عايز يعرف هيحصل إيه — 100 طريقة لتوليد الأفكار (قلب/عكس، ماذا لو، قيد، رغبة وعائق، سر، عدّاد زمني، تبديل أدوار، وجهة نظر شيء، قصة حقيقية، ماش-أب)، هياكل الخط الزمني للقصة، وتورنمنت أفكار Stage 0… |  |  | اختياري |
| [`skills/symptom-cause-fix-diagnostics/SKILL.md`](skills/symptom-cause-fix-diagnostics/SKILL.md) | Symptom-to-cause-to-fix diagnostics for every video, developed 2026-12-16 from the user's "Idiot proof content strategy" board. Mandatory before publishing (pre-mortem score) and after publishing (failure/success diagnosis) in ads,… |  |  | اختياري |
| [`skills/trend-idea-mining/SKILL.md`](skills/trend-idea-mining/SKILL.md) | القانون:** مفيش سكربت قبل فحص طلب. كل فيديو يبدأ بـ Trend Brief مسجل: |  |  | اختياري |
| [`skills/viral-probability-gate/SKILL.md`](skills/viral-probability-gate/SKILL.md) | احتمال فيرال كذا، ولو ما فيرلش تعرف الغلط فين: الجملة؟ المستهدفة؟ |  |  | اختياري |
| [`skills/viral-stickman-shorts/SKILL.md`](skills/viral-stickman-shorts/SKILL.md) | Money Degree Viral Stickman Shorts. A content machine for viral "why/how" stickman Shorts (hand-drawn cartoon characters in a bright 3D video-game world). It finds fresh true stories in the proven viral shape, writes the script, locks the… |  |  | اختياري |
| [`skills/viral-video-analyzer/SKILL.md`](skills/viral-video-analyzer/SKILL.md) |  |  |  | اختياري |
| [`skills/visual-opening-moves/SKILL.md`](skills/visual-opening-moves/SKILL.md) | Owner order 2026-12-26: «حوّله لسكيل ووصّله بريبوّهات الفيديو» from |  |  | اختياري |
| [`skills/wonder-question-faith-close/SKILL.md`](skills/wonder-question-faith-close/SKILL.md) | 6. **Wonder/faith close.** «بذرة من غير عين ولا مخ… عرفت الاتجاه». Then |  |  | اختياري |
| [`skills/youtube-agent-11/SKILL.md`](skills/youtube-agent-11/SKILL.md) | The 11 YouTube channel skills from Jakeschincariol/youtube-agent-skill (MIT, studied in full 2026-12-23), adapted to Moaaz's channels and laws — plan, viral outliers, script/hooks, packaging, retention, shorts extraction, edit list, SEO,… |  |  | اختياري |
| [`teardowns/INDEX.md, teardowns/PROCESS.md`](teardowns/INDEX.md) | كل فيديو مرجعى اتشرّح: الـid، المشاهدات وقت القراءة، الطول، والمهارات اللى اتغيرت. |  | مصدر جديد بيدخل المكتبة | **إلزامي** |
| [`tools/virality-analyzer/SKILL.md`](tools/virality-analyzer/SKILL.md) | Score any finished video (or script, before rendering) for virality with one measured pipeline merging five sources — hook/Frame 0, retention architecture, emotion, packaging, platform fit — outputting a 0-100 interval score,… |  |  | اختياري |

## التقاطعات ومين بيكسب

| المدخل | بيتقاطع مع | مين بيكسب | ليه |
| --- | --- | --- | --- |
| `docs/CALIBRATION_LOG.md` | skills/virality-score-gate/SKILL.md | المهارة بتقول معنى السكور، والسجل هو اللي بيتقيّم فيه. | سكور بدون نتيجة مسجلة رأي بأرقام عشرية. |
| `docs/PRE_PUBLISH_CHECKLIST.md` | skills/marketing-and-distribution/SKILL.md | marketing-and-distribution بيملك الباكدج، والقائمة بتتأكد بس إن كل مالك اتسأل. | قائمة بتكتب الباكدج كمان تبقى مالك تانى للعنوان والتاجز. |
| `docs/PRE_PUBLISH_CHECKLIST.md` | workflows/studio-pipeline/GATES.md | GATES.md بيملك اللي بيشتغل في الخط (G0-G8)، والقائمة دي بتملك اللي لازم يكون صح قبل الرفع. | بوابات الخط بتخلص عند الحكم. الرفع له فشله الخاص: قناة غلط، تكرار، إفصاح ناقص، ملف مش بيترفع. |
| `skills/viral-thumbnail-design/SKILL.md` | marketing-and-distribution | viral-thumbnail-design for the thumbnail, cover and Frame 0 poster design and audit; marketing-and-distribution for title, description, tags, handle and the package as a whole | both touch packaging, but the image has one owner and the words around it have another |
| `build/tunnels1.py` | build-cmplib-py | build-cmplib-py | cmplib owns the cast and the drawing; this file owns this film's choreography |
| `engine/2d-documentary/` | build/studio.py | studio.py for the vertical lane's panels and figures; this engine for 3D sets and a floating camera | two different rigs on purpose: a flat panel film and a filmed 3D set do not share geometry |
| `docs/VIDEO_BRIEF.md` | build/plans/<film>.plan.json | الخطة هي السجل المقروء للآلة اللي build/plan.py بيكتبه وgate.py بيقراه، والبريف الصفحة اللي جانبه للإنسان. | كاتبين على أرتيفاكت واحد أغلى غلطة. البريف مش بيبقى مدخل للبوابة. |
| `skills/2d-documentary/SKILL.md` | skills/scene-description/SKILL.md | this skill for the documentary lane's beat table and angle list; scene-description for the vertical lane's shot spec | the two lanes have different frame sizes, cameras and gates, and one table for both would hide which rule applies |
| `skills/creative-script/SKILL.md` | story-and-hook | creative-script للفكرة وصياغتها، وstory-and-hook للبنية والتوقيت | الاتنين بيوصفوا الفكرة فى سطر؛ creative-script شايلة قانون المصدر اللى الخطة والبوابة بيفرضوه، وstory-and-hook شايلة الإيقاع والبيتات. |
| `skills/keyword-outlier-recommendations/SKILL.md` | skills/search-demand/SKILL.md | search-demand بيملك السحب والملف المؤرخ وقاعدة الـ٧ أيام والصياغة اللي العنوان بيقودها. | السحب دليل مقيس من المنصة، والسكور هنا بيرتب مرشحين جوه ليستتنا. الترتيب مينفعش يبقى بديل عن السحب. |
| `skills/keyword-outlier-recommendations/SKILL.md` | skills/marketing-and-distribution/SKILL.md | marketing-and-distribution بيملك الباكدج: الوصف والتاجز والعنوان في مكانه. | المهارة دي بتسلّمه ليستة تاجز مرتبة وعنوان مسكور، مش بتحدد الباكدج. |
| `skills/notanextra-whatif-story-engine/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/search-demand/SKILL.md` | creative-script | search-demand للطلب والعنوان، وcreative-script للفكرة وصياغتها | creative-script بتاخد الفكرة من فيديو مقاس، وده معناه إن فيلم نجح مش إن في ناس بتدور على الموضوع. search-demand النص التاني للقرار. |
| `skills/story-excitement/SKILL.md` | skills/full-cartoon-film-rehook-system/SKILL.md | story-excitement owns whether the story is exciting (8 elements + audit); full-cartoon-film-rehook-system owns long-form hook-ladder scheduling | excitement architecture vs rehook placement are separate gates |
| `skills/studio-standard/SKILL.md` | workflows/studio-pipeline/GATES.md | كل واحد بيملك ليسته: studio-standard للسقف (C1-C5)، وGATES.md لللى بيتنفّذ (G0-G8) | كانوا بيتشاركوا حروف G، والـG4 كان يعنى الحرفة فى ملف وتدقيق الحركة فى التانى. studio-standard بقى بيرقّم معاييره C1-C5 وبيقولها، فالحرف بقى معناه واحد. |
| `skills/viral-mechanism-router/SKILL.md` | skills/hook-taxonomy-mandatory/SKILL.md | hook-taxonomy-mandatory بيملك أنواع الهوك وحقول الإعلان. | الراوتر بيختار الميكانيزمات حوالين الهوك، والهوك نفسه له مالك واحد بـ٣٦ نوع. |
| `skills/viral-mechanism-router/SKILL.md` | skills/trend-idea-mining/SKILL.md | trend-idea-mining بيملك مصدر دليل الطلب. | الراوتر بيرتب ميكانيزمات مناسبة للنوع، مش بيقرر إذا كان فيه طلب. |
| `skills/viral-mechanism-router/SKILL.md` | skills/viral-skill-taxonomy/SKILL.md | الراوتر بيختار، وviral-skill-taxonomy هو الفهرس اللي بيختار منه. | جدول ١١٠ ميكانيزم قرار مختلف عن اختيار اللي الفيلم بيستخدمه، والتانى لازم يسمّى كسبان. |
| `skills/camera-angles/SKILL.md` | skills/cinematography/SKILL.md | cinematography chooses the angle and the move; camera-angles reads the source's angle, writes it as numbers and holds the render to them | a shot can be well chosen and still be drawn from the wrong side, which is what happened to film10 for three runs |
| `skills/character-beauty-law/SKILL.md` | skills/character-design/SKILL.md | character-beauty-law owns the beauty rubric gate; character-design owns construction/traits depth | gate vs construction are separate concerns |
| `skills/depth-texture-3d/SKILL.md` | lighting | depth-texture-3d for layer values and rim light; lighting for the key direction and softness per scene | both touch light on the figure, but depth-texture-3d owns the depth stack and lighting owns the key |
| `skills/depth-texture-3d/SKILL.md` | colour-and-grade | depth-texture-3d for per-layer saturation; colour-and-grade for the final warm grade and black/white points | layer saturation is set while drawing; the grade is applied after |
| `skills/emotion-prompt-library/SKILL.md` | skills/emotional-voice-storytelling/SKILL.md | emotional-voice-storytelling بيملك قوس الصوت وورقة التوجيه الصوتي. | الورقة هنا بتلوّن سطر واحد، والقوس على مستوى الفيلم له مالك واحد بـQC بتاعه. |
| `skills/emotion-prompt-library/SKILL.md` | skills/performance-and-emotion/SKILL.md | performance-and-emotion بيملك أداء الجسم في الحركة. | برومبت لقطة ساكنة وأداء متحرك حاجتين مختلفين. المكتبة بتكسب في البرومبت، والمهارة دي في الحركة. |
| `skills/emotion-prompt-library/SKILL.md` | skills/character-design/SKILL.md | character-design وcostume-and-wardrobe وproduction-design بيملكوا الأقفال، وقاعدة الحجاب في المسار بتكسب أى ورقة. | ورقة إحساس بتغيّر وش أو لبس بتكسر قفل معتمد قبله. |
| `skills/frame-layout/SKILL.md` | skills/drawing-and-colour/SKILL.md | drawing-and-colour owns the faces and the mass; frame-layout owns where words sit and how big they get | type scale and body weight were being traded against each other with no rule to arbitrate |
| `skills/natural-colour-palettes/SKILL.md` | skills/palette-and-costume-casting/SKILL.md | natural-colour-palettes owns palette families + vivid measurement; palette-and-costume-casting owns casting costume inside the palette | palette law vs costume casting are separate gates |
| `skills/sir-al-ishraq-look/SKILL.md` | skills/sir-al-ishraq/SKILL.md | sir-al-ishraq owns the verse, sound, hijab, text boxes and the publish gates; this skill owns the image lane, the light, the palette, the type weight and the cut rhythm | the channel contract was written before the look existed, so a film could pass every gate with flat code-drawn frames - which is exactly the film the owner deleted on 25 Dec 2026 |
| `skills/anti-robotic-natural-motion/SKILL.md` | skills/character-rigging/SKILL.md | anti-robotic-natural-motion owns motion quality law + QC; character-rigging owns rig construction/engine | motion law vs rig mechanics are separate gates |
| `skills/hollywood-camera-movement/SKILL.md` | skills/cinematography/SKILL.md | cinematography chooses shot layers; hollywood-camera-movement quantifies move speed/scale/easing and genre recipes | choice vs numeric execution |
| `skills/hollywood-camera-movement/SKILL.md` | skills/camera-angles/SKILL.md | camera-angles measures static angle; hollywood-camera-movement owns movement over time | still contract vs motion |
| `skills/hollywood-camera-movement/SKILL.md` | skills/notanextra-whatif-story-engine/SKILL.md | what-if locked lane keeps locked>=80%; hollywood lane moves by declared budget | lane declaration prevents grammar conflict |
| `skills/cartoon-sound-layers/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/full-cartoon-film-rehook-system/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/palette-and-costume-casting/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/professional-montage-editing/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/story-voice-casting/SKILL.md` | skills/story-and-hook/SKILL.md | what-if long-form lane: notanextra-whatif-story-engine owns premise/script/directing; story-and-hook owns vertical Shorts beats | different format, pacing and narration law, measured separately |
| `skills/sir-al-ishraq/SKILL.md` | skills/quran-and-hadith/SKILL.md | quran-and-hadith بتملك تنفيذ الآية، وسر الإشراق بيملك المسار وبيشغّلها. | the lane does not re-derive the recitation, the credit or the duck depth: it calls the skill that already has them and turns them into gate checks. |
| `skills/sir-al-ishraq/SKILL.md` | skills/sound-and-music/SKILL.md | sound-and-music للمكس، وسر الإشراق لقانون الموسيقى والنشيد على القناة. | the house skill allows a score; this channel runs none, and its reverb bands are the lane's numbers rather than the house defaults. |
| `skills/sir-al-ishraq/SKILL.md` | workflows/studio-pipeline/pipeline.json | كل خط بيملك مراحله وبواباته، والبوابات متسمّاة IS-* عشان مفيش حرف يبقى له معنيين. | the owner ordered a separate pipeline for this channel on 2026-12-21; the gates are namespaced IS-* so no letter means two things. |
| `skills/viral-skill-taxonomy/SKILL.md` | skills/viral-mechanism-router/SKILL.md | viral-mechanism-router بيختار الميكانيزمات للفيلم، والصفحة دي الفهرس وراه. | فهرس بيقرر كمان يبقى كتاب قواعد تانى. الاختيار محتاج مالك واحد وفحص موانع. |
| `skills/viral-skill-taxonomy/SKILL.md` | skills/studio-standard/SKILL.md | studio-standard بيكسب في كل حاجة: السقف وجدول الطاقم والقواعد غير القابلة للتفاوض. | التصنيف خريطة ميكانيزمات، مش سقف البيت. |
| `build/exemptions/tunnels1.exemption.json` | gate-py | gate-py | the gate owns the verdict; the exemption document is the evidence it validates |
| `skills/virality-score-gate/SKILL.md` | skills/viral-video-analyzer/SKILL.md | كل واحد بيسأل سؤاله: viral-video-analyzer بيفكّ فيديو مرجعي لأدلة، وvirality-score-gate بيقيّم فيلمنا. | اتجاهين مختلفين. قراءة فيديو منافس تفكيك، وتقييم فيلمنا بوابة. دمجهم يدخّل أرقام منافس في حكمنا. |
| `skills/virality-score-gate/SKILL.md` | skills/viral-probability-gate/SKILL.md | viral-probability-gate بيملك الصياغة وانضباط الأرقام؛ السكور هنا مدخل واحد عنده. | المجال وسقف ٣٥٪ انضباط في الكلام مش قياس. البوابة مينفعش تبدأ تقتبس سكورها كاحتمال. |
| `skills/virality-score-gate/SKILL.md` | gate.py | gate.py بيكسب دايمًا: فيلم REFUSED يفضل مرفوض بأى سكور. | السكور بيقرا بكسلات وكلام، والبوابة بتقرا الملف المشفّر مقابل بروفايل مصدر مقيس. |
| `tools/virality-analyzer/virality/__main__.py` | skills/virality-score-gate/SKILL.md | المهارة بتملك إمتى تشغّله وإزاي تقرا الحكم، والمدخل ده الكود. | أرتيفاكت واحد ومالك واحد. الكود مش بيقرر إذا كان السكور بيوقف رفع، قرار المالك هو اللي بيقرر. |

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

المصدر للتفاصيل المكتوبة بإيد هو `INDEX.json`. و`python3 docs/build_index.py` بيولّد الخريطتين، و`--check` بيفشل لو واحدة منهم على الديسك اتختلفت. أى مجلد فيه `SKILL.md` تحت أى جذر من جذور المكتبة (`skills/library_roots.py`) بيظهر هنا حتى لو محدش كتبه فى الـJSON: السطر ده بيكرر وصف المهارة نفسها، وبيفضل مختصر لحد ما حد يكتب تفاصيله فى الـJSON.
