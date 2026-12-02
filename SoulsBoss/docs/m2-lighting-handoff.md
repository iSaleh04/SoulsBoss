# تسليم مهمة إضاءة M2 للوكيل الثاني

> هذا الملف مكتوب ليُعطى كاملاً لوكيل آخر. الهدف نقل السياق بلا أن يضطر الوكيل الجديد لقراءة كل تاريخ الجلسة.

---

## 1. موجه جاهز للنسخ واللصق

انسخ النص التالي كما هو إلى الوكيل الثاني:

```text
أنت وكيل جديد تكمل مشروع SoulsBoss. اقرأ أولاً:
- C:\Users\lolsa\myGame\AGENTS.md
- C:\Users\lolsa\myGame\new-project\AGENTS.md
- C:\Users\lolsa\myGame\new-project\PLAN.md
- C:\Users\lolsa\myGame\new-project\SoulsBoss\docs\m2-lighting-handoff.md

مهمتك محدودة جداً: تحسين إضاءة خريطة M2 فقط.
الخريطة: /Game/SoulsBoss/Maps/L_M2_BeautySlice
ملفها المحلي: C:\Users\lolsa\myGame\new-project\SoulsBoss\Content\SoulsBoss\Maps\L_M2_BeautySlice.umap

حكم المستخدم الحالي:
- الإضاءة غير مقبولة.
- الكاميرا مقبولة ولا تغيرها.
- الحركات والأنيميشن مقبولة ولا تغيرها.
- لا تغير تخطيط اللعب ولا أصول Paragon ولا كود الشخصية إلا إذا كان ضرورياً لضبط عرض الإضاءة فقط، وإن فعلت فاذكر السبب.

الهدف البصري:
إضاءة Dark Souls واقعية داكنة عالية التباين، لكن ليست سوداء مسطحة. يجب أن تكون ملامح Greystone والأرضية والجدران والقبو والتمثال مقروءة، وأن يكون التمثال/الشموع محوراً بصرياً واضحاً. تجنب الإضاءة البرتقالية المسطحة أو الحرق الزائد أو الظلام الكامل. حافظ على الجو القوطي والضباب.

قيود مهمة:
- لا تعدل أصول Fab أو Paragon في مجلداتها.
- كل تعديل project-owned داخل /Game/SoulsBoss فقط، وغالباً سيكون في الخريطة نفسها أو Material Instance/PostProcess project-owned.
- لا تقص أو تعدل أي حركة.
- لا تغير الكاميرا أو الحركات لأنها اعتمدت من المستخدم.
- استخدم أصول Medieval Dungeon الموجودة؛ لا تطلب شراء أي شيء.
- في نهاية العمل سجل فيديو قصيراً واضحاً من اللعب الفعلي يبين الإضاءة قبل/أثناء الحركة، وضعه في reviews/M2/، ثم توقف لمراجعة المستخدم.

نقاط تقنية حرجة معروفة:
1. في Unreal Python لا تعتمد على positional args في unreal.Rotator؛ ترتيبها الفعلي في هذه البيئة غير بديهي. استخدم دائماً unreal.Rotator(pitch=..., yaw=..., roll=...).
2. مجسمات Medieval Dungeon لا تحمل collision primitives حقيقية؛ توجد مكعبات collision خفية داخل الخريطة، فلا تحذفها.
3. مشاعل BP_Torch في demo الأصلي كانت intensity=5000 وradius=1000 وvolumetric scattering=4، مع PostProcess مخصص. هذه ليست بالضرورة القيم النهائية الصحيحة هنا، لكنها نقطة مرجعية.
4. إعدادات PostProcess في خريطة Demonstration الأصلية كانت: Histogram exposure، auto exposure bias=0، min brightness≈4.0، max brightness≈3.142858، bloom intensity≈0.675، bloom threshold=-1، vignette≈0.6.
5. لا تكرر خطأ سحب التعريض إلى الأسود؛ جرّب تغييراً واحداً ثم صوّر/افحص.
6. نفذ القياسات والتصوير على اللعب الفعلي وليس على viewport وحده إن أمكن.

قبل التعديل افتح الخريطة وصوّر مرجعاً قبلياً قصيراً. بعد كل تعديل صوّر أو التقط لقطة وقارن. عند الانتهاء اكتب ملاحظاتك في reviews/M2/lighting-iteration-notes.md وحدّث PLAN.md فقط بما يلزم.
```

---

## 2. حالة المشروع الحالية

- المشروع: `C:\Users\lolsa\myGame\new-project\SoulsBoss\SoulsBoss.uproject`
- المحرك: Unreal Engine 5.8
- الفرع الحالي: `sword-anims-ual`
- آخر commit عند كتابة هذا الملف:
  `227e8d5 M2: Build the first dark arena corner and player slice`
- خريطة M2:
  `/Game/SoulsBoss/Maps/L_M2_BeautySlice`
- الملف:
  `new-project/SoulsBoss/Content/SoulsBoss/Maps/L_M2_BeautySlice.umap`
- البناء الحالي ناجح.

## 3. قرارات المستخدم الثابتة لهذه المرحلة

- اللاعب: **Greystone**
- الزعيم المستقبلي: **Sevarog**
- المراوغة المستقبلية: **dash** من حركات Paragon الاتجاهية
- الكاميرا الحالية: **مقبولة**
- الحركات الحالية: **مقبولة**
- الإضاءة الحالية: **غير مقبولة**

لذلك الوكيل الثاني يجب ألا يضيع وقتاً في تغيير الكاميرا أو الأنيميشن.

## 4. ما هو موجود في الخريطة الآن

الخريطة ركن واحد من dungeon باستخدام Medieval Dungeon:

- أرضية modular 3×3.
- جداران في الزاوية.
- أعمدة وسقف vaulted.
- تمثال/قاعدة/سيف من حزمة `TA_Sample_Statue` كقطعة مركزية.
- شموع و مشاعل قليلة.
- ضباب حجمي خفيف.
- PostProcess volume مستوحى في البداية من خريطة demo.
- مكعبات collision خفية لأن مجسمات الحزمة نفسها لا توفر collision صالحاً للعب.

## 5. لماذا الإضاءة الحالية ضعيفة بصرياً

ملاحظات من لقطات المراجعة الحالية:

- أجزاء كبيرة من الجدران والخلفية سوداء تماماً، فلا يُقرأ عمق الركن.
- التمثال والقطعة المركزية غير واضحين بما يكفي.
- الشخصية أحياناً تصبح silhouette شبه كامل.
- الأرضية والسقف يظهران جيداً قرب الشموع، لكن الانتقال إلى الظلام حاد ومسطح.
- لا يوجد separation واضح بين اللاعب والخلفية.
- الإحساس العام قريب من Dark Souls في الظلام، لكنه يفتقر إلى طبقات الإضاءة والقراءة البصرية.

هذه ملاحظات وصفية فقط. المعيار النهائي هو رأي المستخدم بعد مشاهدة فيديو جديد.

## 6. ملفات مرجعية مهمة

- فيديو المراجعة الحالي:
  `new-project/SoulsBoss/reviews/M2/m2_beauty_slice_review.mp4`
- صور فحص:
  `new-project/SoulsBoss/reviews/M2/final_check_sheet.jpg`
  `new-project/SoulsBoss/reviews/M2/pie_rotation_check.jpg`
- لقطة قياس الأداء القديمة:
  `new-project/SoulsBoss/reviews/M2/m2_stat_capture.jpg`
- سكربت بناء الخريطة الأول:
  `new-project/SoulsBoss/tools/ue/build_m2_corner.py`
- إصلاح rotations:
  `new-project/SoulsBoss/tools/ue/fix_m2_rotations.py`
- إصلاح collision:
  `new-project/SoulsBoss/tools/ue/fix_m2_collision.py`
- ضبط إضاءة تجريبي سابق:
  `new-project/SoulsBoss/tools/ue/fix_m2_corner_pass1.py`
  `new-project/SoulsBoss/tools/ue/fix_m2_corner_pass2.py`
  `new-project/SoulsBoss/tools/ue/fix_m2_corner_pass3.py`

يمكن للوكيل الجديد قراءة هذه السكربتات، لكن لا يلزم اتباعها حرفياً.

## 7. معلومات تقنية دقيقة قد توفر وقتاً

### Rotator في Python

في هذه البيئة:

```python
unreal.Rotator(1,2,3)
```

لا تعطي الحقول بالترتيب الذي يتوقعه كثير من الأمثلة. استخدم دائماً:

```python
unreal.Rotator(pitch=p, yaw=y, roll=r)
```

هذا الخطأ سبب سقوط/انحراف rotations في البداية وتم إصلاحه.

### Collision

حزمة Medieval Dungeon المستخدمة هنا لا تحمل collision primitives عملية في أرضياتها. توجد actors داخل الخريطة بأسماء مثل:

- `Collision_Floor_M2`
- `Collision_Wall_South_M2`
- `Collision_Wall_West_M2`

لا تحذفها ولا تجعلها مرئية.

### بيانات الإضاءة المرجعية من خريطة demo

في `/Game/MedievalDungeon/Maps/Demonstration` كانت القيم التقريبية:

- `BP_Torch` point light:
  - intensity: `5000`
  - attenuation radius: `1000`
  - cast shadows: `false`
  - volumetric scattering intensity: `4`
- SkyLight:
  - intensity: `0.5`
  - cast shadows: `true`
- Fog:
  - density: `0.02`
  - volumetric fog: `true`
- PostProcess:
  - unbound: `true`
  - auto exposure method: Histogram
  - auto exposure bias: `0`
  - min brightness: `4.000000953674316`
  - max brightness: `3.1428580284118652`
  - bloom intensity: `0.675`
  - bloom threshold: `-1`
  - vignette intensity: `0.6`

لا تعتبر هذه القيم هدفاً نهائياً؛ هي فقط مرجع يثبت أن الحزمة صُممت حول تعريض/معالجة معينة.

### إعدادات scalability الحالية

في `DefaultEngine.ini` أضيفت إعدادات لتجنب ضغط VRAM:

```ini
[SystemSettings]
sg.TextureQuality=1
r.Streaming.MipBias=1
sg.ShadowQuality=1
sg.EffectsQuality=1
sg.PostProcessQuality=1
sg.GlobalIlluminationQuality=1
sg.ReflectionQuality=1
```

## 8. حالة الأداء

القياس الرقمي الناجح الوحيد حتى الآن كان عند **1280×720**:

- 55.03 FPS
- Frame: 18.17ms
- Game: 3.51ms
- Draw: 18.16ms
- GPU: 16.35ms
- VRAM: 2.86 / 3.29GB

هذا ليس قياس 1600×900 النهائي. عند الانتهاء من الإضاءة يجب إعادة قياس 1600×900 نظيفاً إن أمكن. لا تضحِّ بالوضوح البصري كله من أجل الأداء قبل معرفة الرقم الحقيقي.

## 9. طريقة عمل مقترحة للوكيل الثاني

1. اقرأ ملفات المشروع الإلزامية.
2. شغّل المحرر وافتح `/Game/SoulsBoss/Maps/L_M2_BeautySlice`.
3. صوّر مرجعاً قبلياً من اللعب الفعلي.
4. عدّل الإضاءة فقط، بتغييرات صغيرة قابلة للمقارنة.
5. اجعل أولوية التعديل:
   - قراءة اللاعب والأرض أمامه.
   - فصل اللاعب عن الخلفية.
   - إظهار جدارين/أعمدة/قبو بدرجة خافتة بدل الأسود الكامل.
   - جعل التمثال/الشموع نقطة اهتمام واضحة.
   - الحفاظ على الظلال العميقة بدون قتل المشهد.
6. صوّر بعد كل تعديل مهم.
7. لا تلمس الكاميرا أو الأنيميشن.
8. أنتج فيديو مراجعة جديداً في `reviews/M2/` وسمّه بوضوح، مثلاً:
   `m2_lighting_iteration_01.mp4`
9. اكتب `reviews/M2/lighting-iteration-notes.md` بما غيرته ولماذا.
10. توقف لمراجعة المستخدم.

## 10. حدود صارمة

- لا تعدل الحركات أو تقصها أو تغير سرعتها.
- لا تغير كاميرا اللاعب أو مسافة spring arm أو input.
- لا تعدل حزم `/Game/MedievalDungeon` أو `/Game/ParagonGreystone` أو `/Game/TA_Sample_Statue` نفسها.
- لا تضف أصولاً مدفوعة.
- لا تعتمد القبول بنفسك؛ المستخدم وحده يحكم بصرياً.
