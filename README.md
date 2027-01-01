# حزمة التعريب والدبلجة الصوتية العربية الكاملة لـ ATS و ETS2 (الإصدار v1.2.0)
# Complete Professional Arabic Localization & Voice Navigation for ATS & ETS2 (v1.2.0)

حزمة شاملة وموحّدة تضم **التعريب الاحترافي السياقي الكامل** (غير الحرفي)، **الخط العربي المتكامل مع تقسيم الأسطر التلقائي RTL**، **الدبلجة الصوتية العربية الفصحى للملاح GPS (صوت رجل وصوت امرأة)**، و**أدوات التشغيل الذكية لاختيار المودات** لكل من:
- **American Truck Simulator (ATS)** — 12,200 مفتاح نصي معرّب (29 ملفاً) + 26 رسالة بريد.
- **Euro Truck Simulator 2 (ETS2)** — 11,615 مفتاحاً نصياً معرّباً (18 ملفاً في `en_gb` و `en_us`) + 26 رسالة بريد.


## لقطات من اللعبة | Screenshots

![القائمة الرئيسية](docs/screenshots/ats-main-menu.jpg)

![سوق البضائع](docs/screenshots/ats-cargo-market.jpg)

![إعدادات الرسوميات](docs/screenshots/ats-graphics-settings.jpg)

![شاحنات الشركة](docs/screenshots/ats-company-trucks.jpg)

---

## هيكل الحزمة | Package Structure

```text
ATS_ETS2_Arabic_Locked_Release_v1.2.0/
├── README.md                                        # هذا الدليل الشامل
├── CHANGELOG.md                                     # سجل التعديلات والتحسينات السياقية
├── ATS/
│   │   ├── ATS_Arabic_Full_v1.2.0.scs               # المود الكامل (تعريب + خط + دبلجة صوتية)
│   │   └── ATS_Arabic_Voice_Nav_Only_v1.0.0.scs     # مود الدبلجة الصوتية فقط (رجل + امرأة)
│   │   ├── ATS_Arabic_Launcher.bat                  # مشغّل رسومي لاختيار المودات وتشغيل -force_mods
│   │   └── ATS_Arabic_Launcher.pyw
├── ETS2/
│   │   ├── ETS2_Arabic_Full_v1.2.0.scs              # المود الكامل (تعريب en_gb+en_us + خط + دبلجة صوتية)
│   │   └── ETS2_Arabic_Voice_Nav_Only_v1.0.0.scs    # مود الدبلجة الصوتية فقط (رجل + امرأة)
│   │   ├── ETS2_Arabic_Launcher.bat                 # مشغّل رسومي لاختيار المودات وتشغيل -force_mods
│   │   └── ETS2_Arabic_Launcher.pyw
```

---

## طريقة التثبيت والتشغيل | Installation & Usage

### أولاً: لـ Euro Truck Simulator 2 (ETS2)
1. انسخ ملف `ETS2/ETS2_Arabic_Full_v1.2.0.scs` إلى:
   `Documents\Euro Truck Simulator 2\mod\`
2. انسخ ملفَي `ETS2/ETS2_Arabic_Launcher.bat` و`ETS2_Arabic_Launcher.pyw` داخل مجلد المودات، ثم شغّل `ETS2_Arabic_Launcher.bat`.
3. حدّد مود التعريب وأي مودات أخرى تريد تشغيلها (سيتم عزل المودات غير المحددة مؤقتاً في `mod_disabled` دون حذفها)، ثم اضغط **تشغيل اللعبة**.
4. داخل اللعبة:
   - اجعل لغة الواجهة **English (UK)** أو **English (US)**.
   - من **إعدادات الصوت ← التوجيه الصوتي (Voice Navigation)** اختر الصوت العربي (**رجل** أو **امرأة**).

### ثانياً: لـ American Truck Simulator (ATS)
1. انسخ ملف `ATS/ATS_Arabic_Full_v1.2.0.scs` إلى:
   `Documents\American Truck Simulator\mod\`
2. شغّل `ATS/ATS_Arabic_Launcher.bat`، حدّد المودات المطلوبة، واضغط **تشغيل اللعبة**.
3. داخل اللعبة اجعل اللغة **English** واختر الصوت العربي للملاح من إعدادات الصوت.

### ملاحظة تقنية: لماذا نستخدم المشغّل (`-force_mods`)؟
يقوم محرك Prism3D بتحميل ملف الخط (`font/normal.font`) مرة واحدة فقط عند بدء تشغيل اللعبة قبل تحميل مودات الملف الشخصي، لذلك يلزم خيار `-force_mods` ليظهر الخط العربي. يقوم المشغّل المرفق بحل مشكلة تشغيل جميع المودات عبر السماح لك باختيار المودات الفعالة فقط وعزل الباقي مؤقتاً بشكل آمن.

> **تريد الدبلجة الصوتية فقط بدون تعريب النصوص؟**
> ضع ملف `*_Voice_Nav_Only_v1.0.0.scs` في مجلد `mod` وفعّله من مدير المودات العادي داخل اللعبة (لا يحتاج `-force_mods`).
