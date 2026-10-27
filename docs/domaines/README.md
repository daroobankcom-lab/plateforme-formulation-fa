# نام دامنه برای پلتفرم فرمولاسیون — فهرست پرونده‌ها

هدف: پیدا کردن نام‌های دامنهٔ بسیار مصطلح فارسی (از جنس «دیجی‌کالا»، «داروبانک»،
«فرمول‌خانه») برای وب‌سایت فروش **دوره‌های آموزش فرمولاسیون آرایشی و بهداشتی**،
همراه با مستندات رسمی وضعیت `.ir` و `.com`.

| پرونده | محتوا |
| --- | --- |
| **[RAPPORT-LOT-1-100-DOMAINES.md](RAPPORT-LOT-1-100-DOMAINES.md)** | 📌 **گزارش اصلی (فارسی)**: خلاصه، روش استعلام، ۱۵ گزینهٔ برتر، جدول ۱۰۰ دامنه، نام‌های اشغال‌شده، توصیه‌های ثبت. |
| **[telechargement/DOMAINES-SERIE-1.zip](telechargement/DOMAINES-SERIE-1.zip)** | ⬇ **بستهٔ دانلود** (۶۶ کیلوبایت): همان گزارش به صورت HTML زیبا و قابل جستجو + Markdown + اکسل XLSX + CSV + لیست ۵۶ دامنهٔ آزاد + داده‌های خام. |
| `candidats-100.json` | سری ۱: ۱۰۰ نام به همراه معنی، خانواده، نوشتار لاتین و امتیاز اولیه. |
| `resultats-verification.csv` | نتیجهٔ استعلام ۲۰۰ دامنه (۱۰۰ `.com` + ۱۰۰ `.ir`) با لینک سند، نام registrar و تاریخ ثبت — قابل باز کردن در اکسل. |
| `resultats-verification.json` | همان داده‌ها + متن خام WHOIS برای پیگیری و ممیزی. |
| `../../scripts/verifier-domaines.mjs` | اسکریپت استعلام (Node ۲۲، بدون پکیج اضافی). |
| `../../scripts/generer-rapport-domaines.py` | سازندهٔ گزارش فارسی از روی JSON نتایج. |
| `../../scripts/generer-telechargement-domaines.py` | سازندهٔ بستهٔ دانلود (HTML + XLSX + ZIP). |
| `../../.github/workflows/verifier-domaines.yml` | اجرای خودکار روی گیت‌هاب اکشنز (دسترسی کامل شبکه برای پرسیدن مستقیم از Verisign و ایرنیک). |

## اجرای دوباره

```bash
# روی سرور گیت‌هاب (پیشنهادی): هر push روی candidats-*.json یا اسکریپت، workflow را اجرا می‌کند
# یا از تب Actions → «Vérifier la disponibilité des noms de domaine» → Run workflow

# روی یک ماشین با اینترنت آزاد:
node scripts/verifier-domaines.mjs
python3 scripts/generer-rapport-domaines.py

# فقط بازسازی CSV/گزارش از روی آخرین استعلام ذخیره‌شده (بدون اینترنت):
node scripts/verifier-domaines.mjs --from-json
python3 scripts/generer-rapport-domaines.py
```

> وضعیت «آزاد» یک عکس لحظه‌ای از رجیستری است (کد ۴۰۴ در RDAP برای `.com`،
> «no entries found» در WHOIS ایرنیک برای `.ir`). پیش از خرید دوباره استعلام کنید و
> حتماً علامت تجاری (طبقات ۳ و ۴۱) را هم بررسی کنید.
