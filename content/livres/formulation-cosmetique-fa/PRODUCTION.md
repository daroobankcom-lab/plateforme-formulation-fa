# ویرایش ۳ دسامبر ۲۰۲۶ — ساخت و بازبینی

متن مرجع ۳۲ بخش در `chapitres/` و ترتیب آن در `meta.json` است. برگهٔ عددی دو مقیاس در فصل ۲۵ قرار دارد. تصویر خام جلد `images/couverture/couverture-option.jpg` است. تصاویر آموزشی مستند یک آزمون واقعی نیستند. PDF مادر نشان ثابت نام نویسنده دارد، نه شناسهٔ شخصی خریدار. کنترل دسترسی خرید از طریق مسیر دانلود موجود پلتفرم صورت می‌گیرد؛ این ساخت تغییری در سامانهٔ فروش نمی‌دهد.

از ریشهٔ مخزن با Python دارای PyMuPDF، Node دارای `marked`، `jsdom`، `puppeteer-core` و `@sparticuz/chromium`، کتابخانه‌های سیستم Chromium و فونت‌های مخزن:

```sh
python scripts/generer-figures-formulation-cosmetique-fa.py
node scripts/generer-couverture-formulation-cosmetique-fa.mjs
node scripts/generer-livre-formulation-cosmetique-fa.mjs
python scripts/verifier-formulation-cosmetique-fa.py
```

سازنده شماره‌های فهرست را پس از صفحه‌بندی واقعی تعیین می‌کند و فقط فایل‌های همین کتاب را می‌نویسد. پس از تغییر شمار صفحات یا عنوان فصل، فراداده و همان مدخل کاتالوگ را پیش از اجرای کنترل مستقل هماهنگ کنید. HTML به شبکه برای نمایش متن، شکل‌ها و فونت نیاز ندارد؛ پیوندهای منابع خارجی برای مطالعهٔ بیشترند.

کنترل نهایی: ۸۵ صفحه بازبینی تصویری، ۳۳ نشانک، ۶۱ پیوند، ۱۱ تصویر با شرح و ۱۰ شناسهٔ مرجع. محاسبات برگهٔ دو مقیاس و پاسخ‌های عددی منتخب جدا از متن تولیدی کنترل شده‌اند. گزارش‌ها و هش فایل‌های تحویلی در `rapports/2026-12-03-build-formulation-cosmetique-fa.json` و `rapports/2026-12-03-qa-formulation-cosmetique-fa.json` هستند.
