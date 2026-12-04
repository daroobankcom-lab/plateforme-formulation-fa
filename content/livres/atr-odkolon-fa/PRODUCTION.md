# بازتولید ویرایش فارسی عطر و ادکلن

ترتیب ۲۰ بخش در `meta.json`، منبع متن در `chapitres/` و دادهٔ وزنی شش طرح در `donnees/atelier.json` است. تصاویر شبیه‌سازی‌شده در `images/photos/` و تصویر پایهٔ جلد در `images/couverture/nature-morte.jpg` نگهداری می‌شوند. این داده‌ها گزارش تولید یا آزمون واقعی نیستند.

از ریشهٔ مخزن با وابستگی‌های Node پروژه، Chromium و کتابخانه‌های سیستم آن، فونت‌های مخزن و Python دارای PyMuPDF اجرا کنید:

```sh
python scripts/construire-atelier-atr-odkolon-fa.py
python scripts/generer-figures-atr-odkolon-fa.py
node scripts/generer-couverture-atr-odkolon-fa.mjs
node scripts/generer-livre-atr-odkolon-fa.mjs
python scripts/verifier-atr-odkolon-fa.py
```

سازنده فقط همین جلد را صفحه‌بندی می‌کند. پس از تغییر متن، در صورت تغییر تعداد صفحات یا عناوین، پیش از اجرای بررسی نهایی تنها مدخل همین کتاب و آمار فراداده را به‌روز کنید. `livre.html` فونت، تصاویر و دادهٔ قابل دریافت را در خود دارد. گزارش‌های ساخت و کنترل عددی در `rapports/2026-12-03-{build,qa}-atr-odkolon-fa.json` قرار دارند. در خروجی تحویلی، ۵۶ صفحه، فهرست و پیوندها، جای جدول‌ها و شکل‌ها بررسی شد. کنترل مستقل، جرم همهٔ سطرهای کارگاه و سهم آب و اتانول را با محاسبات کسری بازسنجی می‌کند؛ این کنترل دربارهٔ ایمنی یا پایداری محصول داوری نمی‌کند.
