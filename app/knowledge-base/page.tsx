import type { Metadata } from "next";
import Link from "next/link";
import Icon from "@/components/Icon";
import JsonLd from "@/components/JsonLd";
import { alternates, descriptionSeo, titreSeo, SITE_URL } from "@/lib/seo";
import { num } from "@/lib/store";
import {
  BASE_DANESHNAMEH,
  BASE_FORMULATIONS_KGB,
  BASE_INGREDIENTS_KGB,
  imageCategorieFormulation,
  imageCategorieIngredient,
  imagePortailDaneshnameh,
  urlCategorieFormulation,
  lireCategoriesFormulations,
  lireCategoriesIngredients,
  lireFormulations,
  lireIngredients,
} from "@/lib/encyclopedie";

/**
 * صفحۀ مرکزی «دانشنامۀ تخصصی زیبولوژی» (بازطراحی بصری ۱۴۰۵/۰۸ —
 * ساختار و روابط سه صفحۀ دانشنامه عیناً حفظ شده است).
 *
 * معماری محتوایی سایت سه ستون دارد — آموزش (دوره‌ها)، کتاب (PDFهای فروشی)
 * و این دانشنامۀ مرجعِ رایگانِ عمق علمی : کتابخانۀ فرمولاسیون + دایرة‌المعارف
 * مواد اولیه. این هاب، دو در ورودی و ساختار درختی دسته‌ها را به موتورهای
 * جست‌وجو و بازدیدکننده معرفی می‌کند (لینک‌های سطح-۲ برای خزش کامل).
 */

const TITRE = titreSeo("دانشنامۀ تخصصی فرمولاسیون و مواد اولیه | زیبولوژی");
const DESCRIPTION = descriptionSeo(
  "مرجع علمی رایگان فرمولاسیون آرایشی-بهداشتی : کتابخانۀ فرمولاسیون (فرمول کامل با فازها، روش ساخت و کنترل کیفیت) و دایرة‌المعارف مواد اولیه (INCI، CAS، ایمنی CIR/SCCS/EWG).",
);

export const metadata: Metadata = {
  ...alternates(BASE_DANESHNAMEH),
  title: TITRE,
  description: DESCRIPTION,
  openGraph: {
    type: "website",
    locale: "fa_IR",
    url: BASE_DANESHNAMEH,
    siteName: "زیبولوژی",
    title: TITRE,
    description: DESCRIPTION,
  },
};

export default function PageHubDaneshnameh() {
  const catsF = lireCategoriesFormulations();
  const catsI = lireCategoriesIngredients();
  const formulations = lireFormulations().filter((f) => f.publie);
  const ingredients = lireIngredients().filter((i) => i.publie);
  const portailFormulations = imagePortailDaneshnameh("formulations");
  const portailIngredients = imagePortailDaneshnameh("ingredients");

  const jsonLd = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: "خانه", item: new URL("/", SITE_URL).toString() },
          { "@type": "ListItem", position: 2, name: "دانشنامۀ تخصصی", item: new URL(BASE_DANESHNAMEH, SITE_URL).toString() },
        ],
      },
      {
        "@type": "WebSite",
        name: "دانشنامۀ تخصصی زیبولوژی",
        inLanguage: "fa-IR",
        url: new URL(BASE_DANESHNAMEH, SITE_URL).toString(),
        description: DESCRIPTION,
        publisher: { "@type": "Organization", name: "زیبولوژی", url: SITE_URL },
      },
    ],
  };

  return (
    <main>
      <JsonLd data={jsonLd} />

      {/* ------------------------------- سربرگ ------------------------------- */}
      <section className="section section--pine">
        <div className="container">
          <nav className="ol-crumbs" aria-label="مسیر صفحه">
            <Link href="/">خانه</Link>
            <span aria-hidden="true">/</span>
            <span aria-current="page">دانشنامۀ تخصصی</span>
          </nav>

          <p className="eyebrow">مرجع علمی فرمولاسیون</p>
          <h1>دانشنامۀ تخصصی زیبولوژی</h1>
          <p className="lede">
            دو کتابخانۀ به‌هم‌پیوسته : <strong>فرمولاسیون‌های کامل</strong> (فاز‌بندی، روش ساخت،
            کنترل کیفیت و مراجع مقرراتی) و <strong>مواد اولیه</strong> (شناسنامهٔ INCI/CAS، ایمنی
            مرورشده CIR و SCCS، امتیاز EWG با تاریخ تأیید). محتوای علمیِ منبع‌دار است — بدون نمرهٔ
            بی‌منبع، بدون نتیجه‌گیری بدون ارجاع.
          </p>

          {/* دو در ورودی — پورتال‌های تصویری */}
          <div className="grid grid--2" style={{ marginTop: 28 }}>
            <Link href={BASE_FORMULATIONS_KGB} className="kgb-portal card kgb-tile">
              <span className="kgb-portal__media">
                {portailFormulations ? (
                  <img src={portailFormulations} alt="" aria-hidden="true" loading="lazy" decoding="async" width={720} height={400} />
                ) : (
                  <span className="kgb-ph" aria-hidden="true">
                    <Icon name="flask" size={34} />
                  </span>
                )}
              </span>
              <span className="kgb-portal__body">
                <span className="kgb-portal__head">
                  <Icon name="flask" size={22} />
                  <span className="kgb-portal__titre">کتابخانۀ فرمولاسیون</span>
                </span>
                <span className="kgb-portal__desc">
                  فرمول‌های مرجع با جدول فازها، رویۀ گام‌به‌گام ساخت، کنترل‌های پذیرش و مراجع
                  (ISO، EUR-Lex، FDA) — به‌همراه دوره‌های واقعی مرتبط آکادمی.
                </span>
                <span className="badge badge--line kgb-portal__badge">
                  {num(formulations.length)} فرمول منتشرشده · {num(catsF.length)} دسته
                </span>
              </span>
            </Link>

            <Link href={BASE_INGREDIENTS_KGB} className="kgb-portal card kgb-tile">
              <span className="kgb-portal__media">
                {portailIngredients ? (
                  <img src={portailIngredients} alt="" aria-hidden="true" loading="lazy" decoding="async" width={720} height={400} />
                ) : (
                  <span className="kgb-ph" aria-hidden="true">
                    <Icon name="search" size={34} />
                  </span>
                )}
              </span>
              <span className="kgb-portal__body">
                <span className="kgb-portal__head">
                  <Icon name="search" size={22} />
                  <span className="kgb-portal__titre">دایرة‌المعارف مواد اولیه</span>
                </span>
                <span className="kgb-portal__desc">
                  برگۀ علمی هر ماده : INCI، CAS، ساختار و مترادف‌ها، رفتار در فرمول، جمع‌بندی‌های
                  دقیق CIR/SCCS، امتیاز EWG (فقط با منبع و تاریخ) — قابل جست‌وجو با نام فارسی،
                  INCI یا شمارۀ CAS.
                </span>
                <span className="badge badge--line kgb-portal__badge">
                  {num(ingredients.length)} مادۀ منتشرشده · {num(catsI.length)} دسته
                </span>
              </span>
            </Link>
          </div>
        </div>
      </section>

      {/* --------------------------- دسته‌های فرمولاسیون --------------------------- */}
      <section className="section">
        <div className="container">
          <p className="eyebrow">کتابخانۀ فرمولاسیون</p>
          <h2 style={{ fontSize: "1.5rem" }}>دسته‌های فرمولاسیون</h2>
          <p className="muted">
            ساختار درختی : دسته ← زیرمجموعه ← فرمول. هر فرمول، مستندِ کامل و مستقل است.
          </p>

          <div className="grid grid--3" style={{ marginTop: 20 }}>
            {catsF.map((c) => {
              const n = formulations.filter((f) => f.categorie === c.slug).length;
              const image = imageCategorieFormulation(c.slug);
              return (
                <Link key={c.slug} href={urlCategorieFormulation(c.slug)} className="kgb-mini card kgb-tile">
                  <span className="kgb-mini__media">
                    {image ? (
                      <img src={image} alt="" aria-hidden="true" loading="lazy" decoding="async" width={720} height={400} />
                    ) : (
                      <span className="kgb-ph" aria-hidden="true">
                        <Icon name="flask" size={20} />
                      </span>
                    )}
                  </span>
                  <span className="kgb-mini__body">
                    <span className="kgb-mini__titre">{c.titre}</span>
                    <span className="kgb-mini__meta">
                      {n > 0 ? `${num(n)} فرمول` : "در حال توسعه"} · {num(c.sousCategories?.length ?? 0)} زیرمجموعه
                    </span>
                  </span>
                </Link>
              );
            })}
          </div>
        </div>
      </section>

      {/* --------------------------- دسته‌های مواد اولیه --------------------------- */}
      <section className="section section--cream">
        <div className="container">
          <p className="eyebrow">دایرة‌المعارف مواد اولیه</p>
          <h2 style={{ fontSize: "1.5rem" }}>دسته‌های مواد اولیه</h2>
          <p className="muted">
            هر ماده می‌تواند هم‌زمان در چند دسته باشد ; جست‌وجوی نام و CAS از
            <Link href={BASE_INGREDIENTS_KGB}> صفحۀ مواد اولیه</Link> انجام می‌شود.
          </p>

          <div className="grid grid--3" style={{ marginTop: 20 }}>
            {catsI.map((c) => {
              const n = ingredients.filter((i) => i.categories.includes(c.slug)).length;
              const image = imageCategorieIngredient(c.slug);
              return (
                <Link
                  key={c.slug}
                  href={`${BASE_INGREDIENTS_KGB}?categorie=${encodeURIComponent(c.slug)}`}
                  className="kgb-mini card kgb-tile"
                >
                  <span className="kgb-mini__media">
                    {image ? (
                      <img src={image} alt="" aria-hidden="true" loading="lazy" decoding="async" width={720} height={400} />
                    ) : (
                      <span className="kgb-ph" aria-hidden="true">
                        <Icon name="flask" size={20} />
                      </span>
                    )}
                  </span>
                  <span className="kgb-mini__body">
                    <span className="kgb-mini__titre">{c.titre}</span>
                    <span className="kgb-mini__meta">
                      {n > 0 ? `${num(n)} ماده` : "در حال توسعه"}
                    </span>
                  </span>
                </Link>
              );
            })}
          </div>
        </div>
      </section>

      {/* ------------------------------ قواعد تحریر ------------------------------ */}
      <section className="section">
        <div className="container" style={{ maxWidth: 880 }}>
          <p className="eyebrow">اعتبار علمی</p>
          <h2 style={{ fontSize: "1.3rem" }}>قواعد تحریر این دانشنامه</h2>
          <div className="card" style={{ padding: 24, marginTop: 16 }}>
            <ul style={{ margin: 0, paddingRight: 18, display: "grid", gap: 10, lineHeight: 2 }}>
              <li>
                امتیاز EWG فقط با <strong>منبع و تاریخ تأیید</strong> درج می‌شود؛ در نبود تأیید، صفحه
                صریحاً «بدون امتیاز» می‌گوید.
              </li>
              <li>
                نتیجه‌گیری‌های CIR <strong>متن‌به‌متن</strong> با پیوند و تاریخ نقل می‌شوند و هرگز با
                تفسیر ما مخلوط نمی‌شوند.
              </li>
              <li>
                <strong>خطر ذاتی</strong> (داده‌های آزمایشگاهی) از <strong>ریسک مواجهه</strong> (دوز
                و شرایط واقعی مصرف) جدا و صریح تفکیک می‌شود.
              </li>
              <li>
                دوره‌های مرتبط فقط از کاتالوگ واقعی آکادمی زیبولوژی انتخاب می‌شوند (اعتبارسنجی با
                slug)؛ لینک ساختگی وجود ندارد.
              </li>
              <li>
                نسخهٔ PDF هر صفحه پشت دروازۀ تأیید شمارهٔ موبایل یا ایمیل (کد یک‌بارمصرف) قرار دارد
                و هرگز عمومی نیست.
              </li>
            </ul>
          </div>
        </div>
      </section>
    </main>
  );
}
