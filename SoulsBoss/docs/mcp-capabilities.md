# M0 — قدرات MCP والمحرر في SoulsBoss

**المشروع:** SoulsBoss — Unreal Engine **5.8.4** (`5.8.4-58902052+++UE5+Release-5.8`)، C++ مع Blueprints.  
**التاريخ:** 2026-12-01. **المحرر:** يعمل محلياً، وخادم MCP على `http://127.0.0.1:8000/mcp`.

هذا الملف يحدّث ما تغيّر عن مراجعة المشروع القديم `..\old-project\docs\mcp-capabilities.md`، ويسجل ما تم التحقق منه فعلياً في مشروع SoulsBoss.

## 1. تحقق مباشر في هذا المشروع

| القدرة | الحالة | الدليل/الملاحظة |
|---|---|---|
| تشغيل خادم MCP تلقائياً | ✅ يعمل | `Config/DefaultEditorPerProjectUserSettings.ini` فيه `ServerUrlPath=/mcp` و`ServerPortNumber=8000` و`bAutoStartServer=True` |
| اتصال Devin بخادم MCP | ✅ يعمل | `list_toolsets` و`describe_toolset` و`call_tool` نجحت |
| فتح المشروع في المحرر | ✅ يعمل | `UnrealEditor.exe` يعمل بمشروع `SoulsBoss.uproject` |
| بناء `SoulsBossEditor` | ✅ يعمل | `Build.bat ... -WaitMutex` انتهى بـ `Result: Succeeded` في 8.72 ثانية |
| Python remote execution | ✅ يعمل | فُعّل `bRemoteExecution=True` في `Config/DefaultEngine.ini`؛ اختُبر `tools/remote_exec.py` بقراءة `unreal.Paths.project_dir()` |
| `ProgrammaticToolset.execute_tool_script` | ✅ يعمل | استُخدم لجمع عدد حركات ومجسمات الشخصيات الأربع دفعة واحدة |
| `AssetTools.find_assets` و`get_asset_tags` | ✅ يعمل | وُجدت حركات Paragon، ووسوم `AnimSequence` تعطي `SequenceLength` و`bEnableRootMotion` و`NumFrames` و`Skeleton` |
| `SkeletalMeshTools.get_bone_names` | ✅ يعمل | هيكل Greystone قرئ من المحرر، وأول عظمة هي `root` |
| `EditorAppToolset.StartPIE/StopPIE/IsPIERunning` | ✅ يعمل | بدأ PIE عائم وأوقف بنجاح |
| `EditorAppToolset.CaptureViewport` | ⚠️ جزئي | يعمل فقط عند تمرير `captureTransform` صراحة؛ الاستدعاء بدونها فشل برسالة تطلب قيمة افتراضية |
| تسجيل فيديو PIE | ✅ يعمل | `tools/record_editor_video.py` سجل `reviews/M0/pie_recording_smoke_test.mp4` بنجاح. التفاصيل في `docs/video-recording.md` |

## 2. ما تغيّر عن توثيق المشروع القديم

1. **ظهر `FabToolset.FabToolset` في قائمة الأدوات.** التوثيق القديم قال إنه لا توجد واجهة Fab عملية. الجديد يعرض بحثاً وتفاصيل وتثبيتاً عبر جلسة المستخدم في Fab. لم أختبر التثبيت في M0، لذلك حالته هنا **schema/presence فقط** لا تحقق كامل.
2. **MCP في SoulsBoss يبدأ تلقائياً بعد إضافة ملف الإعداد.** لم يكن يعمل عند أول تشغيل لأن المشروع الجديد لم يكن فيه `DefaultEditorPerProjectUserSettings.ini`.
3. **Python remote execution مفعّل الآن في SoulsBoss** مثل المشروع القديم، وهو الطريق العملي للجرد التفصيلي للحركات ولأتمتة المشاهد.
4. **التقاط الفيديو الثابت اعتمد تسجيل نافذة PIE بـ ffmpeg** بدل الاعتماد على لقطات viewport منفردة. السبب أن `gdigrab` يلتقط ما هو ظاهر فعلاً؛ لذلك السكربت يصغّر النوافذ الحاجبة مؤقتاً.
5. بقية قدرات Blueprints/DataTables/Niagara/UMG/Sequencer لم تُعَد تجربتها في SoulsBoss لأن M0 لا يحتاجها. مراجعة المشروع القديم ما زالت مرجعاً تقنياً لها على نفس إصدار المحرر.

## 3. القيود التي ما زالت متوقعة من مراجعة 5.8 القديمة

هذه لم تُختبر من جديد في SoulsBoss، لكن لا يوجد ما يدل على تغيرها في نفس إصدار المحرر:

- تعبئة UserDefinedStruct/UserDefinedEnum برمجياً ما زالت صعبة أو محمية.
- لا يوجد API مؤكد لتأليف AnimMontage composite sections.
- لا يوجد API مؤكد لتأليف AnimGraph/state machines داخل Animation Blueprints.
- عند الحاجة لهذه الأشياء نفضّل C++ أو إعداداً يدوياً محدوداً بعد سؤال المستخدم، حسب قواعد PLAN.md.

## 4. أدوات محلية أضيفت في M0

- `tools/remote_exec.py` — تنفيذ Python داخل المحرر عبر PythonScriptPlugin.
- `tools/record_editor_video.py` — تسجيل نافذة PIE/المحرر إلى MP4.

## 5. ملاحظات تشغيل

- `tools/remote_exec.py --eval` يقبل **تعبيراً واحداً** فقط، لا جملة Python كاملة. للجمل المتعددة استخدم ملفاً مع `--file`.
- `AssetTools.find_assets` يحتاج `folder_path` و`name` حتى لو كان `name` فارغاً.
- `CaptureViewport` يحتاج `captureTransform` و`annotations` رغم أن المخطط يعرضهما كاختياريين.
