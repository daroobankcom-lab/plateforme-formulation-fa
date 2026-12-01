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
  urlIngredient,
  urlFormulation,
  lireIngredients,
  trouverIngredient,
  lireFormulations,
  lireCategoriesIngredients,
  coursResumes,
  liaisonsIngredient,
} from "@/lib/encyclopedie";

type Params = { slug: string };

/**
 * برگۀ علمی یک مادۀ اولیه (سطح ۳ دایرة‌المعارف).
 *
 * ساختار ثابت تحریر : سربرگ ← شناسنامه (INCI/CAS/EC/فرمول/وزن/مترادف‌ها) ←
 * خواص ← متن علمی کامل ← نگرانی‌ها ← بلوک CIR (نتیجه‌گیری متن‌به‌متن،
 * جدا از تفسیر) ← بلوک EWG (امتیاز فقط با منبع+تاریخ) ← وضعیت مقرراتی ←
 * ناسازگاری‌ها ← فرمول‌های مرجعِ حاوی مادۀ ← دوره‌های واقعی ← مراجع ← PDF.
 *
 * قواعد تحریر:
 *   • نتیجه‌گیری CIR هرگز با تفسیر ترکیب نمی‌شود — بلوک مستقل نقل قلمی است.
 *   • امتیاز EWG بدون تاریخ تأیید و منبع هرگز نمایش داده نمی‌شود.
 */

export function generateStaticParams(): Params[] {
  return lireIngredients().filter((i) => i.publie).map((i) => ({ slug: i.slug }));
}

export const dynamicParams = false;

export async function generateMetadata({ params }: { params: Promise<Params> }): Promise<Metadata> {
  const { slug } = await params;
  const m = trouverIngredient(slug);
  if (!m) return { title: "مادهٔ یافت نشد | زیبولوژی" };
  const chemin = urlIngredient(slug);
  return {
    ...alternates(chemin),
    title: titreSeo(m.seo.title || `${m.inci} — شناسنامهٔ مادۀ اولیه | زیبولوژی`),
    description: descriptionSeo(m.seo.description),
    openGraph: { type: "article", locale: "fa_IR", url: chemin, siteName: "زیبولوژی", title: m.seo.title || m.inci, description: m.seo.description },
  };
}

export default async function PageIngredient({ params }: { params: Promise<Params> }) {
  const { slug } = await params;
  const m = trouverIngredient(slug);
  if (!m || !m.publie) notFound();

  const chemin = urlIngredient(slug);
  const cats = lireCategoriesIngredients().filter((c) => m.categories.includes(c.slug));
  const cours = liaisonsIngredient(m);

  // فرمول‌های مرجعی که این ماده در فازهایشان حاضر است.
  const formulationsLiees = lireFormulations().filter(
    (f) =>
      f.publie &&
      f.phases.some((ph) => ph.ingredients.some((i) => i.slug === slug)),
  );

  const jsonLd = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: "خانه", item: new URL("/", SITE_URL).toString() },
          { "@type": "ListItem", position: 2, name: "دانشنامۀ تخصصی", item: new URL(BASE_DANESHNAMEH, SITE_URL).toString() },
          { "@type": "ListItem", position: 3, name: "مواد اولیه", item: new URL(BASE_INGREDIENTS_KGB, SITE_URL).toString() },
          { "@type": "ListItem", position: 4, name: m.inci, item: new URL(chemin, SITE_URL).toString() },
        ],
      },
      {
        "@type": "TechArticle",
        name: `${m.inci} — شناسنامهٔ مادۀ اولیه`,
        description: m.seo.description,
        inLanguage: "fa-IR",
        url: new URL(chemin, SITE_URL).toString(),
        datePublished: m.revision.publieLe,
        dateModified: m.revision.derniereRevision,
        author: { "@type": "Organization", name: "زیبولوژی", url: SITE_URL },
        publisher: { "@type": "Organization", name: "زیبولوژی", url: SITE_URL },
        version: m.revision.version,
        about: { "@type": "ChemicalSubstance", name: m.inci, identifier: m.cas },
      },
    ],
  };

  const titreFa = m.synonymes.find((s) => /[\u0600-\u06FF]/.test(s)) ?? m.inci;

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
            <Link href={BASE_INGREDIENTS_KGB}>مواد اولیه</Link>
            <span aria-hidden="true">/</span>
            <span aria-current="page">{titreFa}</span>
          </nav>

          <p className="eyebrow">
            {cats.map((c) => c.titre).join(" · ") || "مادۀ اولیه"} · نسخۀ {num(m.revision.version)}
          </p>
          <h1>
            {titreFa} <span dir="ltr" style={{ opacity: 0.85 }}>({m.inci})</span>
          </h1>
          <p className="lede">{m.seo.description}</p>

          <p className="badge badge--inverse" style={{ display: "inline-block", marginTop: 10 }}>
            وضعیت تحریر : {m.revision.statut === "revu" ? "بازبینی‌شده" : "پیش‌نویس"} · بازبینی{" "}
            {dateFa(m.revision.derniereRevision)}
          </p>
        </div>
      </section>

      {/* ------------------------------- شناسنامه ------------------------------- */}
      <section className="section">
        <div className="container" style={{ maxWidth: 940 }}>
          <p className="eyebrow">شناسنامهٔ ماده</p>
          <h2 style={{ fontSize: "1.3rem" }}>داده‌های ثبت (INCI، CAS، ساختار)</h2>

          <div className="grid grid--2" style={{ marginTop: 16, gap: 16 }}>
            <div className="card" style={{ padding: 20 }}>
              <dl style={{ margin: 0, display: "grid", gap: 12 }}>
                <div>
                  <dt className="muted" style={{ fontSize: "0.8rem" }}>نام INCI</dt>
                  <dd dir="ltr" style={{ margin: 0, textAlign: "left", fontWeight: 700 }}>{m.inci}</dd>
                </div>
                <div>
                  <dt className="muted" style={{ fontSize: "0.8rem" }}>شمارهٔ ثبت CAS</dt>
                  <dd dir="ltr" style={{ margin: 0, textAlign: "left", fontWeight: 700 }}>{m.cas}</dd>
                </div>
                {m.ec && (
                  <div>
                    <dt className="muted" style={{ fontSize: "0.8rem" }}>شمارهٔ EC</dt>
                    <dd dir="ltr" style={{ margin: 0, textAlign: "left", fontWeight: 700 }}>{m.ec}</dd>
                  </div>
                )}
                {m.nomSystematique && (
                  <div>
                    <dt className="muted" style={{ fontSize: "0.8rem" }}>نام سیستماتیک</dt>
                    <dd dir="ltr" style={{ margin: 0, textAlign: "left", fontSize: "0.86rem" }}>{m.nomSystematique}</dd>
                  </div>
                )}
                {(m.formule || m.poidsMolaire) && (
                  <div>
                    <dt className="muted" style={{ fontSize: "0.8rem" }}>فرمول / وزن مولی</dt>
                    <dd dir="ltr" style={{ margin: 0, textAlign: "left", fontWeight: 600 }}>
                      {m.formule}
                      {m.formule && m.poidsMolaire ? " — " : ""}
                      {m.poidsMolaire}
                    </dd>
                  </div>
                )}
              </dl>
            </div>

            <div className="card" style={{ padding: 20, display: "flex", flexDirection: "column", gap: 14 }}>
              <div>
                <h3 style={{ fontSize: "0.95rem", margin: "0 0 8px" }}>مترادف‌ها</h3>
                <p style={{ margin: 0, lineHeight: 2 }}>
                  {m.synonymes.map((s) => (
                    <span key={s} className="badge badge--line" style={{ marginInlineEnd: 6, display: "inline-block", fontSize: "0.78rem" }}>
                      {s}
                    </span>
                  ))}
                </p>
              </div>
              <div>
                <h3 style={{ fontSize: "0.95rem", margin: "0 0 8px" }}>نقش‌های کاربردی</h3>
                <p style={{ margin: 0 }}>
                  {m.fonctions.map((f) => (
                    <span key={f} className="badge badge--pine" style={{ marginInlineEnd: 6, display: "inline-block", fontSize: "0.78rem" }}>
                      {f}
                    </span>
                  ))}
                </p>
              </div>
            </div>
          </div>

          {m.proprietes && Object.keys(m.proprietes).length > 0 && (
            <div className="card" style={{ padding: 20, marginTop: 16 }}>
              <h3 style={{ fontSize: "0.95rem", margin: "0 0 10px" }}>خواص کلیدی</h3>
              <div style={{ overflowX: "auto" }}>
                <table style={{ width: "100%", borderCollapse: "collapse", fontSize: "0.9rem" }}>
                  <tbody>
                    {Object.entries(m.proprietes).map(([k, v]) => (
                      <tr key={k}>
                        <th style={thProp}>{k}</th>
                        <td style={tdProp}>{v}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}
        </div>
      </section>

      {/* ------------------------------ متن علمی ------------------------------ */}
      <section className="section section--cream">
        <div className="container" style={{ maxWidth: 900 }}>
          <p className="eyebrow">متن علمی</p>
          <h2 style={{ fontSize: "1.3rem" }}>برگهٔ کامل مادهٔ اولیه</h2>

          {m.sections.map((sec) => (
            <article key={sec.id} style={{ marginTop: 26 }}>
              <h3 style={{ fontSize: "1.1rem", marginBottom: 10 }}>{sec.titre}</h3>
              {sec.paragraphes.map((p, idx) => (
                <p key={idx} style={{ lineHeight: 2.1, marginBottom: 14 }}>
                  {p}
                </p>
              ))}
            </article>
          ))}
        </div>
      </section>

      {/* ---------------------- نگرانی‌ها / CIR / EWG (مستقل) ---------------------- */}
      <section className="section">
        <div className="container" style={{ maxWidth: 900 }}>
          <p className="eyebrow">ارزیابی‌های ایمنی — بدون تفسیر</p>
          <h2 style={{ fontSize: "1.3rem" }}>نگرانی‌ها، CIR و EWG</h2>

          {m.concerns && m.concerns.length > 0 && (
            <div className="card" style={{ padding: 20, marginTop: 16 }}>
              <h3 style={{ fontSize: "1rem", margin: "0 0 10px" }}>نگرانی‌های ثبت‌شده (خطر ذاتی، جدا از ریسک مواجهه)</h3>
              <ul style={{ margin: 0, paddingRight: 20, display: "grid", gap: 8, lineHeight: 1.9 }}>
                {m.concerns.map((c, idx) => (
                  <li key={idx} style={{ fontSize: "0.92rem" }}>{c}</li>
                ))}
              </ul>
            </div>
          )}

          {/* بلوک CIR — نتیجه‌گیری متن‌به‌متن، جدان از متن فارسی صفحه */}
          <div className="card" style={{ padding: 20, marginTop: 16, borderInlineStart: "4px solid var(--color-pine, #2c6e63)" }}>
            <h3 style={{ fontSize: "1rem", margin: "0 0 8px", display: "flex", alignItems: "center", gap: 8 }}>
              <Icon name="check" size={18} />
              نتیجه‌گیری CIR (مؤسسۀ مرور ایمنی مواد آرایشی آمریکا)
            </h3>
            <p className="muted" style={{ margin: "0 0 10px", fontSize: "0.86rem" }}>
              وضعیت : {m.cir.statut === "revu" ? "بررسی‌شده" : "بررسی‌نشده توسط CIR"}
              {m.cir.date ? ` · مرتبط با سند ${m.cir.date}` : ""}
            </p>
            <blockquote
              dir="ltr"
              style={{
                margin: 0,
                padding: "12px 16px",
                background: "rgba(0,0,0,.04)",
                borderRadius: 8,
                fontFamily: "var(--font-mono, monospace)",
                fontSize: "0.82rem",
                lineHeight: 1.8,
              }}
            >
              {m.cir.conclusion}
            </blockquote>
            {m.cir.url && (
              <p style={{ margin: "10px 0 0", fontSize: "0.8rem" }}>
                <a href={m.cir.url} target="_blank" rel="noopener noreferrer">
                  سند اصلی ↗
                </a>
              </p>
            )}
          </div>

          {/* بلوک EWG — امتیاز فقط با منبع و تاریخ */}
          <div className="card" style={{ padding: 20, marginTop: 16 }}>
            <h3 style={{ fontSize: "1rem", margin: "0 0 10px" }}>امتیاز EWG (پایگاه Skin Deep)</h3>
            {m.ewg?.score ? (
              <p style={{ margin: 0, lineHeight: 2 }}>
                <span className="badge badge--pine" style={{ fontSize: "0.9rem" }}>
                  امتیاز {m.ewg.score} از 10
                </span>
                {" — "}
                آخرین راستی‌آزمایی : {dateFa(m.ewg.derniereVerification ?? m.revision.derniereRevision)}
                {m.ewg.url && (
                  <>
                    {" · "}
                    <a href={m.ewg.url} target="_blank" rel="noopener noreferrer">
                      صفحهٔ بررسی‌شده ↗
                    </a>
                  </>
                )}
                <span className="muted" style={{ display: "block", marginTop: 6, fontSize: "0.84rem" }}>
                  امتیاز بدون منبع و تاریخ درج نمی‌شود؛ نحوۀ خوانش در متن علمی همین صفحه آمده است.
                </span>
              </p>
            ) : (
              <p className="muted" style={{ margin: 0 }}>
                این ماده در این نسخه «بدون امتیاز» است — تأیید مستقل از پایگاه EWG هنوز انجام نشده است.
              </p>
            )}
          </div>

          {/* وضعیت مقرراتی */}
          {m.reglementation && Object.keys(m.reglementation).length > 0 && (
            <div className="card" style={{ padding: 20, marginTop: 16 }}>
              <h3 style={{ fontSize: "1rem", margin: "0 0 10px" }}>وضعیت مقرراتی</h3>
              <dl style={{ margin: 0, display: "grid", gap: 10 }}>
                {Object.entries(m.reglementation).map(([k, v]) => (
                  <div key={k} style={{ display: "grid", gridTemplateColumns: "170px 1fr", gap: 10 }}>
                    <dt style={{ fontWeight: 700, fontSize: "0.88rem" }}>{k}</dt>
                    <dd style={{ margin: 0, fontSize: "0.88rem", lineHeight: 1.9 }}>{v}</dd>
                  </div>
                ))}
              </dl>
            </div>
          )}

          {/* ناسازگاری‌ها و نکات فرایندی */}
          {m.compatibilite && m.compatibilite.length > 0 && (
            <div className="card" style={{ padding: 20, marginTop: 16 }}>
              <h3 style={{ fontSize: "1rem", margin: "0 0 10px" }}>سازگاری‌ها و نکات فرایندی</h3>
              <ul style={{ margin: 0, paddingRight: 20, display: "grid", gap: 8, lineHeight: 1.9 }}>
                {m.compatibilite.map((c, idx) => (
                  <li key={idx} style={{ fontSize: "0.92rem" }}>{c}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      </section>

      {/* ---------------------- فرمول‌های مرجعِ حاوی این ماده ---------------------- */}
      {formulationsLiees.length > 0 && (
        <section className="section section--cream">
          <div className="container" style={{ maxWidth: 900 }}>
            <p className="eyebrow">پیوند متقابل</p>
            <h2 style={{ fontSize: "1.3rem" }}>فرمول‌های مرجع حاوی این ماده</h2>
            <div className="grid grid--2" style={{ marginTop: 16 }}>
              {formulationsLiees.map((f) => (
                <article key={f.slug} className="card" style={{ padding: 20, display: "flex", flexDirection: "column", gap: 8 }}>
                  <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
                    <Icon name="flask" size={18} />
                    <h3 style={{ fontSize: "0.98rem", margin: 0 }}>
                      <Link href={urlFormulation(f.categorie, f.slug)}>{f.titre}</Link>
                    </h3>
                  </div>
                  <p className="muted" style={{ margin: 0, flex: 1, fontSize: "0.86rem" }}>{f.resume}</p>
                </article>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* ---------------------------- دوره‌های مرتبط واقعی ---------------------------- */}
      {cours.length > 0 && (
        <section className="section">
          <div className="container" style={{ maxWidth: 900 }}>
            <p className="eyebrow">آکادمی زیبولوژی</p>
            <h2 style={{ fontSize: "1.3rem" }}>دوره‌ها و کتاب‌های مرتبط</h2>
            <div className="grid grid--2" style={{ marginTop: 16 }}>
              {cours.map((c) => (
                <article key={c.slug} className="card" style={{ padding: 20, display: "flex", flexDirection: "column", gap: 8 }}>
                  <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
                    <Icon name={c.type === "livre" ? "book" : c.type === "en-ligne" ? "zap" : c.type === "presentiel" ? "map-pin" : "video"} size={18} />
                    <h3 style={{ fontSize: "0.98rem", margin: 0, flex: 1, lineHeight: 1.7 }}>
                      <Link href={c.url}>{c.titre}</Link>
                    </h3>
                    <span className="badge badge--line" style={{ flex: "none" }}>
                      {c.type === "livre" ? "کتاب" : c.type === "en-ligne" ? "آنلاین" : c.type === "presentiel" ? "حضوری" : "ویدئویی"}
                    </span>
                  </div>
                  {c.resume && <p className="muted" style={{ margin: 0, fontSize: "0.86rem", lineHeight: 2 }}>{c.resume}</p>}
                </article>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* -------------------------------- مراجع -------------------------------- */}
      <section className="section section--cream">
        <div className="container" style={{ maxWidth: 900 }}>
          <p className="eyebrow">منابع</p>
          <h2 style={{ fontSize: "1.3rem" }}>مراجع ایمنی، مقررات و استاندارد</h2>
          <ol style={{ margin: "16px 0 0", paddingRight: 22, display: "grid", gap: 10, lineHeight: 1.9 }}>
            {m.references.map((r, idx) => (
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
              <h2 style={{ fontSize: "1.1rem", margin: 0 }}>نسخۀ PDF این برگهٔ علمی</h2>
            </div>
            <p className="muted" style={{ marginTop: 0 }}>
              سند چاپی کامل ماده (شناسنامه + متن علمی + منابع) پس از تأیید شمارهٔ موبایل با کد
              پیامکی قابل دانلود است. فایل هرگز عمومی نیست و دانلود در آمار دانشنامه ثبت می‌شود.
            </p>
            <PorteTelechargement
              slug={`ingredient:${m.slug}`}
              chemin="/api/knowledge/download"
              libelle="دریافت کد و دانلود PDF برگهٔ ماده"
              intro="شمارهٔ موبایل شما فقط برای تأیید دانلود استفاده می‌شود — نام و ایمیل پرسیده نمی‌شود."
            />
          </div>
        </div>
      </section>
    </main>
  );
}

const thProp: CSSProperties = {
  textAlign: "right",
  padding: "8px 12px",
  borderBottom: "1px solid rgba(0,0,0,.08)",
  fontWeight: 700,
  width: 180,
  verticalAlign: "top",
};

const tdProp: CSSProperties = {
  padding: "8px 12px",
  borderBottom: "1px solid rgba(0,0,0,.08)",
  verticalAlign: "top",
};
