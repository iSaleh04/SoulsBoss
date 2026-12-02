# مصادر الأصول الخارجية

كل الأصول الخارجية تبقى في مجلداتها الأصلية بلا تعديل. أي تخصيص خاص بالمشروع يوضع تحت `/Game/SoulsBoss/`.

## شخصيات Paragon المضافة من Fab

| الأصل | مجلد المشروع | المصدر | الرخصة/الشروط كما تظهر في الصفحة |
|---|---|---|---|
| Paragon: Greystone | `/Game/ParagonGreystone` | https://www.fab.com/listings/122fd7bf-6f12-4304-a930-cccbbacdaebc | مجاني من Epic Games لاستخدامه في مشاريع Unreal Engine؛ لا يجوز استخدام علامة PARAGON لتسمية اللعبة أو الإعلان عنها |
| Paragon: Kwang | `/Game/ParagonKwang` | Fab / Epic Games | مجاني من Epic Games لاستخدامه في مشاريع Unreal Engine؛ تطبق قيود علامة PARAGON نفسها |
| Paragon: Sevarog | `/Game/ParagonSevarog` | https://www.fab.com/listings/a4882b5e-cfad-4830-a3dd-46a6c31a79b2 | مجاني من Epic Games لاستخدامه في مشاريع Unreal Engine؛ لا يجوز استخدام علامة PARAGON لتسمية اللعبة أو الإعلان عنها |
| Paragon: Grux | `/Game/ParagonGrux` | Fab / Epic Games | مجاني من Epic Games لاستخدامه في مشاريع Unreal Engine؛ تطبق قيود علامة PARAGON نفسها |

## أصول البيئة المضافة في M2

| الأصل | مجلد المشروع | المصدر | ملاحظات الرخصة/الاستخدام |
|---|---|---|---|
| Medieval Dungeon — Infuse Studio | `/Game/MedievalDungeon` | https://www.fab.com/listings/c13bd0dc-ac4d-4595-b284-f81386b2e6ef | مجاني ضمن Fab/Permanent Collection؛ توزيع Fab القياسي. اختير كأساس معماري لركن الساحة |
| Free Dark Fantasy Stone Statue, Pedestal, and Sword — TEMPORAL ANOMALY | `/Game/TA_Sample_Statue` | https://www.fab.com/listings/9aceb3ef-8c74-432b-b83a-4edfa957926f | مجاني؛ توزيع Fab القياسي. يستخدم كقطعة مركزية/محور بصري |
| Dungeon Environment / 135+ Assets — PackDev | `/Game/Dungeon` | https://www.fab.com/listings/bb39bae4-7f7a-4127-b07e-151cf52db0f6 | مجاني؛ توزيع Fab القياسي. أضافه المستخدم أيضاً، وهو احتياط/مصدر props إن لزم |
| Free Sample Dark Fantasy Gothic Environment Kitbash — Oleg Ushenok | `/Game/Gothic_Environment` | https://www.fab.com/listings/338af1ae-80da-4d94-b3ef-38368e287678 | عينة مجانية؛ توزيع Fab القياسي. أضافها المستخدم أيضاً، وليست أساس الخطة الحالية |

## قرار الاستخدام الحالي

- أساس ركن M2: **Medieval Dungeon** لأنه عمل فعلياً داخل Unreal Engine 5.8 وفُتحت خريطة `Demonstration` بنجاح، وإضاءته/أسلوبه مناسبان للمشروع.
- القطعة المركزية: **TA_Sample_Statue**.
- لم تقرر بعد إعادة استخدام `/Game/Dungeon` أو `/Game/Gothic_Environment` في الركن الأول؛ إن استُخدم أي أصل منهما في الخريطة سيُذكر صراحة هنا وفي سجل المرحلة.

## ملاحظة دقة الخامات

القاعدة المستهدفة هي 2K أو أقل للأصول المستخدمة فعلياً بسبب RTX 3050 Ti 4GB. ستوثق نتيجة فحص الخامات المستخدمة في الخريطة بعد بناء الركن، مع أي قرار لتخفيض LOD Bias أو تجنب أصول 4K.
