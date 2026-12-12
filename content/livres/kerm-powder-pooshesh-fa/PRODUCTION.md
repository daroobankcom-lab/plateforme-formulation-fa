# ساخت و کنترل ویرایش ۳ دسامبر ۲۰۲۶

ترتیب متن در `meta.json`، فصل‌ها در `chapitres/`، دادهٔ مرجع خمیر و پنج طرح در `donnees/atelier.json` و تصویر پایهٔ جلد در `images/couverture/studio-source.jpg` است. عددهای کارگاه فرضی‌اند؛ نمودار بار رنگ، جرم چهار CI را نشان می‌دهد، نه نتیجهٔ آزمون پوشش. HTML فونت و تصویر را تعبیه می‌کند و دادهٔ کارگاه از انتهای فصل ۱۲ در همان فایل قابل دریافت است.

از ریشهٔ مخزن با Python دارای PyMuPDF، وابستگی‌های تولید Node (`marked`، `jsdom`، `puppeteer-core` و `@sparticuz/chromium`)، فونت‌های مخزن و کتابخانه‌های سیستمی Chromium اجرا کنید:

```sh
python scripts/construire-atelier-kerm-powder-pooshesh-fa.py
python scripts/generer-figures-kerm-powder-pooshesh-fa.py
node scripts/generer-couverture-kerm-powder-pooshesh-fa.mjs
node scripts/generer-livre-kerm-powder-pooshesh-fa.mjs
python scripts/verifier-kerm-powder-pooshesh-fa.py
```

پس از تغییر داده‌ها شکل مقایسه و مثال‌های متنی را نیز بازبینی کنید. پس از تغییر عنوان یا صفحه‌بندی، تنها مدخل همین کتاب و آمار فراداده را پیش از کنترل نهایی هماهنگ کنید. در ویرایش تحویلی همهٔ ۴۵ صفحه به‌صورت تصویری مرور شد. کنترل مستقل جدول‌های چاپی، ترکیب خمیر، جرم کل و رنگدانه، تصویرهای تعبیه‌شده، مقصد فهرست و نشانک‌ها، شمارهٔ صفحات و تطابق کاتالوگ را سنجید. خروجی‌ها و هش فایل‌ها در `rapports/2026-12-03-build-kerm-powder-pooshesh-fa.json` و `rapports/2026-12-03-qa-kerm-powder-pooshesh-fa.json` ثبت شده‌اند.
