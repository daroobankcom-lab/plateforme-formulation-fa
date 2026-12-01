import type { Metadata } from "next";
import Link from "next/link";
import Icon from "@/components/Icon";
import { alternates, descriptionSeo, titreSeo } from "@/lib/seo";
import { num, dateFa } from "@/lib/store";
import {
  BASE_DANESHNAMEH,
  BASE_FORMULATIONS_KGB,
  imageCategorieFormulation,
  imagePortailDaneshnameh,
  urlCategorieFormulation,
  urlFormulation,
  lireCategoriesFormulations,
  lireFormulations,
} from "@/lib/encyclopedie";

/**
 * فهرست کتابخانۀ فرمولاسیون — ورودی سطح ۲ (بازطراحی بصری ۱۴۰۵/۰۸).
 *
 * کتابخانۀ تصویری : کارت‌های دسته (۲۴ خانوادۀ محصول با زیرمجموعه‌ها) +
 * کارت‌های فرمول با تصویر مرتبط با خانوادۀ محصول. هدف‌ها :
 * همهٔ URLهای عمیق از فاصلۀ یک کلیک از ورودی قابل‌خزش باشند و کاربر
 * با یک نگاه، موضوع هر دسته و هر فرمول را تشخیص دهد.
 */

const TITRE = titreSeo("کتابخانۀ فرمولاسیون — فرمول‌های کامل و مرجع | زیبولوژی");
const DESCRIPTION = descriptionSeo(
  "فرمولاسیون‌های مرجع آرایشی-بهداشتی : جدول فاز‌ها، درصد دقیق، رویۀ ساخت گام‌به‌گام، کنترل کیفیت و مراجع ISO/EUR-Lex/FDA — همراه دوره‌های مرتبط آکادمی زیبولوژی.",
);

export const metadata: Metadata = {
  ...alternates(BASE_FORMULATIONS_KGB),
  title: TITRE,
  description: DESCRIPTION,
  openGraph: { type: "website", locale: "fa_IR", url: BASE_FORMULATIONS_KGB, siteName: "زیبولوژی", title: TITRE, description: DESCRIPTION },
};

export default function PageFormulations() {
  const cats = lireCategoriesFormulations();
  const formulations = lireFormulations().filter((f) => f.publie);
  const imageHero = imagePortailDaneshnameh("formulations");
  const catsActives = cats.filter((c) => formulations.some((f) => f.categorie === c.slug)).length;

  return (
    <main>
      {/* ------------------------------- سربرگ ------------------------------- */}
      <section className="section section--pine">
        <div className="container">
          <nav className="ol-crumbs" aria-label="مسیر صفحه">
            <Link href="/">خانه</Link>
            <span aria-hidden="true">/</span>
            <Link href={BASE_DANESHNAMEH}>دانشنامۀ تخصصی</Link>
            <span aria-hidden="true">/</span>
            <span aria-current="page">کتابخانۀ فرمولاسیون</span>
          </nav>

          <div className="kgb-hero">
            <div>
              <p className="eyebrow">فرمول‌های کامل</p>
              <h1>کتابخانۀ فرمولاسیون زیبولوژی</h1>
              <p className="lede">
                هر فرمول یک سند فنی کامل است : هدف محصول، معماری فاز‌ها با درصد دقیق، رویۀ ساخت
                صنعتی-آزمایشگاهی، کنترل‌های پذیرش و مراجع مقرراتی. فرمول‌ها با صفحات مواد اولیه و
                دوره‌های واقعی آکادمی به‌هم پیوند خورده‌اند.
              </p>

              <div className="kgb-stats">
                <span className="kgb-stat">
                  <Icon name="flask" size={15} /> {num(formulations.length)} فرمول منتشرشده
                </span>
                <span className="kgb-stat">
                  <Icon name="book" size={15} /> {num(cats.length)} خانوادۀ محصول
                </span>
                <span className="kgb-stat">
                  <Icon name="zap" size={15} /> {num(catsActives)} دستۀ فعال با فرمول
                </span>
                <span className="kgb-stat">
                  <Icon name="file-text" size={15} /> فاز‌بندی + رویۀ گام‌به‌گام
                </span>
                <span className="kgb-stat">
                  <Icon name="shield-check" size={15} /> کنترل کیفیت و مراجع ISO/FDA
                </span>
              </div>
            </div>

            {imageHero ? (
              <figure className="kgb-hero__media" style={{ margin: 0 }}>
                <img src={imageHero} alt="میز فرمولاسیون : بشر امولسیون سفید، جرۀ کرم و میکسر آزمایشگاهی" width={720} height={400} fetchPriority="high" decoding="async" />
              </figure>
            ) : null}
          </div>
        </div>
      </section>

      {/* --------------------------- دسته‌های تصویری --------------------------- */}
      <section className="section">
        <div className="container">
          <p className="eyebrow">کتابخانۀ بصری</p>
          <h2 style={{ fontSize: "1.4rem", margin: 0 }}>دسته‌ها و زیرمجموعه‌ها</h2>
          <p className="muted" style={{ margin: "8px 0 0" }}>
            ساختار درختی : دسته ← زیرمجموعه ← فرمول. تصویر هر کارت، خانوادۀ محصول همان دسته را
            نشان می‌دهد.
          </p>

          <div className="grid grid--3" style={{ marginTop: 24 }}>
            {cats.map((c) => {
              const liste = formulations.filter((f) => f.categorie === c.slug);
              const image = imageCategorieFormulation(c.slug);
              const sous = c.sousCategories ?? [];
              return (
                <Link key={c.slug} href={urlCategorieFormulation(c.slug)} className="kgb-cat card kgb-tile">
                  <span className="kgb-cat__media">
                    {image ? (
                      <img src={image} alt={`دستهٔ ${c.titre}`} loading="lazy" decoding="async" width={720} height={400} />
                    ) : (
                      <span className="kgb-ph" aria-hidden="true">
                        <Icon name="flask" size={34} />
                      </span>
                    )}
                    <span className="kgb-cat__count">
                      {liste.length > 0 ? `${num(liste.length)} فرمول` : "در حال توسعه"}
                    </span>
                  </span>
                  <span className="kgb-cat__body">
                    <span className="kgb-cat__title">{c.titre}</span>
                    {c.titreEn ? <span className="kgb-cat__en" dir="ltr">{c.titreEn}</span> : null}
                    <span className="kgb-cat__desc">{c.description}</span>
                    {sous.length > 0 ? (
                      <span className="kgb-catchips">
                        {sous.slice(0, 5).map((sc) => (
                          <span key={sc.slug} className="kgb-catchip">{sc.titre}</span>
                        ))}
                        {sous.length > 5 ? (
                          <span className="kgb-catchip kgb-catchip--more">+{num(sous.length - 5)}</span>
                        ) : null}
                      </span>
                    ) : null}
                    <span className="kgb-cat__foot">
                      <span className="badge badge--line">{num(sous.length)} زیرمجموعه</span>
                      <span className="kgb-cat__arrow" aria-hidden="true">←</span>
                    </span>
                  </span>
                </Link>
              );
            })}
          </div>
        </div>
      </section>

      {/* ------------------------------ کارت فرمول‌ها ------------------------------ */}
      <section className="section section--cream">
        <div className="container">
          <p className="eyebrow">فرمول‌های مرجع</p>
          <h2 style={{ fontSize: "1.4rem", margin: 0 }}>فهرست فرمول‌ها ({num(formulations.length)})</h2>
          <p className="muted" style={{ margin: "8px 0 0" }}>
            هر کارت به سند کامل فرمول می‌رسد : جدول فاز‌ها، رویۀ ساخت، کنترل‌های پذیرش و مراجع.
          </p>

          <div className="grid grid--2" style={{ marginTop: 24 }}>
            {formulations.map((f) => {
              const cat = cats.find((c) => c.slug === f.categorie);
              const image = imageCategorieFormulation(f.categorie);
              return (
                <article key={f.slug} className="kgb-fiche card kgb-tile">
                  <Link href={urlFormulation(f.categorie, f.slug)} className="kgb-fiche__media" aria-label={`فرمول کامل : ${f.titre}`}>
                    {image ? (
                      <img src={image} alt={cat ? `دستهٔ ${cat.titre}` : ""} loading="lazy" decoding="async" width={720} height={400} />
                    ) : (
                      <span className="kgb-ph" aria-hidden="true">
                        <Icon name="flask" size={30} />
                      </span>
                    )}
                    {cat ? <span className="kgb-fiche__cat">{cat.titre}</span> : null}
                  </Link>
                  <div className="kgb-fiche__body">
                    <h3 style={{ fontSize: "1.05rem", margin: 0, lineHeight: 1.7 }}>
                      <Link href={urlFormulation(f.categorie, f.slug)}>{f.titre}</Link>
                    </h3>
                    <p className="muted" style={{ margin: 0, flex: 1, fontSize: "0.88rem", lineHeight: 2 }}>{f.resume}</p>
                    <p className="meta" style={{ margin: 0 }}>
                      نسخۀ {num(f.revision.version)} · بازبینی {dateFa(f.revision.derniereRevision)} ·{" "}
                      {num(f.phases.length)} فاز · {num(f.procedure.length)} گام
                    </p>
                    <Link href={urlFormulation(f.categorie, f.slug)} className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start", marginTop: 6 }}>
                      مطالعۀ فرمول کامل
                    </Link>
                  </div>
                </article>
              );
            })}
          </div>
        </div>
      </section>
    </main>
  );
}
