import type { CSSProperties } from "react";
import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import Icon from "@/components/Icon";
import JsonLd from "@/components/JsonLd";
import PorteTelechargement from "@/components/PorteTelechargement";
import { alternates, descriptionSeo, titreSeo, SITE_URL } from "@/lib/seo";
import { num, dateFa } from "@/lib/store";
import {
  BASE_DANESHNAMEH,
  BASE_INGREDIENTS_KGB,
  urlCategorieFormulation,
  urlFormulation,
  urlIngredient,
  lireFormulations,
  trouverFormulation,
  coursResumes,
} from "@/lib/encyclopedie";
import type { FormulationKgb } from "@/lib/encyclopedie";

type Params = { categorie: string; slug: string };

/**
 * صفحۀ کامل یک فرمولاسیون — عمیق‌ترین سطح کتابخانۀ (۴).
 *
 * ساختار ثابت تحریری : سربرگ ← خلاصهٔ فنی ← جدول فاز‌ها (با لینک صفحات مواد
 * اولیۀ موجود) ← رویۀ گام‌به‌گام ← کنترل‌های پذیرش ← بخش‌های علمی ← مواد
 * اولیۀ به‌کاررفته ← دوره‌های واقعی مرتبط ← مراجع ← نسخۀ PDF پشت دروازۀ OTP.
 *
 * نکته‌ها :
 *   • دوره‌های مرتبط فقط پس از اعتبارسنجی با کاتالوگ واقعی لینک می‌شوند.
 *   • لینک مواد اولیه فقط برای مواد دارای صفحهٔ منتشرشده ساخته می‌شود.
 *   • PDF از content/encyclopedie/formulation/<slug>.pdf سرو می‌شود و هرگز
 *     عمومی نیست — دروازۀ OTP همان دروازۀ عمومی سایت است (but="download").
 */

export function generateStaticParams(): Params[] {
  return lireFormulations()
    .filter((f) => f.publie)
    .map((f) => ({ categorie: f.categorie, slug: f.slug }));
}

export const dynamicParams = false;

export async function generateMetadata({ params }: { params: Promise<Params> }): Promise<Metadata> {
  const { categorie, slug } = await params;
  const f = trouverFormulation(categorie, slug);
  if (!f) return { title: "فرمول یافت نشد | زیبولوژی" };
  const chemin = urlFormulation(categorie, slug);
  return {
    ...alternates(chemin),
    title: titreSeo(f.seo.title || `${f.titre} | فرمولاسیون مرجع زیبولوژی`),
    description: descriptionSeo(f.seo.description || f.resume),
    openGraph: {
      type: "article",
      locale: "fa_IR",
      url: chemin,
      siteName: "زیبولوژی",
      title: f.seo.title || f.titre,
      description: f.seo.description || f.resume,
    },
  };
}

/* مواد اولیۀ به‌کاررفته با صفحهٔ منتشرشده — برای کارت‌های متقابل. */
function materiauxAvecPage(f: FormulationKgb): Set<string> {
  const slugs = new Set<string>();
  for (const ph of f.phases) for (const i of ph.ingredients) if (i.slug) slugs.add(i.slug);
  return slugs;
}

export default async function PageFormulation({ params }: { params: Promise<Params> }) {
  const { categorie, slug } = await params;
  const f = trouverFormulation(categorie, slug);
  if (!f || !f.publie) notFound();

  const cours = coursResumes(f.coursLies);

  const slugsMateriaux = materiauxAvecPage(f);
  const chemin = urlFormulation(categorie, slug);

  const jsonLd = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: "خانه", item: new URL("/", SITE_URL).toString() },
          { "@type": "ListItem", position: 2, name: "دانشنامۀ تخصصی", item: new URL(BASE_DANESHNAMEH, SITE_URL).toString() },
          { "@type": "ListItem", position: 3, name: "کتابخانۀ فرمولاسیون", item: new URL("/knowledge-base/formulations", SITE_URL).toString() },
          { "@type": "ListItem", position: 4, name: f.categorie, item: new URL(urlCategorieFormulation(categorie), SITE_URL).toString() },
          { "@type": "ListItem", position: 5, name: f.titre, item: new URL(chemin, SITE_URL).toString() },
        ],
      },
      {
        "@type": "TechArticle",
        name: f.titre,
        headline: f.titre,
        description: f.resume,
        inLanguage: "fa-IR",
        url: new URL(chemin, SITE_URL).toString(),
        datePublished: f.revision.publieLe,
        dateModified: f.revision.derniereRevision,
        author: { "@type": "Organization", name: "زیبولوژی", url: SITE_URL },
        publisher: { "@type": "Organization", name: "زیبولوژی", url: SITE_URL },
        articleSection: f.categorie,
        version: f.revision.version,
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
            <Link href={BASE_DANESHNAMEH}>دانشنامۀ تخصصی</Link>
            <span aria-hidden="true">/</span>
            <Link href="/knowledge-base/formulations">کتابخانۀ فرمولاسیون</Link>
            <span aria-hidden="true">/</span>
            <Link href={urlCategorieFormulation(categorie)}>دستۀ {f.categorie}</Link>
            <span aria-hidden="true">/</span>
            <span aria-current="page">{f.titre}</span>
          </nav>

          <p className="eyebrow">فرمول مرجع · نسخۀ {num(f.revision.version)}</p>
          <h1>{f.titre}</h1>
          <p className="lede">{f.sousTitre}</p>

          <p className="badge badge--inverse" style={{ display: "inline-block", marginTop: 10 }}>
            وضعیت تحریر : {f.revision.statut === "revu" ? "بازبینی‌شده" : "پیش‌نویس"} · آخرین بازبینی{" "}
            {dateFa(f.revision.derniereRevision)}
          </p>
        </div>
      </section>

      {/* ------------------------------ خلاصهٔ فنی ------------------------------ */}
      <section className="section">
        <div className="container" style={{ maxWidth: 900 }}>
          <div className="card" style={{ padding: 24 }}>
            <h2 style={{ fontSize: "1.15rem", marginTop: 0 }}>خلاصهٔ فنی</h2>
            <p style={{ marginBottom: 0, lineHeight: 2 }}>{f.resume}</p>
          </div>
        </div>
      </section>

      {/* -------------------------------- فاز‌ها -------------------------------- */}
      <section className="section section--cream" id="fazha">
        <div className="container" style={{ maxWidth: 900 }}>
          <p className="eyebrow">ترکیب</p>
          <h2 style={{ fontSize: "1.35rem" }}>فاز‌بندی و درصد دقیق</h2>

          {f.phases.map((ph) => (
            <div key={ph.nom} className="card" style={{ padding: 20, marginTop: 16 }}>
              <h3 style={{ fontSize: "1.02rem", margin: "0 0 4px" }}>{ph.nom}</h3>
              <p className="muted" style={{ margin: "0 0 12px", fontSize: "0.86rem" }}>{ph.note}</p>
              <div style={{ overflowX: "auto" }}>
                <table className="kgb-table" style={{ width: "100%", borderCollapse: "collapse", fontSize: "0.9rem" }}>
                  <thead>
                    <tr>
                      <th style={th}>ماده</th>
                      <th style={{ ...th, width: 90 }}>درصد</th>
                      <th style={th}>نقش</th>
                    </tr>
                  </thead>
                  <tbody>
                    {ph.ingredients.map((i) => (
                      <tr key={`${ph.nom}-${i.nom}`}>
                        <td style={td}>
                          {i.slug ? (
                            <Link href={urlIngredient(i.slug)} className="kgb-lien-matiere">
                              {i.nom} ↗
                            </Link>
                          ) : (
                            i.nom
                          )}
                        </td>
                        <td dir="ltr" style={{ ...td, textAlign: "center", fontWeight: 600 }}>{i.pourcentage}</td>
                        <td style={td} className="muted">{i.role}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* ------------------------------ رویۀ ساخت ------------------------------ */}
      <section className="section" id="ravesh-sakht">
        <div className="container" style={{ maxWidth: 900 }}>
          <p className="eyebrow">روش کار</p>
          <h2 style={{ fontSize: "1.35rem" }}>رویۀ ساخت گام‌به‌گام</h2>

          <ol style={{ margin: "20px 0 0", paddingRight: 0, listStyle: "none", display: "grid", gap: 14 }}>
            {f.procedure.map((etape) => (
              <li key={etape.etape} className="card" style={{ padding: 18, display: "flex", gap: 14 }}>
                <span className="badge badge--pine" style={{ flexShrink: 0, height: 28, display: "inline-flex", alignItems: "center" }}>
                  {num(etape.etape)}
                </span>
                <div>
                  <h3 style={{ fontSize: "0.98rem", margin: "0 0 6px" }}>{etape.titre}</h3>
                  <p className="muted" style={{ margin: 0, lineHeight: 1.9 }}>{etape.description}</p>
                </div>
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* ---------------------------- کنترل‌های پذیرش ---------------------------- */}
      <section className="section section--cream" id="kontrol">
        <div className="container" style={{ maxWidth: 900 }}>
          <p className="eyebrow">کیفیت</p>
          <h2 style={{ fontSize: "1.35rem" }}>کنترل‌های پذیرش و ثبات</h2>
          <div className="card" style={{ padding: 20, marginTop: 16 }}>
            <ul style={{ margin: 0, paddingRight: 20, display: "grid", gap: 10, lineHeight: 2 }}>
              {f.controles.map((c, idx) => (
                <li key={idx} style={{ display: "flex", gap: 8 }}>
                  <span aria-hidden="true">✓</span>
                  <span>{c}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </section>

      {/* ------------------------------- بخش‌های علمی ------------------------------- */}
      <section className="section" id="bakhshha">
        <div className="container" style={{ maxWidth: 900 }}>
          <p className="eyebrow">تحلیل علمی</p>
          <h2 style={{ fontSize: "1.35rem" }}>متن کامل فرمولاسیون</h2>

          {f.sections.map((sec) => (
            <article key={sec.id} style={{ marginTop: 28 }}>
              <h3 style={{ fontSize: "1.12rem", marginBottom: 10 }}>{sec.titre}</h3>
              {sec.paragraphes.map((p, idx) => (
                <p key={idx} style={{ lineHeight: 2.1, marginBottom: 14 }}>
                  {p}
                </p>
              ))}
            </article>
          ))}
        </div>
      </section>

      {/* -------------------------- مواد اولیه به‌کاررفته -------------------------- */}
      <section className="section section--cream" id="mavade-avaliye">
        <div className="container" style={{ maxWidth: 900 }}>
          <p className="eyebrow">پیوند متقابل</p>
          <h2 style={{ fontSize: "1.35rem" }}>صفحات مواد اولیۀ این فرمول</h2>
          <p className="muted">
            هر مادۀ دارای صفحهٔ علمی، با فیلترها/حفاظت/کیفیت آن در دایرة‌المعارف مواد اولیه
            بررسی شده است.
          </p>
          <div className="grid grid--3" style={{ marginTop: 16 }}>
            {Array.from(slugsMateriaux).map((s) => (
              <Link key={s} href={urlIngredient(s)} className="card kgb-tile" style={{ padding: 16, display: "block" }}>
                <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
                  <Icon name="droplet" size={18} />
                  <span style={{ fontWeight: 700, fontSize: "0.95rem" }}>
                    {/* نام نمایشی از خود فرمول پیدا می‌شود */}
                    {nomAffichageMatiere(f, s)}
                  </span>
                </div>
                <p className="muted" style={{ margin: "8px 0 0", fontSize: "0.82rem" }}>
                  شناسنامهٔ INCI/CAS، ایمنی و کاربرد در دایرة‌المعارف مواد.
                </p>
              </Link>
            ))}
          </div>
          <p className="muted" style={{ marginTop: 14, fontSize: "0.85rem" }}>
            فهرست کامل در <Link href={BASE_INGREDIENTS_KGB}>دایرة‌المعارف مواد اولیه</Link>.
          </p>
        </div>
      </section>

      {/* ---------------------------- دوره‌های مرتبط واقعی ---------------------------- */}
      {cours.length > 0 && (
        <section className="section" id="doreha">
          <div className="container" style={{ maxWidth: 900 }}>
            <p className="eyebrow">آکادمی زیبولوژی</p>
            <h2 style={{ fontSize: "1.35rem" }}>دوره‌های واقعی مرتبط</h2>
            <div className="grid grid--2" style={{ marginTop: 16 }}>
              {cours.map((c) => (
                <article key={c.slug} className="card" style={{ padding: 20, display: "flex", flexDirection: "column", gap: 10 }}>
                  <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
                    <Icon name={c.type === "livre" ? "book" : c.type === "en-ligne" ? "zap" : "video"} size={20} />
                    <h3 style={{ fontSize: "0.98rem", margin: 0, flex: 1, lineHeight: 1.7 }}>
                      <Link href={c.url}>{c.titre}</Link>
                    </h3>
                    <span className="badge badge--line" style={{ flex: "none" }}>
                      {c.type === "livre" ? "کتاب" : c.type === "en-ligne" ? "آنلاین" : "ویدئویی"}
                    </span>
                  </div>
                  {c.resume && (
                    <p className="muted" style={{ margin: 0, flex: 1, fontSize: "0.88rem", lineHeight: 2 }}>{c.resume}</p>
                  )}
                  <Link href={c.url} className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start" }}>
                    {c.type === "livre" ? "رفتن به کتاب" : "رفتن به دوره"}
                  </Link>
                </article>
              ))}
            </div>
            <p className="muted" style={{ marginTop: 12, fontSize: "0.82rem" }}>
              {num(cours.length)} مورد واقعی از کاتالوگ آکادمی و کتابخانۀ زیبولوژی — اعتبارسنجی‌شده
              با slug؛ همهٔ لینک‌ها به صفحات موجود می‌رسند.
            </p>
          </div>
        </section>
      )}

      {/* -------------------------------- مراجع -------------------------------- */}
      <section className="section section--cream" id="maraje">
        <div className="container" style={{ maxWidth: 900 }}>
          <p className="eyebrow">منابع</p>
          <h2 style={{ fontSize: "1.35rem" }}>مراجع مقرراتی و استاندارد</h2>
          <ol style={{ margin: "16px 0 0", paddingRight: 22, display: "grid", gap: 10, lineHeight: 1.9 }}>
            {f.references.map((r, idx) => (
              <li key={idx} style={{ fontSize: "0.9rem" }}>
                <strong>{r.source}</strong>
                {" — "}
                {r.url ? (
                  <a href={r.url} target="_blank" rel="noopener noreferrer" dir="auto">
                    {r.titre}
                  </a>
                ) : (
                  r.titre
                )}
                {r.annee ? ` (${num(r.annee)})` : ""}
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* --------------------------- دروازۀ دانلود PDF --------------------------- */}
      <section className="section">
        <div className="container" style={{ maxWidth: 720 }}>
          <div className="card" style={{ padding: 26 }}>
            <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 8 }}>
              <Icon name="download" size={22} />
              <h2 style={{ fontSize: "1.1rem", margin: 0 }}>نسخۀ PDF این فرمول</h2>
            </div>
            <p className="muted" style={{ marginTop: 0 }}>
              سند چاپی فرمول (فاز‌ها + رویه + کنترل‌ها) پس از تأیید شمارهٔ موبایل با کد پیامکی
              قابل دانلود است. فایل هرگز عمومی نیست و دانلود در آمار دانشنامه ثبت می‌شود.
            </p>
            <PorteTelechargement
              slug={`formulation:${f.slug}`}
              chemin="/api/knowledge/download"
              libelle="دریافت کد و دانلود PDF فرمول"
              intro="شمارهٔ موبایل شما فقط برای تأیید دانلود استفاده می‌شود — نام و ایمیل پرسیده نمی‌شود."
            />
          </div>
        </div>
      </section>
    </main>
  );
}

/* نام فارسی نمایشی ماده از جدول فازها. */
function nomAffichageMatiere(f: FormulationKgb, slug: string): string {
  for (const ph of f.phases) {
    const m = ph.ingredients.find((i) => i.slug === slug);
    if (m) return m.nom;
  }
  return slug;
}

const th: CSSProperties = {
  textAlign: "right",
  padding: "8px 10px",
  borderBottom: "2px solid rgba(0,0,0,.14)",
  fontWeight: 700,
};

const td: CSSProperties = {
  padding: "8px 10px",
  borderBottom: "1px solid rgba(0,0,0,.08)",
  verticalAlign: "top",
};
