# AGENTS.md — مشروع SoulsBoss

لعبة زعيم واحد بأسلوب Dark Souls على **Unreal Engine 5.8** بـ **C++ مع Blueprints**.

- **اقرأ `PLAN.md` كاملاً قبل أي عمل.** هو المرجع الوحيد.
- **مشروع Unreal:** `SoulsBoss/SoulsBoss.uproject`، والموديول `SoulsBoss`.
- **ممنوع تعديل بيانات الحركات** أو قصّها ووصلها. كل شخصية تستخدم حركاتها الأصلية (PLAN.md القسم 3.3).
- **ممنوع توليد مجسمات أو خامات بالكود.** أصول جاهزة مجانية فقط.
- **أصول Fab و Paragon لا تُعدّل.** ما ينشئه المشروع يوضع تحت `/Game/SoulsBoss/`.
- **`..\old-project` للقراءة فقط.**
- **القبول البصري للمستخدم وحده**، عبر فيديو في `reviews/` في نهاية كل مرحلة. لا تبدأ مرحلة قبل موافقته على السابقة.
- **الأرقام** في `SoulsBoss/Data/*.csv`، وتُكتب بعد مشاهدة الحركة.
- **الصدفة:** Windows PowerShell 5.1، فلا تستخدم `&&` ولا `||`.
- **البناء:** `& 'C:\Program Files\Epic Games\UE_5.8\Engine\Build\BatchFiles\Build.bat' SoulsBossEditor Win64 Development -Project='C:\Users\lolsa\myGame\new-project\SoulsBoss\SoulsBoss.uproject' -WaitMutex`
- **في نهاية كل مرحلة:** بناء واختبارات، Save All، فيديو مراجعة، commit، تحديث سجل التقدم في `PLAN.md`.
