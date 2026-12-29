JXE GLORY - نسخة بداية للنشر

المحتويات:
- templates/admin.html: لوحة المدير الأصلية.
- templates/dashboard.html: لوحة المستخدم الأصلية.
- templates/login.html: صفحة الدخول الأصلية.
- templates/index.html: صفحة التحكم والفهرسة الأصلية.
- app.py: خادم Flask بسيط لعرض الصفحات.
- requirements.txt: مكتبات التشغيل.

تشغيل محلي:
1) ثبّت Python.
2) نفّذ: pip install -r requirements.txt
3) عيّن متغير SECRET_KEY عشوائياً، و ADMIN_PASSWORD عند تجهيز حماية المدير.
4) شغّل: python app.py
5) افتح /login أو /dashboard أو /admin.

النشر:
- أمر البناء: pip install -r requirements.txt
- أمر التشغيل: gunicorn app:app
- أضف SECRET_KEY و ADMIN_PASSWORD في متغيرات البيئة لدى الاستضافة.

تنبيه مهم:
هذه نسخة بداية لعرض ملفات الواجهات فقط. تشغيل بوت Free Fire وربط UID/Token
والتعرف على Guild ID غير مفعّل؛ يحتاج واجهة API موثقة ومصرحاً بها وكود محرك
بوت مستقل. لا تدخل guest_password أو Token في هذه النسخة، ولا تضع الأسرار
داخل ملفات HTML أو ترسلها في المحادثة. كما أن صفحة /admin تحتاج استكمال
مصادقة خادمية قبل نشرها للعامة.
