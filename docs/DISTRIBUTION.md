# انتشار چندکاناله فارسی با OmniRoute

این قابلیت در مسیر `/admin/distribution` قرار دارد و ۲۴ مقصد را پوشش می‌دهد. مقالهٔ فارسی سایت همیشه منبع اصلی و عمومی است؛ نسخه‌های خارجی خلاصه‌های بومی هر پلتفرم‌اند و لینک اصل را نگه می‌دارند.

## آنچه پیاده‌سازی شده است

- ایجاد و ویرایش مقالهٔ اصلی از پنل مدیریت؛
- تولید جداگانهٔ نسخهٔ فارسی هر مقصد فقط از طریق OmniRoute؛
- بازبینی، ویرایش و تأیید انسانی اجباری؛
- انتشار API برای Telegram، HubSpot، WordPress، LinkedIn، Mastodon، Bluesky، DEV، Discord و Slack؛
- گردش‌کار کپی/انتشار/ثبت URL برای ۱۵ مقصد دیگر از جمله Quora، Medium، Virgool، Substack، Instagram و Reddit؛
- ذخیرهٔ وضعیت، شناسه و URL خارجی، خطا، و زمان تأیید/انتشار در `data/distribution.json`؛
- جلوگیری از انتشار API تا پیش‌نویس تأیید نشده باشد؛
- URL منبع و اثرانگشت بازبینی مقاله برای جلوگیری از اختلاط نسخه‌ها.

## راه‌اندازی روی Windows / PowerShell

### ۱. اجرای OmniRoute خودمیزبان و ثابت‌شده روی نسخه

```powershell
cd C:\dev
git clone https://github.com/diegosouzapw/OmniRoute.git plateforme-formulation-fa-omniroute
cd C:\dev\plateforme-formulation-fa-omniroute
git checkout 2591176f2d6a91b6049d2abb3ce6a323fd6b0497
Copy-Item .env.selfhost.example .env
notepad .env
```

در فایل `C:\dev\plateforme-formulation-fa-omniroute\.env` دست‌کم این موارد را تنظیم کنید:

```env
REQUIRE_API_KEY=true
INITIAL_PASSWORD=یک-رمز-قوی
OMNIROUTE_API_KEY=یک-کلید-طولانی-و-تصادفی
```

سپس:

```powershell
docker compose -f docker-compose.selfhost.yml up -d
docker compose -f docker-compose.selfhost.yml ps
```

داشبورد OmniRoute در `http://localhost:20128` باز می‌شود. در آنجا یک ارائه‌دهندهٔ مجاز و مناسب فارسی را متصل و alias پایدار `fa-editorial` را تعریف کنید. برنامه هیچ ارائه‌دهنده یا مدلی را مستقیم فراخوانی نمی‌کند.

### ۲. تنظیم سایت

```powershell
cd C:\dev\plateforme-formulation-fa
Copy-Item .env.example .env
notepad .env
```

این مقادیر الزامی‌اند:

```env
NEXT_PUBLIC_SITE_URL=https://دامنه-عمومی-شما
OMNIROUTE_BASE_URL=http://host.docker.internal:20128
OMNIROUTE_API_KEY=همان-کلید-سمت-سرور-OmniRoute
OMNIROUTE_MODEL_ALIAS=fa-editorial
```

سپس فقط کلیدهای کانال‌هایی را که واقعاً استفاده می‌کنید پر کنید. رازها هرگز در Git یا مرورگر ذخیره نمی‌شوند.

```powershell
docker compose up -d --build
docker compose logs -f web
```

### ۳. گردش‌کار روزانه

1. وارد `/admin/distribution` شوید.
2. مقالهٔ اصلی را بنویسید و منتشر کنید.
3. مقصد را انتخاب و «تولید با OmniRoute» را بزنید.
4. متن را بخوانید و در صورت نیاز ویرایش کنید.
5. «تأیید نهایی» را بزنید.
6. برای کانال API، انتشار را اجرا کنید؛ برای کانال دستی، متن را کپی و URL نتیجه را ثبت کنید.

## نکات امنیتی و عملیاتی

- تا وقتی `NEXT_PUBLIC_SITE_URL` دامنهٔ HTTPS عمومی نیست، انتشار واقعی انجام ندهید.
- Quora و Medium با مرورگر خودکار یا API خصوصی کنترل نمی‌شوند.
- WordPress و HubSpot ابتدا پیش‌نویس می‌سازند؛ انتشار نهایی را در پنل همان سرویس انجام دهید.
- برای Bluesky فقط app password، و برای WordPress فقط application password بسازید.
- از داده‌ها و به‌ویژه `data/distribution.json` نسخهٔ پشتیبان بگیرید.
- تغییر اساسی مقاله، اثرانگشت بازبینی را عوض می‌کند؛ نسخهٔ مقصد را دوباره تولید و تأیید کنید.
