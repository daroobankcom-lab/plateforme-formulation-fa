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
  lireIngredients,
  lireCategoriesFormulations,
  trouverFormulation,
  imageCategorieFormulation,
  imageCategorieIngredient,
  liaisonsFormulation,
} from "@/lib/encyclopedie";
import type { FormulationKgb } from "@/lib/encyclopedie";

type Params = { categorie: string; slug: string };

/**
 * صفحۀ کامل یک فرمولاسیون — عمیق‌ترین سطح کتابخانۀ (۴) — بازطراحی ۱۴۰۵/۰۸.
 *
 * ساختار : سربرگِ دوستونی (معرفی + کارت «دریافت PDF» در همان بالای صفحه)
 * ← فهرست صفحه ← خلاصهٔ فنی ← فاز‌بندی (کارت هر فاز) ← رویۀ گام‌به‌گام
 * (خط زمان) ← کنترل‌های پذیرش ← متن کامل ← مواد اولیۀ به‌کاررفته (کارت‌های
 * تصویری) ← دوره‌ها و کتاب‌های مرتبط ← مراجع.
 *
 * نکته‌ها :
 *   • دروازۀ OTP دانلود PDF عمداً در سربرگ است — کاربر بدون اسکرول تا انتهای
 *     صفحه به آن می‌رسد (خواست صریح محصول)؛ در @media print مخفی می‌شود.
 *   • دوره‌های مرتبط فقط پس از اعتبارسنجی با کاتالوگ واقعی لینک می‌شوند.
 *   • لینک مواد اولیه فقط برای مواد دارای صفحۀ منتشرشده ساخته می‌شود.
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

/* نام فارسی نمایشی ماده از جدول فازها. */
function nomAffichageMatiere(f: FormulationKgb, slug: string): string {
  for (const ph of f.phases) {
    const m = ph.ingredients.find((i) => i.slug === slug);
    if (m) return m.nom;
  }
  return slug;
}

export default async function PageFormulation({ params }: { params: Promise<Params> }) {
  const { categorie, slug } = await params;
  const f = trouverFormulation(categorie, slug);
  if (!f || !f.publie) notFound();

  const cours = liaisonsFormulation(f);
  const cat = lireCategoriesFormulations().find((c) => c.slug === categorie);
  const imageCat = imageCategorieFormulation(categorie);
  const ingsMap = new Map(lireIngredients().map((i) => [i.slug, i]));
  const slugsMateriaux = Array.from(materiauxAvecPage(f));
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
            <Link href="/knowledge-base/formulations">کتابخانۀ فرمولاسیون</Link>
            <span aria-hidden="true">/</span>
            <Link href={urlCategorieFormulation(categorie)}>{cat?.titre ?? `دستۀ ${f.categorie}`}</Link>
            <span aria-hidden="true">/</span>
            <span aria-current="page">{f.titre}</span>
          </nav>

          <div className="kgb-dhero">
            <div className="kgb-dhero__text">
              <p className="eyebrow">
                فرمول مرجع {cat ? `· ${cat.titre}` : ""} · نسخۀ {num(f.revision.version)}
              </p>
              <h1>{f.titre}</h1>
              <p className="lede">{f.sousTitre}</p>

              <div className="kgb-stats">
                <span className="kgb-stat">
                  <Icon name="flask" size={15} /> {num(f.phases.length)} فاز
                </span>
                <span className="kgb-stat">
                  <Icon name="zap" size={15} /> {num(f.procedure.length)} گام ساخت
                </span>
                <span className="kgb-stat">
                  <Icon name="droplet" size={15} /> {num(slugsMateriaux.length)} مادۀ دارای برگهٔ علمی
                </span>
                <span className="kgb-stat">
                  <Icon name="shield-check" size={15} /> {f.revision.statut === "revu" ? "بازبینی‌شده" : "پیش‌نویس"}
                </span>
                <span className="kgb-stat">
                  <Icon name="calendar" size={15} /> بازبینی {dateFa(f.revision.derniereRevision)}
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
                {cat ? <span className="kgb-dcard__tag">{cat.titre}</span> : null}
              </div>
              <div className="kgb-dcard__body">
                <p className="kgb-dcard__eyebrow">نسخۀ چاپی</p>
                <h2 className="kgb-dcard__titre">دریافت PDF این فرمول</h2>
                <p className="kgb-dcard__txt">
                  سند چاپی فرمول (فاز‌ها + رویۀ ساخت + کنترل‌ها) پس از تأیید با کد یک‌بارمصرف
                  قابل دانلود است.
                </p>
                <PorteTelechargement
                  slug={`formulation:${f.slug}`}
                  chemin="/api/knowledge/download"
                  libelle="دریافت کد و دانلود PDF فرمول"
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
          <Link href="#khulase">خلاصهٔ فنی</Link>
          <Link href="#fazha">فاز‌بندی</Link>
          <Link href="#ravesh-sakht">روش ساخت</Link>
          <Link href="#kontrol">کنترل‌های پذیرش</Link>
          <Link href="#bakhshha">متن کامل</Link>
          <Link href="#mavade-avaliye">مواد اولیه</Link>
          {cours.length > 0 ? <Link href="#doreha">دوره‌ها و کتاب‌ها</Link> : null}
          <Link href="#maraje">مراجع</Link>
        </div>
      </nav>

      {/* ------------------------------ خلاصهٔ فنی ------------------------------ */}
      <section className="section section--tight" id="khulase">
        <div className="container" style={{ maxWidth: 940 }}>
          <div className="card kgb-brief">
            <div className="kgb-brief__icon" aria-hidden="true">
              <Icon name="file-text" size={22} />
            </div>
            <div>
              <h2 className="kgb-brief__titre">خلاصهٔ فنی</h2>
              <p className="kgb-brief__txt">{f.resume}</p>
            </div>
          </div>
        </div>
      </section>

      {/* -------------------------------- فاز‌ها -------------------------------- */}
      <section className="section section--cream" id="fazha">
        <div className="container" style={{ maxWidth: 940 }}>
          <p className="eyebrow">ترکیب</p>
          <h2 className="kgb-h2">فاز‌بندی و درصد دقیق</h2>

          {f.phases.map((ph) => (
            <div key={ph.nom} className="card kgb-phase">
              <div className="kgb-phase__head">
                <h3 className="kgb-phase__nom">{ph.nom}</h3>
                <span className="badge badge--line">{num(ph.ingredients.length)} ماده</span>
              </div>
              {ph.note ? <p className="kgb-phase__note">{ph.note}</p> : null}
              <div className="kgb-tablwrap">
                <table className="kgb-tabl">
                  <thead>
                    <tr>
                      <th>ماده</th>
                      <th className="kgb-tabl__pct">درصد</th>
                      <th>نقش در فرمول</th>
                    </tr>
                  </thead>
                  <tbody>
                    {ph.ingredients.map((i) => (
                      <tr key={`${ph.nom}-${i.nom}`}>
                        <td>
                          {i.slug ? (
                            <Link href={urlIngredient(i.slug)} className="kgb-lien-matiere">
                              {i.nom} ↗
                            </Link>
                          ) : (
                            i.nom
                          )}
                        </td>
                        <td dir="ltr" className="kgb-tabl__pct kgb-tabl__pct--val">{i.pourcentage}</td>
                        <td className="muted">{i.role}</td>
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
        <div className="container" style={{ maxWidth: 940 }}>
          <p className="eyebrow">روش کار</p>
          <h2 className="kgb-h2">رویۀ ساخت گام‌به‌گام</h2>

          <ol className="kgb-steps">
            {f.procedure.map((etape) => (
              <li key={etape.etape} className="kgb-step">
                <span className="kgb-step__n" aria-hidden="true">{num(etape.etape)}</span>
                <div className="kgb-step__body">
                  <h3 className="kgb-step__titre">{etape.titre}</h3>
                  <p className="kgb-step__txt">{etape.description}</p>
                </div>
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* ---------------------------- کنترل‌های پذیرش ---------------------------- */}
      <section className="section section--cream" id="kontrol">
        <div className="container" style={{ maxWidth: 940 }}>
          <p className="eyebrow">کیفیت</p>
          <h2 className="kgb-h2">کنترل‌های پذیرش و ثبات</h2>
          <ul className="kgb-checks">
            {f.controles.map((c, idx) => (
              <li key={idx} className="kgb-check">
                <span className="kgb-check__icon" aria-hidden="true">
                  <Icon name="check" size={15} />
                </span>
                <span>{c}</span>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* ------------------------------- بخش‌های علمی ------------------------------- */}
      <section className="section" id="bakhshha">
        <div className="container" style={{ maxWidth: 940 }}>
          <p className="eyebrow">تحلیل علمی</p>
          <h2 className="kgb-h2">متن کامل فرمولاسیون</h2>

          {f.sections.map((sec) => (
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

      {/* -------------------------- مواد اولیه به‌کاررفته -------------------------- */}
      <section className="section section--cream" id="mavade-avaliye">
        <div className="container" style={{ maxWidth: 940 }}>
          <p className="eyebrow">پیوند متقابل</p>
          <h2 className="kgb-h2">صفحات مواد اولیۀ این فرمول</h2>
          <p className="muted" style={{ margin: "8px 0 0" }}>
            هر مادۀ دارای برگهٔ علمی، با شناسنامهٔ INCI/CAS، ایمنی و کاربردش در دایرة‌المعارف
            مواد اولیه بررسی شده است.
          </p>
          <div className="grid grid--3" style={{ marginTop: 20 }}>
            {slugsMateriaux.map((s) => {
              const ing = ingsMap.get(s);
              const img = ing ? imageCategorieIngredient(ing.categories[0]) : null;
              return (
                <Link key={s} href={urlIngredient(s)} className="kgb-mat card kgb-tile">
                  <span className="kgb-mat__media">
                    {img ? (
                      <img src={img} alt="" aria-hidden="true" loading="lazy" decoding="async" width={720} height={400} />
                    ) : (
                      <span className="kgb-ph" aria-hidden="true">
                        <Icon name="droplet" size={22} />
                      </span>
                    )}
                  </span>
                  <span className="kgb-mat__body">
                    <span className="kgb-mat__nom">{nomAffichageMatiere(f, s)}</span>
                    {ing ? <span className="kgb-mat__inci" dir="ltr">{ing.inci}</span> : null}
                    <span className="kgb-mat__lien">برگهٔ علمی ماده ←</span>
                  </span>
                </Link>
              );
            })}
          </div>
          <p className="muted" style={{ marginTop: 14, fontSize: "0.85rem" }}>
            فهرست کامل در <Link href={BASE_INGREDIENTS_KGB}>دایرة‌المعارف مواد اولیه</Link>.
          </p>
        </div>
      </section>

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
          <h2 className="kgb-h2">مراجع مقرراتی و استاندارد</h2>
          <ol className="kgb-refs">
            {f.references.map((r, idx) => (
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
