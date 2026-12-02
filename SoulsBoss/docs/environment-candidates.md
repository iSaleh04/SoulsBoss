# M2 — مرشحو أصول البيئة القوطية المجانية

صورة مقارنة محلية: `reviews/M2/environment_candidates.jpg`

> هذه مرحلة اختيار فقط. لم تُضف أي أصول بعد إلى المشروع. عند إضافة الأصل المختار سننشئ/نحدث `docs/assets-sources.md` بالمصدر والرخصة كما تظهر في Fab.

## التوصية العملية

**الأفضل أن نبدأ بحزمة رئيسية واحدة ثم نضيف قطعة مركّزة فقط عند الحاجة.**

1. **Medieval Dungeon — Infuse Studio** — المرشح الأول للمعمار الداخلي والأسلوب القوطي/السجن.
   - Fab: https://www.fab.com/listings/c13bd0dc-ac4d-4595-b284-f81386b2e6ef
   - مجاني، تقييم عالٍ 4.7 ومراجعات كثيرة، ضمن Permanent Collection.
   - modular dungeon/crypt مع مشاعل وقطع props.
   - الخامات في حدود 512–2048 حسب وصف الحزمة، وهذا مناسب لذاكرة RTX 3050 Ti 4GB.
   - ملاحظة: أصله أقدم من UE4 لكن تحدثت تقارير المستخدمين عن دعم UE5.x؛ سنختبره فعلياً في 5.8 بعد إضافته.

2. **Dungeon Environment / 135+ Assets — PackDev** — المرشح الأول للـ props والإحساس الحديث الداكن.
   - Fab: https://www.fab.com/listings/bb39bae4-7f7a-4127-b07e-151cf52db0f6
   - مجاني، تقييم 4.6، واقعي/داكن، مصمم PBR ويذكر Lumen والأداء.
   - ممتاز لتزيين زوايا الساحة بالسلاسل والأسلحة والشموع والتفاصيل.
   - قد يكون أقل اكتمالاً من Medieval Dungeon كمعمار modular صرف لأنه معروض أساساً كحزمة props.

3. **Free Dark Fantasy Stone Statue, Pedestal, and Sword — TEMPORAL ANOMALY** — قطعة مركزية اختيارية ممتازة.
   - Fab: https://www.fab.com/listings/9aceb3ef-8c74-432b-b83a-4edfa957926f
   - مجاني، تمثال/قاعدة/سيف مناسب جداً كمحور بصري لساحة زعيم.
   - ليس بيئة كاملة؛ يستخدم كتكملة لا كأساس.

## خيارات احتياطية أو غير مفضلة حالياً

4. **Modular Fantasy Castle — Forge of Fantasy**
   - Fab: https://www.fab.com/listings/6c8fd8d8-9295-4844-8466-0a9096e8872c
   - مجاني وmodular وفيه أبواب وفوانيس.
   - المظهر المعروض خارجي/نهاري أكثر من كونه ساحة زعيم داكنة؛ احتياطي إذا لم تعمل خيارات dungeon.

5. **Last Wizard FREE — RetroStyle Games**
   - Fab: https://www.fab.com/listings/6c0c7f4f-f872-476b-82d7-b5bcf417adff
   - مجاني وصغير نسبياً ويدعم UE5.8 صراحة، وفيه غرفة castle جاهزة 10×10م.
   - أسلوبه stylized/cartoon أكثر من Paragon الواقعي؛ احتياطي فقط إن أردنا تجربة سريعة خفيفة.

6. **Free Sample Dark Fantasy Gothic Environment Kitbash — Oleg Ushenok**
   - Fab: https://www.fab.com/listings/338af1ae-80da-4d94-b3ef-38368e287678
   - مجاني لكنه عينة بناء واحدة فقط من حزمة مدفوعة.
   - مظهره قوي جداً، لكنه لا يكفي وحده لبناء ركن/ساحة modular.

## اقتراح التنفيذ

- **خيار آمن:** أضف `Medieval Dungeon` أولاً. إن احتجنا تفاصيل أحدث أضف `Dungeon Environment / 135+ Assets` لاحقاً.
- **خيار أقوى بصرياً:** أضف `Medieval Dungeon` + `Dungeon Environment / 135+ Assets` معاً، وأضف التمثال اختيارياً إن أردنا مركزاً بصرياً واضحاً.
- لا أنصح بإضافة الكل الآن؛ كل حزمة تضيف حجماً ووقت تحميل للمشروع.

## ملحق بعد فحص توافق UE5.8

ملاحظة مهمة: ظهور `Medieval Dungeon` كغير متوافق في Fab يعني أن البائع لم يعلّمه رسمياً لـ5.8، ولا يعني بالضرورة أن الأصول لن تعمل؛ أصول UE4/UE5 القديمة كثيراً ما تفتح في الإصدارات الأحدث. سنختبره عملياً لأن المستخدم اختار تنزيله على أي حال.

### بدائل مجانية مرتبة حسب الأولوية

1. **Dungeon Environment / 135+ Assets — PackDev**
   - https://www.fab.com/listings/bb39bae4-7f7a-4127-b07e-151cf52db0f6
   - مجاني، واقعي وداكن، 135+ أصل، ذو تقييم 4.6.
   - أفضل بديل مباشر إذا فشل Medieval Dungeon أو ظهر قديم الشكل داخل 5.8.
   - لم يعلن صراحة دعم 5.8 في النص المقروء، لكنه حديث ويذكر Lumen.

2. **Last Wizard FREE — RetroStyle Games**
   - https://www.fab.com/listings/6c0c7f4f-f872-476b-82d7-b5bcf417adff
   - مجاني ويذكر UE5.8 صراحة، وحجمه في صيغة Unreal نحو 180MB حسب صفحة CGTrader.
   - غرفة castle جاهزة وخفيفة، لكنه stylized أكثر من Paragon؛ مناسب كحل سريع آمن لا كخيار جمالي أول.

3. **Dark Ruins Megascans Sample — Quixel Megascans**
   - https://www.fab.com/listings/836ed2f8-e2d6-49be-98d3-59d104bd351e
   - مجاني ورسمي من Quixel، photorealistic ruins/temple/cave، تقييم 4.4.
   - الإصدار المعروض خارجياً 5.5–5.6 والحجم/الدقة عاليان؛ قوي بصرياً لكنه أخطر على VRAM والتحميل.
   - لا أنصح به إلا إذا أردنا ruins خارجية/معبد مفتوح ولم تكفِ الحزم الأخف.

4. **Modular Fantasy Castle — Forge of Fantasy**
   - https://www.fab.com/listings/6c8fd8d8-9295-4844-8466-0a9096e8872c
   - مجاني، modular castle وفيه أبواب وفوانيس.
   - لا توجد مراجعات بعد، والمشهد المعروض نهاري/خارجي؛ احتياطي متوسط.

5. **Ancient Ruins – Free Asset Pack — Hyperdense**
   - https://www.fab.com/listings/c6bd4209-8420-499f-99b7-f47b8492b2d1
   - مجاني، 26 قطعة ruins، تقييم 4.8 لكن لعدد قليل من المراجعات.
   - مفيد كقطع تدمير/أطلال، وليس بيئة داخلية كاملة.

6. **Free Sample Dark Fantasy Gothic Environment Kitbash — Oleg Ushenok**
   - https://www.fab.com/listings/338af1ae-80da-4d94-b3ef-38368e287678
   - مجاني وجميل جداً، لكنه مبنى واحد فقط كعينة من حزمة مدفوعة؛ لا يكفي وحده.

### مسار Quixel خفيف ولكن يدوي

يمكن بدلاً من مشروع ضخم تحميل أصول Quixel فردية مجانية ونبني الركن يدوياً، مثل:

- Historic Medieval Church Ruin Wall Stone Modular 01: https://www.fab.com/listings/d4b3c149-6dcb-4966-9fbb-18b1f7723993
- Modular Stone Wall: https://www.fab.com/listings/16754e4c-74dd-4bc7-8833-025ef47df632
- Medieval Cellar Wall: https://www.fab.com/listings/2877a98f-84f8-47f8-86be-0ddce8912da6
- Medieval Church Wall: https://www.fab.com/listings/05998a91-4987-4066-936f-1c3d2165af42

هذا المسار واقعي جداً وخفيف نسبياً، لكنه يتطلب بناء يدوي أكثر وقد لا يعطي أقواساً/أسقفاً/dungeon props كافية من قطع قليلة.

### توصية الخطة البديلة

1. جرّب أولاً **Medieval Dungeon** الذي يجري تنزيله الآن.
2. إن لم يعمل أو لم يكن مقبولاً بصرياً، أضف **Dungeon Environment / 135+ Assets**.
3. إن أردنا توافق 5.8 المؤكد والحجم الصغير فقط، استخدم **Last Wizard FREE** كحل احتياطي.
4. لا نضيف Dark Ruins أو Medieval Village إلا إذا قررنا قبول حجم كبير جداً مقابل photorealism.
