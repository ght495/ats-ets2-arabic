# التعريب الاحترافي الكامل + التوجيه الصوتي العربي لـ ETS2 و ATS (v1.3.0)
# Full Professional Arabic Localization + Arabic MSA Voice Navigation for ETS2 & ATS (v1.3.0)

## لقطات من اللعبة | Screenshots

### ETS2
![ETS2 القائمة الرئيسية](docs/screenshots/ets2-main-menu.jpg)

![ETS2 العمل السريع](docs/screenshots/ets2-quick-jobs.jpg)

![ETS2 إعدادات الرسوميات](docs/screenshots/ets2-graphics-settings.jpg)

![ETS2 القيادة](docs/screenshots/ets2-driving.jpg)

### ATS
![ATS القائمة الرئيسية](docs/screenshots/ats-main-menu.jpg)

![ATS سوق البضائع](docs/screenshots/ats-cargo-market.jpg)

![ATS إعدادات الرسوميات](docs/screenshots/ats-graphics-settings.jpg)

![ATS شاحنات الشركة](docs/screenshots/ats-company-trucks.jpg)

---

## المميزات الرئيسية / Key Features

- **تعريب احترافي غير حرفي 100%** لمصطلحات الشاحنات، القوائم، الوظائف، الشحنات، الإعدادات، الأكاديمية، ألبوم الصور، شاشات التحميل، الإكسسوارات، الطلاءات، الأعلام، والرسائل البريدية:
  - **ETS2 (1.62.3.3s)**: **12,992 مفتاحاً** + **26 رسالة بريدية** (يدعم `en_gb` و `en_us`).
  - **ATS (1.62.3.2s)**: **12,200 مفتاحاً** + **26 رسالة بريدية** (`en_us`).
- **خط عربي SDF عالي الدقة** مع تشكيل تلقائي للحروف وعكس RTL والتفاف ذكي للأسطر (`<br>`) بدون مربعات أو تداخل.
- **توجيه صوتي عربي فصيح (FMOD 2.03)** بصوتين (ذكر: حامد / أنثى: زارية — 38 حدثاً ملاحياً لكل صوت).
- **إضافة `ar_override.dll` الشاملة** (SCS Telemetry Plugin) تعمل تلقائياً على **ETS2 و ATS** معاً وتتحمل التحديثات الفرعية بدون تعديل ملفات اللعبة الأصلية.
- **ملفات `.scs` مقفلة** (Central Directory Lock) لحماية التعريب من التفكيك والتعديل غير المصرح به مع عملها بكفاءة تامة داخل محرك Prism3D.

---

## طريقة التثبيت / Installation Guide

### 1) التثبيت الكامل (تعريب القوائم + التوجيه الصوتي)

#### للعبة Euro Truck Simulator 2 (ETS2):
1. انسخ ملف `ETS2/ETS2_Arabic_Full_v1.3.0.scs` إلى:
   ```text
   Documents\Euro Truck Simulator 2\mod\
   ```
2. انسخ ملف `Plugin_Required_For_Text/ar_override.dll` إلى مجلد إضافات اللعبة (أنشئ مجلد `plugins` إن لم يكن موجوداً):
   ```text
   <Steam>\steamapps\common\Euro Truck Simulator 2\bin\win_x64\plugins\ar_override.dll
   ```
3. تأكد أن لغة اللعبة هي **English (US)** أو **English (UK)**.
4. شغّل اللعبة عبر `ETS2/ETS2_Arabic_Launcher.bat` (أو بخيار التشغيل `-force_mods` حتى يتم تحميل الخط العربي SDF قبل قائمة الملفات الشخصية).
   - عند أول تشغيل، إن ظهرت رسالة تفعيل إضافة SDK اضغط **موافق (OK)**.
5. لتفعيل التوجيه الصوتي العربي: اذهب إلى **الإعدادات ← الصوت ← التوجيه الصوتي** واختر **العربية (ذكر)** أو **العربية (أنثى)**.

#### للعبة American Truck Simulator (ATS):
1. انسخ ملف `ATS/ATS_Arabic_Full_v1.3.0.scs` إلى:
   ```text
   Documents\American Truck Simulator\mod\
   ```
2. انسخ ملف `Plugin_Required_For_Text/ar_override.dll` إلى:
   ```text
   <Steam>\steamapps\common\American Truck Simulator\bin\win_x64\plugins\ar_override.dll
   ```
3. تأكد أن لغة اللعبة هي **English (US)**، وشغّل اللعبة عبر `ATS/ATS_Arabic_Launcher.bat` (أو بخيار التشغيل `-force_mods`).

---

### 2) التوجيه الصوتي العربي فقط (بدون تعريب القوائم)
- انسخ `ETS2_Arabic_Voice_Nav_Only_v1.0.0.scs` أو `ATS_Arabic_Voice_Nav_Only_v1.0.0.scs` إلى مجلد `mod\` وفعّله من **Mod Manager** مباشرة.
- **لا يحتاج** إلى `ar_override.dll` و **لا يحتاج** إلى `-force_mods`.

---

## ملاحظة تقنية هامة حول `-force_mods` و `ar_override.dll`
- محرك Prism3D في تحديثات 1.62 يضع ملف `locale.scs` داخل `core pool` ويمنع `local_module` من استبدال المفاتيح الإنجليزية الأصلية.
- إضافة `ar_override.dll` (15 KB فقط) تقوم بتعطيل هذا القيد في الذاكرة مؤقتاً أثناء التشغيل وتعيده لوضعه الأصلي عند إغلاق اللعبة، دون أي تعديل على ملفات اللعبة الأصلية.
- خيار `-force_mods` ضروري ليحمّل المحرك الخط العربي SDF (`font/normal.font`) من اللحظة الأولى لتشغيل اللعبة.
