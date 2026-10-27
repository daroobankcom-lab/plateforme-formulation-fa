# سری ۱ — صد نام دامنهٔ فارسی برای «پلتفرم فرمولاسیون»

> **تاریخ استعلام:** 2026-10-27T10:26:01.932Z (UTC) · **تعداد نام‌ها:** 100 · **منابع:** RDAP رجیستری Verisign برای `.com` و WHOIS رسمی ایرنیک برای `.ir`.

این سند نتیجهٔ همان کاری است که خواستید: پیدا کردن نام‌هایی **کاملاً مصطلح در زبان فارسی** از جنس «دیجی‌کالا»، «داروبانک» و «فرمول‌خانه»؛ یعنی واژه‌های مرکّب کوتاه، خوش‌آهنگ و قابل تبدیل به برند، مخصوص سایتی که **دورهٔ آموزش فرمولاسیون آرایشی و بهداشتی** می‌فروشد.

---

## ۱. خلاصهٔ نتایج

| شاخص | تعداد |
| --- | ---: |
| کل نام‌های پیشنهادی | 100 |
| `.com` آزاد (RDAP = ۴۰۴) | 78 |
| `.ir` آزاد (WHOIS = no entries found) | 62 |
| **هر دو پسوند `.ir` و `.com` آزاد** | **56** |
| `.com` ثبت‌شده | 22 |
| `.ir` ثبت‌شده | 32 |
| `.ir` مشروط/رزرو (ایرنیک اجازهٔ ثبت نمی‌دهد) | 6 |

یعنی از ۱۰۰ نام، **56 نام** در لحظهٔ استعلام هم `.ir` و هم `.com` آن‌ها خالی است — همان شرایطی که برای یک برند ایرانی ایده‌آل است.

## ۲. روش کار و مستندات (قابل تکرار)

هیچ‌کدام از وضعیت‌ها بر اساس «حدس» یا سایت‌های واسط نیست. مستقیم از دو رجیستری رسمی پرسیده شده است:

| پسوند | منبع رسمی | معنی پاسخ |
| --- | --- | --- |
| `.com` | `https://rdap.verisign.com/com/v1/domain/<domain>` (RDAP رجیستری Verisign) | کد ۲۰۰ = ثبت‌شده (همراه نام ثبت‌کننده، تاریخ ثبت و انقضا) · کد ۴۰۴ = آزاد |
| `.ir` | `https://whois.nic.ir/WHOIS?name=<domain>` و WHOIS پورت ۴۳ سرور `whois.nic.ir` | `ERROR:101: no entries found` = آزاد · خط `domain:` = ثبت‌شده · `only available for registration under certain conditions` = رزرو/مشروط |

فرمان معادل برای چک کردن دستی یک دامنهٔ `.ir`: `whois -h whois.nic.ir formulkhane.ir`. در اجرای حاضر (زمان 2026-10-27T10:26:01.932Z) همهٔ ۱۰۰ استعلام `.ir` از طریق پورت ۴۳ همان سرور رسمی انجام شد و نمونه‌هایی از نتایج (هم آزاد و هم ثبت‌شده) با رابط وب `whois.nic.ir/WHOIS` نیز تطبیق داده شد.

ابزارها در خود مخزن هستند و هر زمان قابل اجرای دوباره‌اند:

- `docs/domaines/candidats-100.json` — فهرست ۱۰۰ نام با معنی، خانواده و امتیاز اولیه.
- `scripts/verifier-domaines.mjs` — اسکریپت استعلام (Node ۲۲، بدون وابستگی خارجی).
- `.github/workflows/verifier-domaines.yml` — اجرای خودکار روی سرورهای گیت‌هاب چون محیط توسعهٔ محلی فقط به چند هاست دسترسی دارد.
- `docs/domaines/resultats-verification.csv` — جدول کامل برای اکسل (شامل لینک سند هر دامنه).
- `docs/domaines/resultats-verification.json` — همان داده‌ها به همراه متن خام WHOIS.

**محدودیت‌ها (مهم):** «آزاد» یعنی در لحظهٔ استعلام در رجیستری وجود نداشته است؛ ممکن است تا زمان خرید تغییر کند. نتیجهٔ نهایی را هنگام خرید در سامانهٔ ثبت‌کننده چک کنید. همچنین آزاد بودن دامنه به معنی آزاد بودن **علامت تجاری** نیست.

## ۳. معیار ساختن نام‌ها

نام‌ها بر اساس الگویی ساخته شده‌اند که در برندهای موفق ایرانی جواب داده است:

1. **ترکیب دو واژهٔ آشنا** → مثل «دیجی + کالا»، «دارو + بانک»، «فرمول + خانه». پسوندهای پربازده: خانه، سرا، کده، بانک، کالا، بازار، نامه، گاه، استان، یار، ساز، آموز، پژوه.
2. **یک ریشهٔ مرتبط با کسب‌وکار** → فرمول، نسخه، دستور، کرم، پوست، زیبایی، آرایش، گیاه، عطر، دوره، مهارت، آزمایشگاه.
3. **نوشتار لاتین ساده** → بدون خط تیره و عدد، ۶ تا ۱۳ حرف، فقط حروف انگلیسی کوچک، با تلفظی که برای فارسی‌زبانان روشن باشد (`krem` به‌جای `kerm` تا با «کـَرم = حشره» اشتباه نشود؛ `poost`, `khane`, `sara`, `yar`).
4. **کوتاهی و خوش‌آهنگی** → نام‌های بلندتر از ۱۲ حرف امتیاز کمتری گرفتند.
5. **امتیاز نهایی** = کیفیت نام (۳ تا ۵) + ۲ برای `.com` آزاد + ۱ برای `.ir` آزاد + ۱ اگر هر دو آزاد باشند − ۲ برای `.com` ثبت‌شده − ۱ برای `.ir` ثبت‌شده − ۱ برای طول بالای ۱۲ حرف.

## ۴. پانزده گزینهٔ برتر (اولویت‌بندی شده)

| # | نام فارسی | دامنه | `.com` | `.ir` | امتیاز | چرا؟ |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | **فرمولخانه** | `formulkhane` | ✅ آزاد | ✅ آزاد | 9.5 | خانهٔ فرمول‌ها — فرمول + مکان |
| 2 | **فرمولسرا** | `formulsara` | ✅ آزاد | ✅ آزاد | 9.5 | سرای فرمول و آموزش — فرمول + مکان |
| 3 | **فرمولکده** | `formulkadeh` | ✅ آزاد | ✅ آزاد | 9.5 | کدهٔ فرمولاسیون — فرمول + مکان |
| 4 | **فرمولبانک** | `formulbank` | ✅ آزاد | ✅ آزاد | 9.5 | بانک فرمول‌ها — فرمول + مکان |
| 5 | **فرمولآموز** | `formulamooz` | ✅ آزاد | ✅ آزاد | 9.5 | آموزشگر فرمول — فرمول + کنشگر |
| 6 | **نسخهخانه** | `noskhekhane` | ✅ آزاد | ✅ آزاد | 9.5 | خانهٔ نسخه‌های ساخت — نسخه و دستور ساخت |
| 7 | **نسخهساز** | `noskhesaz` | ✅ آزاد | ✅ آزاد | 9.5 | سازندهٔ نسخه — نسخه و دستور ساخت |
| 8 | **دستورخانه** | `dastoorkhane` | ✅ آزاد | ✅ آزاد | 9.5 | خانهٔ دستورالعمل ساخت — نسخه و دستور ساخت |
| 9 | **کرمساز** | `kremsaz` | ✅ آزاد | ✅ آزاد | 9.5 | سازندهٔ کرم — کرم و محصول |
| 10 | **کرمخانه** | `kremkhane` | ✅ آزاد | ✅ آزاد | 9.5 | خانهٔ کرم — کرم و محصول |
| 11 | **پوستخانه** | `poostkhane` | ✅ آزاد | ✅ آزاد | 9.5 | خانهٔ پوست — پوست و زیبایی |
| 12 | **رازفرمول** | `razformul` | ✅ آزاد | ✅ آزاد | 9.5 | راز فرمول — علم، آزمایشگاه و نام‌های ساخته |
| 13 | **فنفرمول** | `fanformul` | ✅ آزاد | ✅ آزاد | 9.5 | فن فرمول — علم، آزمایشگاه و نام‌های ساخته |
| 14 | **زیباخانه** | `zibakhane` | ✅ آزاد | ✅ آزاد | 9 | خانهٔ زیبایی — پوست و زیبایی |
| 15 | **آرایشخانه** | `arayeshkhane` | ✅ آزاد | ✅ آزاد | 9 | خانهٔ آرایش — آرایش و بهداشت |

**پیشنهاد شخصی من:** اگر بخواهید دقیقاً همان حسی را داشته باشید که «داروبانک» به یک داروخانه می‌دهد، سه نام «فرمول‌خانه»، «نسخه‌خانه» و «فرمول‌بانک» بهترین تعادل را بین فارسی‌بودن، ارتباط مستقیم با فرمولاسیون و کوتاهی دارند. «فرمول‌سرا» و «فرمول‌کده» کمی شاعرانه‌تر و آموزشی‌ترند. اگر بیشتر روی **فروش دوره** می‌خواهید تکیه کنید، «دوره‌خانه»، «دوره‌بانک» و «فرمول‌آموز» گزینه‌های بعدی هستند.

### لیست سریع 56 نامی که هم `.ir` و هم `.com` آزاد دارند

برای کپی کردن در سایت ثبت دامنه:

```text
formulkhane  formulsara  formulkadeh  formulbank
formulamooz  noskhekhane  noskhesaz  dastoorkhane
kremsaz  kremkhane  poostkhane  razformul
fanformul  zibakhane  arayeshkhane  dowrehkhane
dowrehbank  formulgah  formulkala  formulnameh
formulpardaz  formulpajooh  formulsanj  formuljoo
formulnegar  formuldan  formulpishe  formulno
noformul  formulbarg  noskhedan  dastoorsaz
dastoornameh  kremsara  krembank  kremkala
kremchi  poostnameh  razkrem  tarkibkhane
tarkibsaz  arayshesara  asarehkhane  asarehbank
saboonkhane  shimikhane  formulabad  formulbin
formulgostar  formulparvar  formulmehr  kremestan
kremnameh  sakhtnameh  behdashtkhane  latifkhane
```

## ۵. جدول کامل ۱۰۰ دامنه (مرتب‌شده بر اساس اولویت)

در ستون‌های وضعیت، روی عبارت کلیک کنید تا سند رسمی همان دامنه باز شود.

| # | نام فارسی | معنی | نوشتار لاتین | طول | `.com` (سند) | `.ir` (سند) | امتیاز |
| ---: | --- | --- | --- | ---: | --- | --- | ---: |
| 1 | فرمولخانه | خانهٔ فرمول‌ها | `formulkhane` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulkhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulkhane.ir) | 9.5 |
| 2 | فرمولسرا | سرای فرمول و آموزش | `formulsara` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulsara.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulsara.ir) | 9.5 |
| 3 | فرمولکده | کدهٔ فرمولاسیون | `formulkadeh` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulkadeh.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulkadeh.ir) | 9.5 |
| 4 | فرمولبانک | بانک فرمول‌ها | `formulbank` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulbank.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulbank.ir) | 9.5 |
| 5 | فرمولآموز | آموزشگر فرمول | `formulamooz` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulamooz.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulamooz.ir) | 9.5 |
| 6 | نسخهخانه | خانهٔ نسخه‌های ساخت | `noskhekhane` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/noskhekhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=noskhekhane.ir) | 9.5 |
| 7 | نسخهساز | سازندهٔ نسخه | `noskhesaz` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/noskhesaz.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=noskhesaz.ir) | 9.5 |
| 8 | دستورخانه | خانهٔ دستورالعمل ساخت | `dastoorkhane` | 12 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/dastoorkhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=dastoorkhane.ir) | 9.5 |
| 9 | کرمساز | سازندهٔ کرم | `kremsaz` | 7 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/kremsaz.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=kremsaz.ir) | 9.5 |
| 10 | کرمخانه | خانهٔ کرم | `kremkhane` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/kremkhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=kremkhane.ir) | 9.5 |
| 11 | پوستخانه | خانهٔ پوست | `poostkhane` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/poostkhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=poostkhane.ir) | 9.5 |
| 12 | رازفرمول | راز فرمول | `razformul` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/razformul.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=razformul.ir) | 9.5 |
| 13 | فنفرمول | فن فرمول | `fanformul` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/fanformul.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=fanformul.ir) | 9.5 |
| 14 | زیباخانه | خانهٔ زیبایی | `zibakhane` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/zibakhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=zibakhane.ir) | 9 |
| 15 | آرایشخانه | خانهٔ آرایش | `arayeshkhane` | 12 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/arayeshkhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=arayeshkhane.ir) | 9 |
| 16 | دورهخانه | خانهٔ دوره‌ها | `dowrehkhane` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/dowrehkhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=dowrehkhane.ir) | 9 |
| 17 | دورهبانک | بانک دوره‌ها | `dowrehbank` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/dowrehbank.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=dowrehbank.ir) | 9 |
| 18 | فرمولگاه | محل فرمول و یادگیری | `formulgah` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulgah.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulgah.ir) | 8.5 |
| 19 | فرمولکالا | کالا و محصول فرمول | `formulkala` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulkala.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulkala.ir) | 8.5 |
| 20 | فرمولنامه | دفتر فرمول‌ها | `formulnameh` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulnameh.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulnameh.ir) | 8.5 |
| 21 | فرمولپرداز | پردازشگر فرمول | `formulpardaz` | 12 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulpardaz.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulpardaz.ir) | 8.5 |
| 22 | فرمولپژوه | پژوهشگر فرمول | `formulpajooh` | 12 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulpajooh.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulpajooh.ir) | 8.5 |
| 23 | فرمولسنج | سنجشگر فرمول | `formulsanj` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulsanj.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulsanj.ir) | 8.5 |
| 24 | فرمولجو | جویندهٔ فرمول | `formuljoo` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formuljoo.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formuljoo.ir) | 8.5 |
| 25 | فرمولنگار | نگارندهٔ فرمول | `formulnegar` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulnegar.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulnegar.ir) | 8.5 |
| 26 | فرمولدان | دانای فرمول | `formuldan` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formuldan.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formuldan.ir) | 8.5 |
| 27 | فرمولپیشه | پیشهٔ فرمولاسیون | `formulpishe` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulpishe.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulpishe.ir) | 8.5 |
| 28 | فرمولنو | فرمول نو | `formulno` | 8 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulno.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulno.ir) | 8.5 |
| 29 | نوفرمول | فرمول تازه | `noformul` | 8 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/noformul.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=noformul.ir) | 8.5 |
| 30 | فرمولبرگ | برگ فرمول، دفترچه | `formulbarg` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulbarg.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulbarg.ir) | 8.5 |
| 31 | نسخهدان | دانای نسخه | `noskhedan` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/noskhedan.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=noskhedan.ir) | 8.5 |
| 32 | دستورساز | سازندهٔ دستور ساخت | `dastoorsaz` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/dastoorsaz.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=dastoorsaz.ir) | 8.5 |
| 33 | دستورنامه | کتاب دستورها | `dastoornameh` | 12 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/dastoornameh.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=dastoornameh.ir) | 8.5 |
| 34 | کرمسرا | سرای کرم | `kremsara` | 8 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/kremsara.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=kremsara.ir) | 8.5 |
| 35 | کرمبانک | بانک کرم | `krembank` | 8 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/krembank.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=krembank.ir) | 8.5 |
| 36 | کرمکالا | کالای کرم | `kremkala` | 8 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/kremkala.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=kremkala.ir) | 8.5 |
| 37 | کرمچی | استادکار کرم | `kremchi` | 7 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/kremchi.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=kremchi.ir) | 8.5 |
| 38 | پوستنامه | دفتر پوست | `poostnameh` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/poostnameh.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=poostnameh.ir) | 8.5 |
| 39 | رازکرم | راز کرم | `razkrem` | 7 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/razkrem.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=razkrem.ir) | 8.5 |
| 40 | ترکیبخانه | خانهٔ ترکیبات | `tarkibkhane` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/tarkibkhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=tarkibkhane.ir) | 8 |
| 41 | ترکیبساز | سازندهٔ ترکیب | `tarkibsaz` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/tarkibsaz.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=tarkibsaz.ir) | 8 |
| 42 | آرایشسرا | سرای آرایش | `arayshesara` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/arayshesara.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=arayshesara.ir) | 8 |
| 43 | عصارهخانه | خانهٔ عصاره | `asarehkhane` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/asarehkhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=asarehkhane.ir) | 8 |
| 44 | عصارهبانک | بانک عصاره | `asarehbank` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/asarehbank.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=asarehbank.ir) | 8 |
| 45 | صابونخانه | خانهٔ صابون | `saboonkhane` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/saboonkhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=saboonkhane.ir) | 8 |
| 46 | شیمیخانه | خانهٔ شیمی | `shimikhane` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/shimikhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=shimikhane.ir) | 8 |
| 47 | فرمولآباد | شهر آباد فرمول (پسوند کهن فارسی) | `formulabad` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulabad.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulabad.ir) | 7.5 |
| 48 | فرمولبین | تحلیلگر فرمول | `formulbin` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulbin.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulbin.ir) | 7.5 |
| 49 | فرمولگستر | گسترشگر فرمول | `formulgostar` | 12 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulgostar.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulgostar.ir) | 7.5 |
| 50 | فرمولپرور | پرورشگر فرمول | `formulparvar` | 12 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulparvar.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulparvar.ir) | 7.5 |
| 51 | فرمولمهر | مهر و نشان فرمول | `formulmehr` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulmehr.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulmehr.ir) | 7.5 |
| 52 | کرمستان | سرزمین کرم | `kremestan` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/kremestan.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=kremestan.ir) | 7.5 |
| 53 | کرمنامه | دفتر کرم | `kremnameh` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/kremnameh.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=kremnameh.ir) | 7.5 |
| 54 | ساختنامه | نامهٔ ساخت | `sakhtnameh` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/sakhtnameh.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=sakhtnameh.ir) | 7 |
| 55 | بهداشتخانه | خانهٔ بهداشت | `behdashtkhane` | 13 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/behdashtkhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=behdashtkhane.ir) | 7 |
| 56 | لطیفخانه | خانهٔ لطافت | `latifkhane` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/latifkhane.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=latifkhane.ir) | 7 |
| 57 | فرمولساز | سازندهٔ فرمول | `formulsaz` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulsaz.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=formulsaz.ir) | 6.5 |
| 58 | پوستآرا | آرایندهٔ پوست | `poostara` | 8 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/poostara.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=poostara.ir) | 6.5 |
| 59 | درسخانه | خانهٔ درس | `darskhane` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/darskhane.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=darskhane.ir) | 6.5 |
| 60 | زیباساز | سازندهٔ زیبایی | `zibasaz` | 7 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/zibasaz.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=zibasaz.ir) | 6 |
| 61 | دانشخانه | خانهٔ دانش | `daneshkhane` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/daneshkhane.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=daneshkhane.ir) | 6 |
| 62 | فرمولستان | سرزمین فرمول | `formulestan` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulestan.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=formulestan.ir) | 5.5 |
| 63 | فرمولچی | استادکار فرمول | `formulchi` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/formulchi.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=formulchi.ir) | 5.5 |
| 64 | نسخهنامه | دفتر نسخه‌ها | `noskhenameh` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/noskhenameh.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=noskhenameh.ir) | 5.5 |
| 65 | درسبانک | بانک درس | `darsbank` | 8 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/darsbank.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=darsbank.ir) | 5.5 |
| 66 | مهارتبانک | بانک مهارت | `maharatbank` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/maharatbank.com) | [⚠️ مشروط/رزرو](https://whois.nic.ir/WHOIS?name=maharatbank.ir) | 5.5 |
| 67 | زیبابانک | بانک زیبایی | `zibabank` | 8 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/zibabank.com) | [⚠️ مشروط/رزرو](https://whois.nic.ir/WHOIS?name=zibabank.ir) | 5 |
| 68 | آرایشبانک | بانک آرایش | `arayeshbank` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/arayeshbank.com) | [⚠️ مشروط/رزرو](https://whois.nic.ir/WHOIS?name=arayeshbank.ir) | 5 |
| 69 | گیاهخانه | خانهٔ گیاه | `giahkhane` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/giahkhane.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=giahkhane.ir) | 5 |
| 70 | گیاهبانک | بانک گیاه | `giahbank` | 8 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/giahbank.com) | [⚠️ مشروط/رزرو](https://whois.nic.ir/WHOIS?name=giahbank.ir) | 5 |
| 71 | عطربانک | بانک عطر | `atrbank` | 7 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/atrbank.com) | [⚠️ مشروط/رزرو](https://whois.nic.ir/WHOIS?name=atrbank.ir) | 5 |
| 72 | صابونساز | سازندهٔ صابون | `saboonsaz` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/saboonsaz.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=saboonsaz.ir) | 5 |
| 73 | کلاسخانه | خانهٔ کلاس | `kelaskhane` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/kelaskhane.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=kelaskhane.ir) | 5 |
| 74 | استادخانه | خانهٔ استادان | `ostadkhane` | 10 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/ostadkhane.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=ostadkhane.ir) | 5 |
| 75 | شیمیبانک | بانک شیمی | `shimibank` | 9 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/shimibank.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=shimibank.ir) | 5 |
| 76 | لابخانه | خانهٔ آزمایشگاه | `labkhane` | 8 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/labkhane.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=labkhane.ir) | 5 |
| 77 | فرمولیار | یار و دستیار فرمول | `formulyar` | 9 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/formulyar.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulyar.ir) | 4.5 |
| 78 | فرمولاب | فرمول + لابراتوار | `formullab` | 9 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/formullab.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formullab.ir) | 4.5 |
| 79 | گیاهسرا | سرای گیاه | `giahsara` | 8 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/giahsara.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=giahsara.ir) | 4 |
| 80 | آزمونکده | کدهٔ آزمون | `azmoonkadeh` | 11 | [✅ آزاد](https://rdap.verisign.com/com/v1/domain/azmoonkadeh.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=azmoonkadeh.ir) | 4 |
| 81 | فرمولیا | نام ساختهٔ کوتاه و لاتین پسند | `formolia` | 8 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/formolia.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formolia.ir) | 4 |
| 82 | فرمولآرا | آرایندهٔ فرمول | `formulara` | 9 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/formulara.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=formulara.ir) | 3.5 |
| 83 | کرمیا | منسوب به کرم | `kremia` | 6 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/kremia.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=kremia.ir) | 3.5 |
| 84 | کرمآرا | آرایندهٔ کرم | `kremara` | 7 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/kremara.com) | [✅ آزاد](https://whois.nic.ir/WHOIS?name=kremara.ir) | 3.5 |
| 85 | پوستبانک | بانک پوست | `poostbank` | 9 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/poostbank.com) | [⚠️ مشروط/رزرو](https://whois.nic.ir/WHOIS?name=poostbank.ir) | 2.5 |
| 86 | پوستیار | یار پوست | `poostyar` | 8 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/poostyar.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=poostyar.ir) | 2.5 |
| 87 | مهارتخانه | خانهٔ مهارت | `maharatkhane` | 12 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/maharatkhane.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=maharatkhane.ir) | 2.5 |
| 88 | زیبایار | یار زیبایی | `zibayar` | 7 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/zibayar.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=zibayar.ir) | 2 |
| 89 | آرایشکده | کدهٔ آرایش | `arayeshkadeh` | 12 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/arayeshkadeh.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=arayeshkadeh.ir) | 2 |
| 90 | دانشبانک | بانک دانش | `daneshbank` | 10 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/daneshbank.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=daneshbank.ir) | 2 |
| 91 | فرمولبازار | بازار فرمول | `formulbazar` | 11 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/formulbazar.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=formulbazar.ir) | 1.5 |
| 92 | زیباکالا | کالای زیبایی | `zibakala` | 8 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/zibakala.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=zibakala.ir) | 1 |
| 93 | آرایشیار | یار آرایش | `arayeshyar` | 10 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/arayeshyar.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=arayeshyar.ir) | 1 |
| 94 | بهداشتیار | یار بهداشت | `behdashtyar` | 11 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/behdashtyar.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=behdashtyar.ir) | 1 |
| 95 | پاکینه | پاکی و خلوص | `pakine` | 6 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/pakine.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=pakine.ir) | 1 |
| 96 | عطرخانه | خانهٔ عطر | `atrkhane` | 8 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/atrkhane.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=atrkhane.ir) | 1 |
| 97 | عطرساز | سازندهٔ عطر | `atrsaz` | 6 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/atrsaz.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=atrsaz.ir) | 1 |
| 98 | شیمییار | یار شیمی | `shimiyar` | 8 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/shimiyar.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=shimiyar.ir) | 1 |
| 99 | لاببانک | بانک آزمایشگاه | `labbank` | 7 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/labbank.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=labbank.ir) | 1 |
| 100 | سلامتسرا | سرای سلامت | `salamatsara` | 11 | [❌ ثبت‌شده](https://rdap.verisign.com/com/v1/domain/salamatsara.com) | [❌ ثبت‌شده](https://whois.nic.ir/WHOIS?name=salamatsara.ir) | 0 |

## ۶. نام‌هایی که آزاد نیستند (برای پرهیز از دوباره‌کاری)

### `.com` ثبت‌شده

| نام | ثبت‌کننده (registrar) | تاریخ ثبت |
| --- | --- | --- |
| `formulbazar.com` | CSL Computer Service Langenbach GmbH d/b/a joker.com | 2026-04-17 |
| `formulyar.com` | TurnCommerce, Inc. DBA NameBright.com | 2019-11-10 |
| `formulara.com` | Squarespace Domains LLC | 2025-07-18 |
| `formullab.com` | Atak Domain Bilgi Teknolojileri A.S. | 2011-11-13 |
| `kremia.com` | GoDaddy.com, LLC | 2025-09-28 |
| `kremara.com` | Turkticaret.net Yazilim Hizmetleri Sanayi ve Ticaret A.S. | 2019-11-26 |
| `poostbank.com` | CSC Corporate Domains, Inc. | 2007-11-28 |
| `poostyar.com` | Key-Systems GmbH | 2022-08-29 |
| `zibayar.com` | OnlineNIC, Inc. | 2024-12-03 |
| `zibakala.com` | CSL Computer Service Langenbach GmbH d/b/a joker.com | 2024-04-20 |
| `arayeshkadeh.com` | CSL Computer Service Langenbach GmbH d/b/a joker.com | 2019-10-22 |
| `arayeshyar.com` | Key-Systems GmbH | 2025-08-04 |
| `behdashtyar.com` | CSL Computer Service Langenbach GmbH d/b/a joker.com | 2023-11-24 |
| `salamatsara.com` | CSL Computer Service Langenbach GmbH d/b/a joker.com | 2024-02-16 |
| `pakine.com` | Spaceship, Inc. | 2020-08-11 |
| `atrkhane.com` | Web Commerce Communications Limited dba WebNic.cc | 2025-07-18 |
| `atrsaz.com` | Key-Systems GmbH | 2022-03-06 |
| `daneshbank.com` | CSL Computer Service Langenbach GmbH d/b/a joker.com | 2008-12-02 |
| `maharatkhane.com` | Eranet International Limited | 2026-01-26 |
| `shimiyar.com` | Key-Systems GmbH | 2021-10-16 |
| `labbank.com` | GoDaddy.com, LLC | 2013-05-25 |
| `formolia.com` | NameCheap, Inc. | 2026-06-28 |

### `.ir` ثبت‌شده / رزرو

`formulestan.ir`، `formulbazar.ir`، `formulsaz.ir`، `formulchi.ir`، `noskhenameh.ir`، `poostbank.ir`، `poostyar.ir`، `poostara.ir`، `zibayar.ir`، `zibasaz.ir`، `zibabank.ir`، `zibakala.ir`، `arayeshkadeh.ir`، `arayeshbank.ir`، `arayeshyar.ir`، `behdashtyar.ir`، `salamatsara.ir`، `pakine.ir`، `giahkhane.ir`، `giahbank.ir`، `giahsara.ir`، `atrkhane.ir`، `atrbank.ir`، `atrsaz.ir`، `saboonsaz.ir`، `darskhane.ir`، `darsbank.ir`، `kelaskhane.ir`، `daneshkhane.ir`، `daneshbank.ir`، `maharatkhane.ir`، `maharatbank.ir`، `ostadkhane.ir`، `shimibank.ir`، `shimiyar.ir`، `labkhane.ir`، `labbank.ir`، `azmoonkadeh.ir`.

**نکتهٔ جالب:** `maharatbank.ir`، `zibabank.ir`، `arayeshbank.ir`، `giahbank.ir`، `atrbank.ir`، `poostbank.ir` در WHOIS ایرنیک پیام «only available for registration under certain conditions» دارند؛ یعنی در پایگاه ایرنیک رزرو شده‌اند و ثبت‌شان نیازمند شرایط ویژه است. توجه کنید همهٔ آن‌ها حاوی پسوند «بانک» هستند؛ پس هنگام ساخت نام‌های جدید، ترکیب با «بانک» را حتماً جداگانه استعلام کنید (در مقابل، `formulbank.ir` و `dowrehbank.ir` آزادند).

## ۷. بعد از انتخاب نام، چه کار کنید

1. **هم‌زمان ثبت کنید:** دامنهٔ اصلی `.ir` را از ایرنیک/نمایندگانش و `.com` را از یک ثبت‌کنندهٔ معتبر بگیرید؛ نسخهٔ `.com` را حتماً بگیرید تا ترافیک و برندتان نصف نشود. در صورت امکان `www` و املای جایگزین (مثلاً `formulkhaneh`) را هم رزرو کنید.
2. **قواعد ایرنیک را در نظر بگیرید:** نام باید ۳ تا ۶۳ نویسه باشد، ثبت `.ir` معمولاً به مدارک هویتی ایرانی و تأیید دستی نیاز دارد (۱ تا ۳ روز کاری). برخی واژه‌ها (مثلاً نام‌های نزدیک به بانک‌ها یا نهادهای دولتی) «مشروط/رزرو» هستند حتی اگر مالک خصوصی نداشته باشند.
3. **علامت تجاری:** پیش از چاپ روی بسته‌بندی یا دوره، استعلام علامت تجاری ایران در طبقهٔ ۳ (محصولات آرایشی) و طبقهٔ ۴۱ (آموزش) بدهید. دامنهٔ آزاد مجوز استفاده از برند نیست.
4. **نام‌های کاربری:** هم‌زمان آیدی اینستاگرام، تلگرام، یوتیوب و ایمیل با همان نوشتار لاتین بگیرید.
5. **اتصال به سایت فعلی:** در فایل `.env` مخزن، مقدار `NEXT_PUBLIC_SITE_URL` را از `http://localhost:3000` به آدرس نهایی تغییر دهید (مثلاً `https://formulkhane.ir`) و سپس build کنید. canonical، sitemap، robots.txt، Open Graph و HSTS به‌طور خودکار از همین متغیر ساخته می‌شوند.
6. **تست برند (۴ آزمون ساده):** بلند بلند تلفظش کنید؛ به کسی بگویید آن را بنویسد؛ ببینید در لوگوی کوچک موبایل خواناست؛ و جستجو کنید کسی قبلاً با همین نام دوره نفروخته باشد.

## ۸. سری بعدی

این سری ۱ بود. سری ۲ (حدود ۱۰۰ نام دیگر) می‌تواند روی این محورها برود: ترکیب‌های «فرمول + رنگ/طعم/عصاره»، نام‌های کوتاه سه‌هجایی ساخته‌شده، پسوندهای `. academy` / `.school` / `.edu`، املا‌های جایگزین لاتین (مثلاً `formula` به‌جای `formul`)، و نام‌های ویژهٔ کتاب‌فروشی دیجیتال. کافی است بگویید ادامه بدهیم؛ همان اسکریپت دوباره اجرا می‌شود.

---

*این گزارش به‌صورت خودکار با `python3 scripts/generer-rapport-domaines.py` ساخته شده است. منبع اعداد: `docs/domaines/resultats-verification.json`.*
