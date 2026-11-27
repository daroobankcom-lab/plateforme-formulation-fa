# گزارش ممیزی نهایی — ULTIMATE MASTER AUDIT

**پروژه:** daroobankcom-lab/plateforme-formulation-fa — «کتابخانهٔ فرمولاسیون زیبولوژی» (Zibology)
**شاخهٔ ممیزی:** `arena/3301cd8a` (پایه: `main` در `9ddc75b` — ۱۰۲ ماده / ۵۰ فرمول / ۲۴۶ صفحه)
**تاریخ:** ۱۲ نوامبر ۲۰۲۶ (نشست ۱۲)
**روش:** ممیزی استاتیک کامل کد (خواندن ۱۰۰٪ فایل‌های `lib/`، هر ۱۷ مسیر `app/api/`، اکشن‌های سرور، `docker/`، اسکریپت‌های عملیاتی) + رفع امنِ خودکار روی شاخهٔ ممیزی + راستی‌آزمایی با کامپایل و تست‌های موجود.
**محدودیت صادقانه:** sandbox فاقد PostgreSQL/Docker زنده است؛ هر نتیجه‌ای که دیتابیس زنده لازم داشت، اجرا نشده و **ادعا نشده** — فقط استدلال استاتیک + ابزار جدید `test:schema`. ادعای «تست موفق» بدون اجرا در این گزارش وجود ندارد.

---

## ۱) خلاصهٔ اجرایی

کدبیس در مجموع **بالاتر از حد انتظارِ یک پروژهٔ تک‌فروشنده/تیم کوچک** ایمن است: کوکی‌های امضاشده HMAC، scrypt + timing-safe، `FOR UPDATE` روی مسیرهای پولی، ایندکس یکتای جزئی برای idempotency خرید، OTP-gate روی همهٔ دانلودها، فایل‌های فروشی خارج از `public/`، و پنل مدیریت با دو کلید نرخ‌درخواست و عدم افشای وجود مسیر.

۱۲ اصلاح امن بدون تغییر قاعدهٔ کسب‌وکار اعمال شد (جدول زیر). سه یافتهٔ ساختاری که تغییرشان **تصمیم معماری/کسب‌وکاری** می‌خواهد، فقط مستند شد (A11-A13).

**دادهٔ کلیدی معماری که ممیزی کشف کرد:** `docker/entrypoint.sh` فقط seed-copy می‌کند و `exec node server.js` — یعنی **تنها DDL ران‌تایمِ production همان `lib/db.ts` است**؛ اسکریپت‌های migrer/charger ابزار دستی‌اند. نتیجه: هر drift بین این سه فایل، مستقیماً دیتابیس production را آسیب‌پذیر/ناهمگن می‌کند — ریشهٔ دو یافتهٔ جدی (A2 و A3) همین بود و برای همیشه قفل شد با تست رگرسیون جدید `npm run test:schema`.

---

## ۲) جدول یافته‌ها

| ID | شدت | فایل | مشکل | ریشه | رفع | راستی‌آزمایی |
|----|------|------|-------|------|-----|---------------|
| A1 | بالا | `lib/otp.ts` | **TOCTOU در `demanderCode`**: بررسی سقف ۲ ارسال/۳ دقیقه و فاصلهٔ ۹۰ ثانیه‌ای جدا از درج انجام می‌شد؛ دو درخواست هم‌زمان هر دو سقف را رد می‌کردند → ۲ پیامک + دور زدن سقف هزینه | جداسازی «خواندن-بررسی» از «نوشتن» بدون تراکنش/قفل | **F5:** کل چرخه (بررسی سقف + فاصله + درج `otp_codes` + ثبت `otp_envois`) داخل یک `avecTransaction` با `pg_advisory_xact_lock(hashtextextended(tel, 4242))` — سریال فقط برای «همان شماره»، نه کل سیستم. تصمیم SMS-داخل-تراکنش (تا ~۱۰s قفل، فقط برای همان شماره؛ کران‌دار با TIMEOUT_SMS) در کامنت تابع مستند شد. شکست ارسال = ROLLBACK کامل = همان رفتار قبلی «شمرده نشدنِ ارسال ناموفق» اما حالا اتمیک | `tsc --noEmit` = ۰ خطا؛ `next build` = ۲۴۶/۲۴۶ صفحه |
| A2 | متوسط | `lib/db.ts` | ایندکس `otp_codes_expire` فقط در `scripts/migrer-json-vers-pg.mjs` وجود داشت؛ دیتابیسِ راه‌اندازی‌شده توسط خود app آن را نداشت → پاک‌سازی کدهای منقضی روی Seq Scan | سه نسخهٔ DDL تکراری بدون قرارداد هم‌ترازی | **F1:** `CREATE INDEX IF NOT EXISTS otp_codes_expire ON otp_codes (expire_le)` به DDL ران‌تایم `lib/db.ts` افزوده شد | `test:schema` جدید: «migrer ⊆ db.ts» را برای همهٔ ۱۲ جدول و ۶ ایندکس قفل می‌کند ✅ |
| A3 | بالا | `lib/encyclopedie.ts` + `scripts/charger-encyclopedie.mjs` | همگام‌سازی JSON→PG دانشنامه: (الف) JSON خراب/خالی بی‌صدا «تهی» تفسیر می‌شد؛ (ب) ۵ جدول kgb_* خارج از تراکنش purge می‌شدند → پنجرهٔ جدول‌های خالی در production؛ purge فقط ۲ جدول را پوشش می‌داد | خواندن non-strict + DML جدا از تراکنش | **F2+F4:** هر دو فایل بازنویسی شدند: خواندن strict fail-fast (فایل خراب = توقف کل، نه پاک‌سازی production)؛ کل بارگذاری + purge کامل ۵ جدول محتوایی (`kgb_formulations/ingredients/categories/references/liens` با `NOT (slug = ANY($1))`) در **یک** تراکنش؛ `kgb_telechargements` (تاریخی) دست‌نخورده | `tsc`=۰؛ build ✅؛ `test:schema`: «charger ≡ db.ts» برای هر ۶ جدول kgb_* ✅ |
| A4 | متوسط | `lib/rate-limit.ts` | دانلود دانشنامه (`/api/knowledge/download`) قاعدهٔ اختصاصی نداشت → fallback عمومی ۳۰/دقیقه **بدون block**؛ ثانیه‌ای ۳۰ درخواست فایل قابل تحمل نبود | قاعدهٔ جدید `kgb-download` بعد از افزودن endpoint ثبت نشده بود (کلید ناشناخته = بی‌صدای سقوط روی پیش‌فرض سهل‌گیرانه‌تر — ردهٔ باگ «قاعدهٔ شبح») | **F3:** قاعدهٔ `"kgb-download": 30 درخواست / ۱۰ دقیقه + block ۱۰ دقیقه` | `test:schema` بخش ۳: هر کلید `tentative("…")` در کد باید در `REGLES` باشد — ۱۱/۱۱ ✅ |
| A5 | متوسط | `app/api/progress/route.ts` | POST بدون `appliquerLimiteGlobale` و `req.json()` مستقیم بدون سقف ۶۴KB — تنها route کل API که از الگوی دفاعی عمومی خارج بود | افزودن route بدون کپی الگوی مشترک | **F7:** limite global + `lireCorpsJson` (سقف ۶۴KB) — رفتار کاربر تغییر نکرد | build ✅ |
| A6 | کم | `app/api/checkout/route.ts` | استثنای `creerOrder`/`enregistrerAchat` → صفحهٔ خطای HTML پیش‌فرض Next با جزئیات داخلی، ناسازگار با قرارداد JSON بقیهٔ API | نبود try/catch روی مسیر DB | **F6:** try/catch → JSON همگن ۵۰۰ + لاگ سرور؛ سفارش اتمیک می‌ماند (خرید idempotent با ایندکس جزئی) | build ✅ |
| A7 | کم | `app/api/free/download/[slug]/route.ts` | دانلود رایگان از limite global عبور می‌کرد (فقط قاعدهٔ per-tel داشت) | ناهماهنگی الگو | **F9:** `appliquerLimiteGlobale` افزوده شد | build ✅ |
| A8 | کم | `app/contact/actions.ts` + `lib/contact-info.ts` | doc-drift: کامنت‌ها می‌گفتند پیام در `data/messages.json` ذخیره می‌شود، در حالی که `lib/messages.ts` از ۲۰۲۶-۱۱ در PostgreSQL (جدول `messages`) می‌نویسد — خطر گمراه‌کردن نگهدارندهٔ بعدی | مهاجرت JSON→PG بدون به‌روزرسانی کامنت‌های مجاور | **F8:** هر دو کامنت اصلاح شد (رفتار کد از قبل درست بود) | مرور diff |
| A9 | کم | `lib/auth.ts` | کش in-memory ابطال توکن (`jetons_revoques`) هرگز تمیز نمی‌شد → رشد بی‌کران بین ری‌استارت‌ها | هیدرات بدون دورهٔ عمر | **F10:** balayage دوره‌ای (هر ۱۰ دقیقه) حذف ورودی‌های منقضی | `test:auth` ۴۲/۴۲ ✅ |
| A10 | کم | `lib/users.ts` + `lib/purchase.ts` | شناسه‌های `usr_`/`ach_` با `Date.now + Math.random` — در پنجرهٔ زمانی قابل پیش‌بینی | id غیررمزنگارانه | **F11:** `crypto.randomBytes(9).toString("hex")` (پیشوند و طول حفظ شد؛ ستون jsonb doc نیازی به تغییر اسکیما ندارد) | `tsc`=۰؛ build ✅ |
| A11 | متوسط | `lib/payment.ts` (callback) | در حالت demo، `verifierPaiement` به پارامتر query (success=1) اعتماد می‌کند — کنترل کامل مرورگر | طرح نمایشی | **مستند، رفع نشد**: این مسیر خودِ «پرداخت نمایشی» است (فروش واقعی روی checkout + `marquerPaye` idempotent است). حذف/تغییر آن **تغییر قاعدهٔ پرداخت** است → طبق قید ممیزی، نیازمند تصمیم شماست | — |
| A12 | متوسط | `lib/rate-limit.ts` | نرخ‌سنج in-memory per-process: در استقرار multi-instance (چند pod/کانتینر) سقف‌ها تقسیم می‌شوند | معماری فعلی تک-فرایندی Docker است | **مستند**: تک-کانتینر فعلی صحیح رفتار می‌کند؛ هنگام مقیاس افقی → Redis/سهمیهٔ اشتراکی. افزودن آن بدون نیاز واقعی، پیچیدگی عملیاتی می‌آورد | — |
| A13 | کم | `next.config.ts` | CSP با `unsafe-inline` (مستند در خود فایل) | Next بدون middleware نمی‌تواند nonce پایدار تزریق کند | **مستند**: افزودن middleware + nonce به‌روزرسانی کل پشتهٔ کامپوننت‌هاست؛ به‌عنوان بک‌لاگ معماری ثبت شد | — |

**یافتهٔ فرعی مثبت:** مسیر `app/api/knowledge/download` به‌درستی OTP-gate + قاعدهٔ per-tel دارد؛ فایل‌های فروشی خارج `public/` هستند و `covers` دو لایه containment دارد — عمق دفاع این بخش نمونه است.

---

## ۳) راستی‌آزمایی اجراشده (بدون ادعای DB زنده)

| بررسی | نتیجه |
|---|---|
| `npx tsc --noEmit` | **۰ خطا** (پس از اصلاح امضای `lireEnvois/enregistrerEnvoi` و `export type { PoolClient }`) |
| `npm run build` | **موفق — ۲۴۶/۲۴۶ صفحه** (۲۰ SSG + مسیرهای داینامیک) |
| `npm run test:auth` | **۴۲/۴۲ ✅** |
| `npm run test:modale` | **۳۰/۳۰ ✅** |
| `npm run test:schema` (جدید) | **✅** — سه قرارداد: migrer⊆db.ts (۱۲ جدول/۶ ایندکس)، charger≡db.ts (۶ جدول kgb_*)، هر `tentative()` در REGLES (۱۱ کلید) |
| `npm run test:security` | **اجرا نشد** — نیازمند `DATABASE_URL` زنده؛ در sandbox بدون DB قابل اجرا نیست. ادعای موفقیت نمی‌شود. |
| `npm run test:otp-prod` | گارد خودش درست کار کرد و اعلام کرد `DATABASE_URL` لازم است ✅ (خودِ این گارد یک یافتهٔ مثبت است) |
| `npm run test:sms` | ابزار عملیاتی با آرگومان — نیازمند اعتبار پنل ملی‌پیامک؛ اجرا نشد |

## ۴) ابزار جدید ماندگار

- **`scripts/audit-schema-consistency.mjs`** (`npm run test:schema`) — تست رگرسیون بدون DB که drift سه‌گانهٔ DDL و «قواعدهٔ شبح» rate-limit را برای همیشه قفل می‌کند. این ابزار دقیقاً همان کلاس باگ A2 و A4 را در CI/پیش از انتشار آینده متوقف می‌کند.

## ۵) فهرست فایل‌های تغییر‌یافته

```
lib/db.ts                    F1  ایندکس otp_codes_expire + export type PoolClient
lib/otp.ts                   F5  تراکنش + advisory-lock per-phone در demanderCode
lib/rate-limit.ts            F3  قاعدهٔ kgb-download
lib/encyclopedie.ts          F2+F4  بارگذاری اتمیک + purge کامل + strict read
scripts/charger-encyclopedie.mjs  F2+F4  آینهٔ همان قرارداد
app/api/checkout/route.ts    F6  try/catch + JSON همگن
app/api/progress/route.ts    F7  limite global + body ۶۴KB
app/api/free/download/[slug]/route.ts  F9  limite global
app/contact/actions.ts       F8  doc-drift پیام‌ها
lib/contact-info.ts          F8  doc-drift پیام‌ها
lib/auth.ts                  F10 پاک‌سازی دوره‌ای کش ابطال
lib/users.ts                 F11 id رمزنگارانه
lib/purchase.ts              F11 id رمزنگارانه
scripts/audit-schema-consistency.mjs  ابزار جدید test:schema
package.json                 اسکریپت test:schema
```

## ۶) توصیه‌های باقی‌مانده (اولویت‌دار)

1. **A11 (پرداخت demo):** تصمیم بگیرید مسیر callback demo حذف/علامت‌گذاری صریح شود یا فعلاً بماند — پیشنهاد: ماندن با پرچم محیطی صریح، تا لحظهٔ اتصال درگاه واقعی.
2. اجرای `test:security` و `test:otp-prod` روی محیطی با PostgreSQL زنده (خارج این sandbox) برای تأیید رفتار تراکنشی F5 زیر بار هم‌زمان.
3. در نخستین استقرار این شاخه: `docker compose up` → لاگ‌های اولین بارگذاری دانشنامه (F2+F4) را ببینید؛ سپس `EXPLAIN ANALYZE DELETE FROM otp_codes WHERE expire_le <= now()` برای تأیید Index Scan (A2).
4. هنگام مقیاس افقی: انتقال نرخ‌سنج به سهمیهٔ اشتراکی (A12) و nonce-based CSP با middleware (A13).

---

*این گزارش روی شاخهٔ `arena/3301cd8a` تولید و همراه همان شاخه ارائه می‌شود. هیچ عملیات مخربی (drop/delete/truncate) اجرا نشد؛ هیچ cred واقعی افشا نشد؛ هیچ تغییر business rule بدون تأیید اعمال نشد.*
