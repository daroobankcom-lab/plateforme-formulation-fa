# معماری «دانشنامۀ تخصصی زیبولوژی» — سند فنی

> نسخهٔ ۱ · 2026-11-12 · شاخهٔ کاری : `arena/555d0dbf-plateforme-formulation-fa`

## ۱. هدف و جایگاه

سومین ستون محتوایی سایت زیبولوژی، در کنار آموزش (دوره‌ها) و کتاب (PDFهای فروشی) :
یک **مرجع علمی رایگان عمق‌دار** با دو کتابخانۀ به‌هم‌پیوسته :

- **کتابخانۀ فرمولاسیون** — `/knowledge-base/formulations/[categorie]/[slug]`
  صفحات ≥۲۵۰۰ کلمه : فاز‌بندی با درصد، رویۀ ساخت، کنترل کیفیت، مراجع مقرراتی.
- **دایرة‌المعارف مواد اولیه** — `/knowledge-base/ingredients/[slug]`
  صفحات ~۲۰۰۰ کلمه : INCI/CAS/EC/ساختار، متن علمی، بلوک‌های مستقل CIR/EWG.

پیوند متقابل : هر مادۀ فاز هر فرمول به صفحهٔ علمی خود لینک می‌شود و هر صفحهٔ ماده،
فرمول‌های حاوی آن را نمایش می‌دهد. دوره‌های مرتبط فقط از کاتالوگ واقعی
(`data/courses.json`) و پس از اعتبارسنجی slug می‌آیند.

## ۲. منبع حقیقت و لایه‌ها (الگوی کتاب‌ها و دوره‌ها)

```
data/encyclopedie/  ← منبع حقیقت در Git (۳ فایل JSON)
├── categories-formulations.json   ۶ دسته + زیرمجموعه‌ها
├── categories-ingredients.json    ۹ دسته
├── formulations.json              فرمول‌های منتشرشده (۲ فرمول مرجع ضدآفتاب)
└── ingredients.json               مواد اولیۀ منتشرشده (۶ ماده)

lib/encyclopedie.ts   ← نوع‌ها + خواننده‌ها + جست‌وجو + اعتبارسنجی دوره‌ها
                        + بارگذار idempotent به PostgreSQL + آمار دانلود
lib/db.ts             ← DDL جداول kgb_* (idempotent IF NOT EXISTS)

PostgreSQL (kgb_*)    ← فقط نقشه/لینک/آمار — رندر صفحات به DB وابسته نیست
```

- رندر صفحات **SSG** است (generateStaticParams از JSON) — build بدون `DATABASE_URL` موفق است.
- اسکریپت `scripts/charger-encyclopedie.mjs` بعد از هر تغییر JSON اجرا می‌شود
  (درون کانتینر web) و جداول kgb_* را آینۀ منبع می‌کند (idempotent + پاک‌سازی یتیم‌ها).
  اسکریپت خودکفاست (fs + pg — الگوی migrer-json-vers-pg.mjs) و در ایمیج production
  کپی می‌شود (Dockerfile)؛ SQL آن آینۀ lib/encyclopedie.ts است و باید با هم به‌روز شوند.

### جداول

| جدول | نقش |
|------|-----|
| `kgb_categories` | دسته‌ها/زیردسته‌ها (slug والد-فرزند) |
| `kgb_formulations` | فرمول‌ها (slug، دسته، publie، doc JSONB) |
| `kgb_ingredients` | مواد (slug، INCI، CAS + یکیک جزئی INCI/CAS) |
| `kgb_formulation_ingredients` | پیوند ماده↔فرمول (PK مشترک، درصد، فاز، نقش) |
| `kgb_references` | مراجع هر موجودیت |
| `kgb_telechargements` | آمار دانلود PDF (type، slug، تلفن، زمان) |

## ۳. دروازۀ PDF (OTP بدون ساخت سیستم جدید)

- همان زیرساخت OTP عمومی سایت به‌کار می‌رود : `/api/otp/send` → `/api/otp/verify`
  با `but="download"` → کوکی کوتاه‌مدت `otp_dl`.
- `PorteTelechargement` فقط یک prop اختیاری `chemin` گرفت (پیش‌فرض = رفتار قبلی،
  بدون تغییر برای منابع رایگان موجود).
- مسیر جدید : `GET /api/knowledge/download/[slug]` با قالب slug `formulation:<slug>` /
  `ingredient:<slug>` :
  1. کوکی otp_dl الزامی (۴۰۳ بدون آن) ; 2. rate-limit per-phone ;
  3. اعتبارسنجی نوع+slug+publie ; 4. فایل از `content/encyclopedie/<type>/<slug>.pdf`
  (هرگز عمومی) ; 5. ثبت در `kgb_telechargements` (best-effort — هرگز دانلود را نمی‌شکند).
- تولید PDF : `scripts/generer-pdf-encyclopedie.mjs` (puppeteer + HTML RTL خودکفا؛
  اجرا روی سرور — در sandbox مرورگر headless نیست).

## ۴. قواعد تحریر (پایدار برای صدها صفحهٔ آتی)

1. **امتیاز EWG** فقط با منبع+تاریخ راستی‌آزمایی ; در نبود، صریحاً «بدون امتیاز».
2. **نتیجه‌گیری CIR** متن‌به‌متن (انگلیسی)، با URL و تاریخ، در بلوک مستقل — هرگز با تفسیر ترکیب نمی‌شود.
3. مواد بدون نتیجه‌گیری CIR (آووبنزون، اکتوکرایلن، TiO2) : وضعیت «بررسی‌نشده» +
   ارجاع به مرجع معتبر جایگزین (SCCS/TGA/FDA).
4. خطر ذاتی ≠ ریسک مواجهه — تفکیک صریح در متن.
5. coursLies فقط با slug از `data/courses.json` (فیلتر `validerCoursLies`).
6. `revision.statut`: brouillon | revu — نمایش شفاف روی صفحه.

## ۵. سئو

- Sitemap : هاب + ۲ ورودی + ۶ دسته + فرمول‌ها + مواد (تاریخ از `revision.derniereRevision`).
- JSON-LD : BreadcrumbList همهٔ صفحات ; TechArticle + ChemicalSubstance (ماده) ;
  CollectionPage (دسته‌ها) ; WebSite (هاب).
- لینک ورودی : منوی هدر («دانشنامه») + ستون «منابع» فوتر.
- متادیتای هر صفحه از `seo.title/description` منبع JSON.

## ۶. افزودن محتوای جدید (چک‌لیست فرمول جدید)

1. فرمول به `formulations.json` اضافه شود (نقشهٔ `FormulationKgb`) ;
   slug موادِ فازها باید در `ingredients.json` موجود یا آتی باشد.
2. `npm run typecheck` + build (SSG خودکار صفحهٔ جدید).
3. اجرای `scripts/charger-encyclopedie.mjs` روی سرور.
4. تولید PDF : `node scripts/generer-pdf-encyclopedie.mjs formulation:<slug>`.
5. sitemap/JSON-LD خودکار به‌روز می‌شود — هیچ کدنویسی لازم نیست.

## ۷. کارهای باز (ترتیب پیشنهادی)

- تولید فایل‌های PDF روی سرور (puppeteer) — اسکریپت آماده است.
- ساختارهای مولکولی SVG : **فقط پس از اعتبارسنجی انسانی** هر ساختار (قاعدهٔ پروژه) ;
  تا آن زمان هیچ SVG ساختاری منتشر نمی‌شود.
- گسترش محتوا : فرمول‌های دسته‌های دیگر (cleansing، moisturizers، …) و مواد بیشتر
  با همین الگو — رندر و DB بدون تغییر کد مقیاس می‌خورند.

## ۸. گزارش پنل مدیریت ( `/admin/encyclopedie` )

- هم‌گامی دیتابیس با منبع JSON (شمارش kgb_* در برابر فایل‌ها + دستور بارگذاری).
- آمار دانلودهای PDF پشت OTP : کل، تفکیک فرمول/ماده، پرتکرارترین صفحات،
  ۵۰ دانلود اخیر (شماره، صفحه، زمان) — از `kgb_telechargements`.
- فقط خواندنی؛ اگر دیتابیس در دسترس نباشد با پیام روشن degrade می‌کند.
