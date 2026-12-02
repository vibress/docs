# البدء مع Vibress

Vibress منصة نشر واستضافة ذاتية. اختر إصدارًا مدعومًا محددًا، وراجع [ملاحظات الإصدارات](https://github.com/vibress/vibress/releases) قبل التثبيت. مرشح التوزيع الحالي ليس إصدارًا إنتاجيًا معتمدًا؛ اتبع [دليل الاستضافة الذاتية](https://github.com/vibress/vibress/blob/main/docs/deployment/SELF_HOSTING.md) الموافق لإصدارك.

## قبل التثبيت

جهّز خادم Linux مدعومًا وDocker وCompose v2 وتخزينًا دائمًا ونطاقًا واتصال HTTPS عبر وكيل عكسي عند الحاجة. التوزيع الموقّع المرتقب يحتاج التحقق من أدوات مثل Bash وcurl وOpenSSL وCosign وأدوات حساب البصمات وفق عقد المثبت المعتمد. التثبيت دون Node.js هدف تصميمي؛ مرشح CLI الحالي يستخدم Node.js، ولا نفترض توفر حزمة npm أو ملف تنفيذي منشور.

## بعد التثبيت

أكمل إعداد المسؤول الأول وفق الدليل الرسمي. احمِ الأسرار وملفات الإعدادات وتحقق من صحة الخدمات، واختبر النسخ الاحتياطية قبل الترقية. اتبع إرشادات الترحيل والتراجع الخاصة بإصدارك، ولا تعرض PostgreSQL أو Redis للإنترنت.

## المساعدة

- [دليل الاستضافة الذاتية](https://github.com/vibress/vibress/blob/main/docs/deployment/SELF_HOSTING.md)
- [الإصدارات](https://github.com/vibress/vibress/releases)
- [سياسة الأمان](https://github.com/vibress/vibress/blob/main/SECURITY.md)

[English](../en/getting-started.md)
