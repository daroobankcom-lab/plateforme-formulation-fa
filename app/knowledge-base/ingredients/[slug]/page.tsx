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
  imageCategorieIngredient,
  imageCategorieFormulation,
  liaisonsIngredient,
} from "@/lib/encyclopedie";

type Params = { slug: string };

/**
 * برگۀ علمی یک مادۀ اولیه (سطح ۳ دایرة‌المعارف) — بازطراحی ۱۴۰۵/۰۸.
 *
 * ساختار : سربرگ دوستونی (معرفی + کارت «دریافت PDF» در همان بالای صفحه، با
 * تصویر دسته) ← فهرست صفحه ← شناسنامهٔ ماده (کاشی‌های داده) ← متن علمی ←
 * ارزیابی‌های ایمنی (CIR/EWG/نگرانی‌ها/مقررات/سازگاری) ← فرمول‌های مرجعِ
 * حاوی ماده (کارت‌های تصویری) ← دوره‌ها و کتاب‌های مرتبط ← مراجع.
 *
 * قواعد تحریر:
 *   • نتیجه‌گیری CIR هرگز با تفسیر ترکیب نمی‌شود — بلوک مستقل نقل قلمی است.
 *   • امتیاز EWG بدون تاریخ تأیید و منبع هرگز نمایش داده نمی‌شود.
 *   • دروازۀ OTP دانلود PDF عمداً در سربرگ است (خواست صریح محصول)؛ در
 *     @media print مخفی می‌شود.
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
  const imageCat = imageCategorieIngredient(m.categories[0]);
  const titreFa = m.synonymes.find((s) => /[\u0600-\u06FF]/.test(s)) ?? m.inci;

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

  return (
    <main className="kgb-page">
      <JsonLd data={jsonLd} />

      {/* ---------------- سربرگ دوستونی : معرفی + کارت PDF ---------------- */}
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

          <div className="kgb-dhero">
            <div className="kgb-dhero__text">
              <p className="eyebrow">
                {cats.map((c) => c.titre).join(" · ") || "مادۀ اولیه"} · نسخۀ {num(m.revision.version)}
              </p>
              <h1>{titreFa}</h1>
              <p className="kgb-dinci" dir="ltr">{m.inci}</p>
              <p className="lede">{m.seo.description}</p>

              <div className="kgb-stats">
                <span className="kgb-stat" dir="ltr">
                  <Icon name="search" size={15} /> CAS {m.cas}
                </span>
                {m.ec ? (
                  <span className="kgb-stat" dir="ltr">
                    <Icon name="file-text" size={15} /> EC {m.ec}
                  </span>
                ) : null}
                <span className="kgb-stat">
                  <Icon name="check" size={15} /> CIR : {m.cir.statut === "revu" ? "بررسی‌شده" : "بررسی‌نشده"}
                </span>
                <span className="kgb-stat">
                  <Icon name="star" size={15} /> {m.ewg?.score ? `EWG ${m.ewg.score} از 10` : "EWG بدون امتیاز"}
                </span>
                <span className="kgb-stat">
                  <Icon name="calendar" size={15} /> بازبینی {dateFa(m.revision.derniereRevision)}
                </span>
              </div>
            </div>

            {/* کارت اقدام : دریافت PDF — همان بالای صفحه */}
            <aside className="kgb-dcard">
              <div className="kgb-dcard__media">
                {imageCat ? (
                  <img src={imageCat} alt="" aria-hidden="true" width={720} height={400} fetchPriority="high" decoding="async" />
                ) : (
                  <span className="kgb-ph" aria-hidden="true">
                    <Icon name="flask" size={34} />
                  </span>
                )}
                {cats[0] ? <span className="kgb-dcard__tag">{cats[0].titre}</span> : null}
              </div>
              <div className="kgb-dcard__body">
                <p className="kgb-dcard__eyebrow">نسخۀ چاپی</p>
                <h2 className="kgb-dcard__titre">دریافت PDF این برگهٔ علمی</h2>
                <p className="kgb-dcard__txt">
                  سند چاپی کامل ماده (شناسنامه + متن علمی + منابع) پس از تأیید با کد یک‌بارمصرف
                  قابل دانلود است.
                </p>
                <PorteTelechargement
                  slug={`ingredient:${m.slug}`}
                  chemin="/api/knowledge/download"
                  libelle="دریافت کد و دانلود PDF برگهٔ ماده"
                  intro="شمارهٔ موبایل یا ایمیل شما فقط برای تأیید دانلود استفاده می‌شود — نام پرسیده نمی‌شود."
                />
              </div>
            </aside>
          </div>
        </div>
      </section>

      {/* ------------------------------ فهرست صفحه ------------------------------ */}
      <nav className="kgb-toc" aria-label="فهرست این صفحه">
        <div className="container">
          <Link href="#shenasname">شناسنامهٔ ماده</Link>
          <Link href="#matn">متن علمی</Link>
          <Link href="#imeni">ایمنی و مقررات</Link>
          {formulationsLiees.length > 0 ? <Link href="#formule-ha">فرمول‌های مرجع</Link> : null}
          {cours.length > 0 ? <Link href="#doreha">دوره‌ها و کتاب‌ها</Link> : null}
          <Link href="#maraje">مراجع</Link>
        </div>
      </nav>

      {/* ------------------------------- شناسنامه ------------------------------- */}
      <section className="section" id="shenasname">
        <div className="container" style={{ maxWidth: 940 }}>
          <p className="eyebrow">شناسنامهٔ ماده</p>
          <h2 className="kgb-h2">داده‌های ثبت (INCI، CAS، ساختار)</h2>

          <div className="kgb-idgrid">
            <div className="kgb-idtile">
              <span className="kgb-idtile__k">نام INCI</span>
              <span className="kgb-idtile__v" dir="ltr">{m.inci}</span>
            </div>
            <div className="kgb-idtile">
              <span className="kgb-idtile__k">شمارهٔ ثبت CAS</span>
              <span className="kgb-idtile__v" dir="ltr">{m.cas}</span>
            </div>
            {m.ec ? (
              <div className="kgb-idtile">
                <span className="kgb-idtile__k">شمارهٔ EC</span>
                <span className="kgb-idtile__v" dir="ltr">{m.ec}</span>
              </div>
            ) : null}
            {m.nomSystematique ? (
              <div className="kgb-idtile kgb-idtile--wide">
                <span className="kgb-idtile__k">نام سیستماتیک</span>
                <span className="kgb-idtile__v kgb-idtile__v--sm" dir="ltr">{m.nomSystematique}</span>
              </div>
            ) : null}
            {m.formule || m.poidsMolaire ? (
              <div className="kgb-idtile">
                <span className="kgb-idtile__k">فرمول / وزن مولی</span>
                <span className="kgb-idtile__v" dir="ltr">
                  {m.formule}
                  {m.formule && m.poidsMolaire ? " — " : ""}
                  {m.poidsMolaire}
                </span>
              </div>
            ) : null}
          </div>

          <div className="grid grid--2" style={{ marginTop: 16, gap: 16 }}>
            <div className="card kgb-chipcard">
              <h3 className="kgb-chipcard__titre">مترادف‌ها و نام‌های دیگر</h3>
              <p className="kgb-chipcard__list">
                {m.synonymes.map((s) => (
                  <span key={s} className="badge badge--line kgb-chipcard__badge">{s}</span>
                ))}
              </p>
            </div>
            <div className="card kgb-chipcard">
              <h3 className="kgb-chipcard__titre">نقش‌های کاربردی</h3>
              <p className="kgb-chipcard__list">
                {m.fonctions.map((f) => (
                  <span key={f} className="badge badge--pine kgb-chipcard__badge">{f}</span>
                ))}
              </p>
            </div>
          </div>

          {m.proprietes && Object.keys(m.proprietes).length > 0 && (
            <div className="card kgb-props">
              <h3 className="kgb-props__titre">خواص کلیدی</h3>
              <div className="kgb-tablwrap">
                <table className="kgb-tabl kgb-tabl--kv">
                  <tbody>
                    {Object.entries(m.proprietes).map(([k, v]) => (
                      <tr key={k}>
                        <th className="kgb-tabl__key">{k}</th>
                        <td>{v}</td>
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
      <section className="section section--cream" id="matn">
        <div className="container" style={{ maxWidth: 940 }}>
          <p className="eyebrow">متن علمی</p>
          <h2 className="kgb-h2">برگهٔ کامل مادۀ اولیه</h2>

          {m.sections.map((sec) => (
            <article key={sec.id} className="kgb-prose">
              <h3 className="kgb-prose__titre">{sec.titre}</h3>
              {sec.paragraphes.map((p, idx) => (
                <p key={idx} className="kgb-prose__p">
                  {p}
                </p>
              ))}
            </article>
          ))}
        </div>
      </section>

      {/* ---------------------- نگرانی‌ها / CIR / EWG (مستقل) ---------------------- */}
      <section className="section" id="imeni">
        <div className="container" style={{ maxWidth: 940 }}>
          <p className="eyebrow">ارزیابی‌های ایمنی — بدون تفسیر</p>
          <h2 className="kgb-h2">ایمنی، CIR و EWG</h2>

          <div className="grid grid--2" style={{ marginTop: 20, gap: 16 }}>
            {/* بلوک CIR — نتیجه‌گیری متن‌به‌متن، جدان از متن فارسی صفحه */}
            <div className="card kgb-cir">
              <div className="kgb-cir__head">
                <span className={`kgb-pill ${m.cir.statut === "revu" ? "kgb-pill--ok" : "kgb-pill--mute"}`}>
                  {m.cir.statut === "revu" ? "بررسی‌شده" : "بررسی‌نشده"}
                </span>
                <h3 className="kgb-cir__titre">نتیجه‌گیری CIR (مؤسسۀ مرور ایمنی مواد آرایشی آمریکا)</h3>
              </div>
              {m.cir.date ? <p className="kgb-cir__date">مرتبط با سند {m.cir.date}</p> : null}
              <blockquote className="kgb-cir__quote" dir="ltr">
                {m.cir.conclusion}
              </blockquote>
              {m.cir.url ? (
                <p className="kgb-cir__lien">
                  <a href={m.cir.url} target="_blank" rel="noopener noreferrer">سند اصلی ↗</a>
                </p>
              ) : null}
            </div>

            {/* بلوک EWG — امتیاز فقط با منبع و تاریخ */}
            <div className="card kgb-ewg">
              <h3 className="kgb-ewg__titre">امتیاز EWG (پایگاه Skin Deep)</h3>
              {m.ewg?.score ? (
                <>
                  <div className="kgb-ewg__score">
                    <span className={`kgb-ewg__n ${scoreClasse(m.ewg.score)}`}>{m.ewg.score}</span>
                    <span className="kgb-ewg__sur">از 10</span>
                  </div>
                  <p className="kgb-ewg__meta">
                    آخرین راستی‌آزمایی : {dateFa(m.ewg.derniereVerification ?? m.revision.derniereRevision)}
                    {m.ewg.url ? (
                      <>
                        {" · "}
                        <a href={m.ewg.url} target="_blank" rel="noopener noreferrer">صفحهٔ بررسی‌شده ↗</a>
                      </>
                    ) : null}
                  </p>
                </>
              ) : (
                <p className="kgb-ewg__meta kgb-ewg__meta--vide">این ماده در این نسخه «بدون امتیاز» است — تأیید مستقل از پایگاه EWG هنوز انجام نشده است.</p>
              )}
              <p className="kgb-ewg__note">امتیاز بدون منبع و تاریخ درج نمی‌شود؛ نحوۀ خوانش در متن علمی همین صفحه آمده است.</p>
            </div>
          </div>

          {m.concerns && m.concerns.length > 0 && (
            <div className="card kgb-concerns">
              <h3 className="kgb-concerns__titre">نگرانی‌های ثبت‌شده (خطر ذاتی، جدا از ریسک مواجهه)</h3>
              <ul className="kgb-concerns__list">
                {m.concerns.map((c, idx) => (
                  <li key={idx}>{c}</li>
                ))}
              </ul>
            </div>
          )}

          {/* وضعیت مقرراتی */}
          {m.reglementation && Object.keys(m.reglementation).length > 0 && (
            <div className="card kgb-props">
              <h3 className="kgb-props__titre">وضعیت مقرراتی</h3>
              <div className="kgb-tablwrap">
                <table className="kgb-tabl kgb-tabl--kv">
                  <tbody>
                    {Object.entries(m.reglementation).map(([k, v]) => (
                      <tr key={k}>
                        <th className="kgb-tabl__key">{k}</th>
                        <td>{v}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}

          {/* ناسازگاری‌ها و نکات فرایندی */}
          {m.compatibilite && m.compatibilite.length > 0 && (
            <ul className="kgb-checks">
              {m.compatibilite.map((c, idx) => (
                <li key={idx} className="kgb-check">
                  <span className="kgb-check__icon" aria-hidden="true">
                    <Icon name="check" size={15} />
                  </span>
                  <span>{c}</span>
                </li>
              ))}
            </ul>
          )}
        </div>
      </section>

      {/* ---------------------- فرمول‌های مرجعِ حاوی این ماده ---------------------- */}
      {formulationsLiees.length > 0 && (
        <section className="section section--cream" id="formule-ha">
          <div className="container" style={{ maxWidth: 940 }}>
            <p className="eyebrow">پیوند متقابل</p>
            <h2 className="kgb-h2">فرمول‌های مرجع حاوی این ماده</h2>
            <div className="grid grid--2" style={{ marginTop: 20 }}>
              {formulationsLiees.map((f) => {
                const img = imageCategorieFormulation(f.categorie);
                return (
                  <Link key={f.slug} href={urlFormulation(f.categorie, f.slug)} className="kgb-matform card kgb-tile">
                    <span className="kgb-matform__media">
                      {img ? (
                        <img src={img} alt="" aria-hidden="true" loading="lazy" decoding="async" width={720} height={400} />
                      ) : (
                        <span className="kgb-ph" aria-hidden="true">
                          <Icon name="flask" size={26} />
                        </span>
                      )}
                    </span>
                    <span className="kgb-matform__body">
                      <span className="kgb-matform__titre">{f.titre}</span>
                      <span className="kgb-matform__txt">{f.resume}</span>
                      <span className="kgb-matform__lien">مطالعۀ فرمول کامل ←</span>
                    </span>
                  </Link>
                );
              })}
            </div>
          </div>
        </section>
      )}

      {/* ---------------------------- دوره‌ها و کتاب‌های مرتبط ---------------------------- */}
      {cours.length > 0 && (
        <section className="section" id="doreha">
          <div className="container" style={{ maxWidth: 940 }}>
            <p className="eyebrow">آکادمی زیبولوژی</p>
            <h2 className="kgb-h2">دوره‌ها و کتاب‌های مرتبط</h2>
            <div className="grid grid--2" style={{ marginTop: 20 }}>
              {cours.map((c) => (
                <article key={c.slug} className="card kgb-liaison">
                  <div className="kgb-liaison__head">
                    <span className="kgb-liaison__icon" aria-hidden="true">
                      <Icon name={c.type === "livre" ? "book" : c.type === "en-ligne" ? "zap" : c.type === "presentiel" ? "map-pin" : "video"} size={20} />
                    </span>
                    <h3 className="kgb-liaison__titre">
                      <Link href={c.url}>{c.titre}</Link>
                    </h3>
                    <span className="badge badge--line kgb-liaison__badge">
                      {c.type === "livre" ? "کتاب" : c.type === "en-ligne" ? "آنلاین" : c.type === "presentiel" ? "حضوری" : "ویدئویی"}
                    </span>
                  </div>
                  {c.resume ? <p className="kgb-liaison__txt">{c.resume}</p> : null}
                  <Link href={c.url} className="btn btn--primary btn--sm kgb-liaison__cta">
                    {c.type === "livre" ? "رفتن به کتاب" : c.type === "presentiel" ? "مشاهدهٔ کارگاه" : "رفتن به دوره"}
                  </Link>
                </article>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* -------------------------------- مراجع -------------------------------- */}
      <section className="section section--cream" id="maraje">
        <div className="container" style={{ maxWidth: 940 }}>
          <p className="eyebrow">منابع</p>
          <h2 className="kgb-h2">مراجع ایمنی، مقررات و استاندارد</h2>
          <ol className="kgb-refs">
            {m.references.map((r, idx) => (
              <li key={idx} className="kgb-ref">
                <span className="kgb-ref__src">{r.source}</span>
                <span className="kgb-ref__txt">
                  {r.url ? (
                    <a href={r.url} target="_blank" rel="noopener noreferrer" dir="auto">
                      {r.titre} ↗
                    </a>
                  ) : (
                    r.titre
                  )}
                  {r.annee ? ` (${num(r.annee)})` : ""}
                </span>
              </li>
            ))}
          </ol>
        </div>
      </section>
    </main>
  );
}

/* کلاس رنگی امتیاز EWG : سبز (0-2) · کهربایی (3-6) · خاکی (7+). */
function scoreClasse(score: string): string {
  const n = Number(score);
  if (Number.isNaN(n)) return "";
  if (n <= 2) return "kgb-ewg__n--ok";
  if (n <= 6) return "kgb-ewg__n--moyen";
  return "kgb-ewg__n--eleve";
}
