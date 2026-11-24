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
  urlCategorieFormulation,
  lireCategoriesFormulations,
  lireCategoriesIngredients,
  lireFormulations,
  lireIngredients,
} from "@/lib/encyclopedie";

/**
 * صفحهٔ مرکزی «دانشنامۀ تخصصی زیبولوژی».
 *
 * معماری محتوایی سایت سه ستون دارد — آموزش (دوره‌ها)، کتاب (PDFهای فروشی)
 * و این دانشنامهٔ مرجعِ رایگانِ عمق علمی : کتابخانۀ فرمولاسیون + دایره‌المعارف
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

          <div className="grid grid--2" style={{ marginTop: 28 }}>
            <Link href={BASE_FORMULATIONS_KGB} className="card kgb-tile" style={{ padding: 24, display: "block" }}>
              <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
                <Icon name="flask" size={24} />
                <h2 style={{ fontSize: "1.1rem", margin: 0 }}>کتابخانۀ فرمولاسیون</h2>
              </div>
              <p className="muted" style={{ margin: "10px 0 0" }}>
                فرمول‌های مرجع با جدول فازها، رویۀ گام‌به‌گام ساخت، کنترل‌های پذیرش و مراجع
                (ISO، EUR-Lex، FDA) — به‌همراه دوره‌های واقعی مرتبط آکادمی.
              </p>
              <p className="badge badge--line" style={{ marginTop: 14, display: "inline-block" }}>
                {num(formulations.length)} فرمول منتشرشده · {num(catsF.length)} دسته
              </p>
            </Link>

            <Link href={BASE_INGREDIENTS_KGB} className="card kgb-tile" style={{ padding: 24, display: "block" }}>
              <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
                <Icon name="search" size={24} />
                <h2 style={{ fontSize: "1.1rem", margin: 0 }}>دایرة‌المعارف مواد اولیه</h2>
              </div>
              <p className="muted" style={{ margin: "10px 0 0" }}>
                برگهٔ علمی هر ماده : INCI، CAS، ساختار و مترادف‌ها، رفتار در فرمول، جمع‌بندی‌های
                دقیق CIR/SCCS، امتیاز EWG (فقط با منبع و تاریخ) — قابل جست‌وجو با نام فارسی،
                INCI یا شمارۀ CAS.
              </p>
              <p className="badge badge--line" style={{ marginTop: 14, display: "inline-block" }}>
                {num(ingredients.length)} مادۀ منتشرشده · {num(catsI.length)} دسته
              </p>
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
              return (
                <Link key={c.slug} href={urlCategorieFormulation(c.slug)} className="card kgb-tile" style={{ padding: 18, display: "block" }}>
                  <h3 style={{ fontSize: "1rem", margin: 0 }}>{c.titre}</h3>
                  <p className="muted" style={{ fontSize: "0.85rem", margin: "8px 0 0", flex: 1 }}>
                    {c.description}
                  </p>
                  <p className="badge badge--line" style={{ marginTop: 12, display: "inline-block" }}>
                    {n > 0 ? `${num(n)} فرمول` : "در حال توسعه"} · {num(c.sousCategories?.length ?? 0)} زیرمجموعه
                  </p>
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
              return (
                <Link
                  key={c.slug}
                  href={`${BASE_INGREDIENTS_KGB}?categorie=${encodeURIComponent(c.slug)}`}
                  className="card kgb-tile"
                  style={{ padding: 18, display: "block" }}
                >
                  <h3 style={{ fontSize: "1rem", margin: 0 }}>{c.titre}</h3>
                  <p className="muted" style={{ fontSize: "0.85rem", margin: "8px 0 0" }}>
                    {c.description}
                  </p>
                  <p className="badge badge--line" style={{ marginTop: 12, display: "inline-block" }}>
                    {n > 0 ? `${num(n)} ماده` : "در حال توسعه"}
                  </p>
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
                نسخهٔ PDF هر صفحه پشت دروازۀ تأیید شمارهٔ موبایل (کد پیامکی) قرار دارد و هرگز
                عمومی نیست.
              </li>
            </ul>
          </div>
        </div>
      </section>
    </main>
  );
}
