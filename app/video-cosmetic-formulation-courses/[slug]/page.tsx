import Link from "next/link";
import { notFound } from "next/navigation";
import {
  categorieDeLivre,
  lireCours,
  lireCoursParSlug,
  lireLivresPublies,
  livresDuCours,
  titreAffichage,
  urlSlugCours,
  urlSlugLivre,
} from "@/lib/catalog";
import { toman, num } from "@/lib/store";
import Acheter from "@/components/Acheter";
import BoutonDossierPedagogique from "@/components/BoutonDossierPedagogique";
import CourseTrainer from "@/components/CourseTrainer";
import DejaInscrit from "@/components/DejaInscrit";
import Icon from "@/components/Icon";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL, titreSeoMarque, descriptionSeo, resumeComplet, offreCatalogue } from "@/lib/seo";
import { sectionsCours } from "@/lib/cours-contenu";
import { visuelCours, srcRepli } from "@/lib/cours-images";
import { trouverRessource } from "@/lib/ressources-gratuites";
import BookCover from "@/components/BookCover";

export const dynamic = "force-dynamic";

const BASE = "/video-cosmetic-formulation-courses";

type Props = { params: Promise<{ slug: string }> };

export function generateStaticParams() {
  return lireCours().map((c) => ({ slug: urlSlugCours(c) }));
}

export async function generateMetadata({ params }: Props) {
  const { slug } = await params;
  const cours = lireCoursParSlug(slug);
  const visuel = visuelCours(cours ? urlSlugCours(cours) : slug);
  return {
    title: titreSeoMarque(cours?.titre, "زیبولوژی"),
    // La description éditoriale est complète ; le résumé, lui, était coupé
    // par un « … » dans 20 fiches sur 31.
    description: descriptionSeo(cours?.description || cours?.resume),
    ...alternates(`${BASE}/${cours ? urlSlugCours(cours) : slug}`),
    openGraph: {
    locale: "fa_IR",
    siteName: "زیبولوژی",
      title: cours?.titre,
      description: descriptionSeo(cours?.description || cours?.resume),
      type: "article",
      ...(visuel ? { images: [{ url: visuel.src, width: 1200, height: 800, alt: visuel.alt }] } : {}),
    },
  };
}

export default async function VideoCourseDetailPage({ params }: Props) {
  const { slug } = await params;
  const cours = lireCoursParSlug(slug);
  if (!cours) notFound();

  /* دفترچهٔ آموزشی PDF این دورهٔ ویدیویی — فقط اگر تولید و منتشر شده باشد
     (data/ressources-gratuites.json، تولید با scripts/generer-pdf-formations.mjs). */
  const dossier = trouverRessource(`dossier-video-${cours.slug}`);

  const coursSlugPublic = urlSlugCours(cours);
  const urlCours = `${SITE_URL}${BASE}/${coursSlugPublic}`;
  const sections = sectionsCours(cours);
  const accroche = resumeComplet(cours.resume, cours.description);
  const visuel = visuelCours(coursSlugPublic);
  const faq = sections.find((s) => s.faq)?.faq ?? [];

  const lies = lireCours()
    .filter((c) => c.slug !== cours.slug && c.pole === cours.pole)
    .slice(0, 3);
  // Maillage inverse : livres dont la fiche recommande ce cours.
  const livresLies = livresDuCours(cours, lireLivresPublies());

  const section = (titre: string) => sections.find((s) => s.titre === titre);
  const pourquoi = section("چرا این موضوع در فرمولاسیون اهمیت دارد؟");
  const pourQui = section("این دوره برای چه کسی است؟");
  const programme = section("سرفصل‌های دوره");
  const resultat = section("در پایان دوره چه کاری انجام می‌دهید");
  const pratique = section("کار عملی و مواد اولیه");
  const equipement = section("تجهیزات آزمایشگاهی");
  const erreurs = section("عیب‌یابی و خطاهای رایج");

  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "Course",
          name: cours.titre,
          description: cours.description || cours.resume,
          url: urlCours,
          inLanguage: "fa-IR",
          educationalLevel: cours.niveau,
          timeRequired: `PT${cours.dureeHeures}H`,
          teaches: cours.programme.slice(0, 6),
          ...(visuel ? { image: new URL(visuel.src, SITE_URL).toString() } : {}),
          provider: { "@type": "Organization", name: "زیبولوژی", url: SITE_URL },
          coursePrerequisites:
            cours.niveau === "پیشرفته" ? "آشنایی با دوره‌های مقدماتی فرمولاسیون" : undefined,
          hasCourseInstance: {
            "@type": "CourseInstance",
            courseMode: "https://schema.org/OnlineMode",
            courseWorkload: cours.dureeHeures ? `PT${cours.dureeHeures}H` : undefined,
          },
          offers: offreCatalogue(cours.prix, urlCours),
        }}
      />
      {faq.length > 0 && (
        <JsonLd
          data={{
            "@context": "https://schema.org",
            "@type": "FAQPage",
            mainEntity: faq.map((f) => ({
              "@type": "Question",
              name: f.q,
              acceptedAnswer: { "@type": "Answer", text: f.a },
            })),
          }}
        />
      )}
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "BreadcrumbList",
          itemListElement: [
            { "@type": "ListItem", position: 1, name: "خانه", item: SITE_URL },
            { "@type": "ListItem", position: 2, name: "دوره‌های ویدیویی", item: `${SITE_URL}${BASE}` },
            { "@type": "ListItem", position: 3, name: cours.titre, item: urlCours },
          ],
        }}
      />

      {/* ------------------------------------------------------------------ */}
      {/* Ouverture : identité de la fiche + visuel dédié                     */}
      {/* ------------------------------------------------------------------ */}
      <section className="vc2-hero">
        <div className="container">
          <nav aria-label="مسیر صفحه" className="vc2-fil">
            <Link href="/">خانه</Link>
            <span aria-hidden="true">/</span>
            <Link href={BASE}>دوره‌های ویدیویی</Link>
            <span aria-hidden="true">/</span>
            <span aria-current="page">{cours.titre}</span>
          </nav>

          <div className="vc2-hero__grille">
            <div className="vc2-hero__texte">
              <p className="vc2-hero__eyebrow">{cours.pole.replace(/^قطب [۰-۹0-9]+ — /, "")}</p>
              <h1>{cours.titre}</h1>
              <p className="vc2-hero__sous">{cours.sousTitre}</p>

              <ul className="vc2-hero__faits">
                <li><Icon name="award" size={16} /> سطح: {cours.niveau}</li>
                <li><Icon name="video" size={16} /> {num(cours.seances)} بخش ویدیویی</li>
                <li><Icon name="clock" size={16} /> {num(cours.dureeHeures)} ساعت</li>
                <li><Icon name="infinity" size={16} /> دسترسی دائمی</li>
              </ul>

              <div className="vc2-hero__actions">
                <span className="vc2-hero__prix">
                  <span>سرمایه‌گذاری دوره</span>
                  <strong>{toman(cours.prix)}</strong>
                </span>
                <a href="#inscription" className="btn btn--gold btn--lg">
                  ثبت‌نام در این دوره
                </a>
                {dossier?.publie && <BoutonDossierPedagogique slugRessource={dossier.slug} />}
              </div>
            </div>

            {visuel && (
              <figure className="vc2-hero__visuel">
                <picture>
                  <source srcSet={visuel.src} type="image/webp" />
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img
                    src={srcRepli(visuel.src)}
                    alt={visuel.alt}
                    width={1200}
                    height={800}
                    loading="eager"
                    decoding="async"
                  />
                </picture>
              </figure>
            )}
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* Corps : contenu éditorial + encart d'inscription                    */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--tight">
        <div className="container">
          <div className="vc2-corps">
            <article className="vc2-texte">
              <p className="vc2-accroche">{accroche}</p>

              {pourquoi && (
                <section className="vc2-bloc vc2-pourquoi" aria-labelledby="vc2-pourquoi">
                  <h2 id="vc2-pourquoi">{pourquoi.titre}</h2>
                  {pourquoi.paragraphes?.map((texte, i) => (
                    <p key={i}>{texte}</p>
                  ))}
                </section>
              )}

              {pourQui && (
                <div className="vc2-encart">
                  <h2>{pourQui.titre}</h2>
                  {pourQui.paragraphes?.map((texte, i) => (
                    <p key={i}>{texte}</p>
                  ))}
                </div>
              )}

              {programme && (
                <section className="vc2-bloc" aria-labelledby="vc2-programme">
                  <h2 id="vc2-programme">{programme.titre}</h2>
                  <ol className="vc2-modules">
                    {programme.sousSections?.map((ss, i) => (
                      <li key={ss.titre}>
                        <span className="vc2-modules__num" aria-hidden="true">{num(i + 1)}</span>
                        <div>
                          <h3>{ss.titre}</h3>
                          {ss.texte && <p>{ss.texte}</p>}
                        </div>
                      </li>
                    ))}
                  </ol>
                </section>
              )}

              {resultat && (
                <section className="vc2-bloc" aria-labelledby="vc2-resultat">
                  <h2 id="vc2-resultat">{resultat.titre}</h2>
                  {resultat.intro && <p>{resultat.intro}</p>}
                  {resultat.liste && (
                    <ul className="vc2-points">
                      {resultat.liste.map((point, i) => (
                        <li key={i}>
                          <Icon name="shield-check" size={16} />
                          <span>{point}</span>
                        </li>
                      ))}
                    </ul>
                  )}
                </section>
              )}

              {pratique && (
                <section className="vc2-bloc" aria-labelledby="vc2-pratique">
                  <h2 id="vc2-pratique">{pratique.titre}</h2>
                  {pratique.paragraphes?.map((texte, i) => (
                    <p key={i}>{texte}</p>
                  ))}
                  {pratique.liste && (
                    <>
                      <p className="vc2-liste-titre">{pratique.listeTitre}</p>
                      <ul className="vc2-inci">
                        {pratique.liste.map((item, i) => (
                          <li key={i}>{item}</li>
                        ))}
                      </ul>
                    </>
                  )}
                </section>
              )}

              {equipement && (
                <section className="vc2-bloc" aria-labelledby="vc2-equipement">
                  <h2 id="vc2-equipement">{equipement.titre}</h2>
                  {equipement.paragraphes?.map((texte, i) => (
                    <p key={i}>{texte}</p>
                  ))}
                </section>
              )}

              {erreurs && (
                <section className="vc2-bloc" aria-labelledby="vc2-erreurs">
                  <div className="vc2-alerte">
                    <h2 id="vc2-erreurs">{erreurs.titre}</h2>
                    {erreurs.paragraphes?.map((texte, i) => (
                      <p key={i}>{texte}</p>
                    ))}
                  </div>
                </section>
              )}

              {faq.length > 0 && (
                <section className="vc2-bloc" aria-labelledby="vc2-faq">
                  <h2 id="vc2-faq">پرسش‌های متداول این دوره</h2>
                  <div className="vc2-faq">
                    {faq.map((f) => (
                      <details key={f.q} className="vc2-faq__item">
                        <summary>{f.q}</summary>
                        <p>{f.a}</p>
                      </details>
                    ))}
                  </div>
                </section>
              )}
            </article>

            {/* Encart d'inscription : prix, achat, garanties */}
            <aside className="vc2-aside" id="inscription">
              <div className="vc2-panel">
                <p className="vc2-panel__titre">سرمایه‌گذاری آموزشی شما</p>
                <p className="price price--lg">{toman(cours.prix)}</p>
                <Acheter type="course" slug={cours.slug} urlSlug={coursSlugPublic} titre={cours.titre} />
                <DejaInscrit slug={cours.slug} urlSlug={coursSlugPublic} />

                <ul className="vc2-panel__liste">
                  <li>{num(cours.seances)} بخش ویدیویی · {num(cours.dureeHeures)} ساعت</li>
                  <li>سطح {cours.niveau} — بدون نیاز به پیش‌نیاز رسمی</li>
                  <li>دسترسی دائمی و به‌روزرسانی همان دوره</li>
                  <li>برنامهٔ کامل، برگهٔ محاسبه و آزمون‌های پذیرش</li>
                </ul>

                <p className="vc2-panel__note">
                  <Icon name="lock" size={14} />
                  حالت نمایشی: خرید بدون پرداخت واقعی تأیید می‌شود.
                </p>
              </div>

              <div className="vc2-panel vc2-panel--aide">
                <p className="vc2-panel__titre">در انتخاب تردید دارید؟</p>
                <p>
                  اگر مطمئن نیستید این دوره برای سطح شما مناسب است، پیش از خرید بپرسید؛ پاسخ بر پایهٔ
                  تجربهٔ کاری خودتان داده می‌شود.
                </p>
                <Link href="/contact" className="vc2-panel__lien">پرسش از مدرس</Link>
              </div>
            </aside>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* Formations voisines                                                */}
      {/* ------------------------------------------------------------------ */}
      {lies.length > 0 && (
        <section className="section section--cream" aria-labelledby="vc2-lies">
          <div className="container">
            <header className="vc2-entete">
              <p className="eyebrow">همان قطب، ادامهٔ مسیر</p>
              <h2 id="vc2-lies">دوره‌های مرتبط در {cours.pole.replace(/^قطب [۰-۹0-9]+ — /, "")}</h2>
            </header>
            <ul className="vc2-lies">
              {lies.map((c) => {
                const v = visuelCours(urlSlugCours(c));
                return (
                  <li key={c.slug}>
                    <Link href={`${BASE}/${urlSlugCours(c)}`} className="vc2-lie">
                      {v && (
                        <span className="vc2-lie__media">
                          <picture>
                            <source srcSet={v.src} type="image/webp" />
                            {/* eslint-disable-next-line @next/next/no-img-element */}
                            <img src={srcRepli(v.src)} alt={v.alt} width={1200} height={800} loading="lazy" decoding="async" />
                          </picture>
                        </span>
                      )}
                      <span className="vc2-lie__corps">
                        <span className="badge">{c.niveau}</span>
                        <strong>{c.titre}</strong>
                        <span className="meta">{num(c.dureeHeures)} ساعت · {toman(c.prix)}</span>
                      </span>
                    </Link>
                  </li>
                );
              })}
            </ul>
          </div>
        </section>
      )}

      {/* ------------------------------------------------------------------ */}
      {/* Livres liés                                                        */}
      {/* ------------------------------------------------------------------ */}
      {livresLies.length > 0 && (
        <section className="section" aria-labelledby="vc2-livres">
          <div className="container">
            <header className="vc2-entete">
              <p className="eyebrow">کتابخانهٔ مکمل</p>
              <h2 id="vc2-livres">کتاب‌های مرتبط با این دوره</h2>
              <p>این عنوان‌ها در کتابخانهٔ ما، همین دوره را به‌عنوان آموزش مکمل پیشنهاد می‌کنند.</p>
            </header>
            <div className="vc2-livres">
              {livresLies.map((l) => (
                <Link key={l.slug} href={`/books/${urlSlugLivre(l)}`} className="vc2-livre">
                  <span className="vc2-livre__cover">
                    <BookCover titre={titreAffichage(l)} auteur={l.auteur} couleur={l.couleur} image={l.couverture} ratio="bandeau" />
                  </span>
                  <span className="vc2-livre__corps">
                    <span className="meta">{categorieDeLivre(l).titre}</span>
                    <strong>{titreAffichage(l)}</strong>
                    {typeof l.prix === "number" && l.prix > 0 ? (
                      <span className="price">{toman(l.prix)}</span>
                    ) : null}
                  </span>
                </Link>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* ------------------------------------------------------------------ */}
      {/* Autres formats de formation                                        */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--cream" aria-labelledby="vc2-autres">
        <div className="container">
          <header className="vc2-entete">
            <p className="eyebrow">قالب‌های دیگر</p>
            <h2 id="vc2-autres">همین موضوع، با قالب دیگری</h2>
            <p>
              اگر ترجیح می‌دهید پرسش‌هایتان را در همان لحظه بپرسید یا محصول را با تجهیزات بسازید،
              دو مسیر دیگر هم در دسترس است.
            </p>
          </header>
          <div className="vc2-autres">
            <Link href="/in-person-cosmetic-formulation-workshops" className="vc2-autre">
              <span className="vc2-autre__icone"><Icon name="flask" size={20} /></span>
              <span className="vc2-autre__corps">
                <strong>کارگاه‌های حضوری فرمولاسیون</strong>
                <span>ساخت محصول در آزمایشگاه، اصلاح فرمول کنار مدرس و کار گروهی.</span>
              </span>
              <span className="vc2-autre__fleche" aria-hidden="true">←</span>
            </Link>
            <Link href="/online-cosmetic-formulation-courses" className="vc2-autre">
              <span className="vc2-autre__icone"><Icon name="broadcast" size={20} /></span>
              <span className="vc2-autre__corps">
                <strong>دوره‌های آنلاین زنده</strong>
                <span>جلسهٔ تعاملی از هر شهر ایران، با پرسش و پاسخ مستقیم و بازخورد مدرس.</span>
              </span>
              <span className="vc2-autre__fleche" aria-hidden="true">←</span>
            </Link>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* Formateur                                                          */}
      {/* ------------------------------------------------------------------ */}
      <section className="section" id="formateur" style={{ scrollMarginTop: 90 }} aria-labelledby="vc2-formateur">
        <div className="container">
          <header className="vc2-entete" style={{ marginBlockEnd: 20 }}>
            <p className="eyebrow">مدرس این دوره</p>
            <h2 id="vc2-formateur">چه کسی این دوره را تدریس می‌کند</h2>
          </header>
          <CourseTrainer variant="compact" />
        </div>
      </section>

      <style>{`
        /* ---------- ouverture ---------- */
        .vc2-hero {
          background: var(--forest-950, var(--forest-900));
          color: var(--inverse-fg);
          padding-block: clamp(20px, 2.6vw, 28px) clamp(34px, 5vw, 56px);
        }
        .vc2-fil {
          display: flex;
          flex-wrap: wrap;
          gap: 8px;
          align-items: center;
          font-size: 0.78rem;
          color: var(--inverse-muted);
          margin-block-end: clamp(18px, 2.6vw, 28px);
        }
        .vc2-fil a { color: var(--inverse-muted); text-decoration: none; }
        .vc2-fil a:hover { color: var(--inverse-fg-strong); text-decoration: underline; text-underline-offset: 3px; }
        .vc2-fil [aria-current] { color: var(--inverse-fg-strong); }

        .vc2-hero__grille {
          display: grid;
          grid-template-columns: minmax(0, 1.1fr) minmax(0, 0.9fr);
          gap: clamp(24px, 4vw, 52px);
          align-items: center;
        }
        .vc2-hero__eyebrow {
          margin: 0 0 10px;
          font-size: 0.76rem;
          font-weight: 700;
          letter-spacing: 0.04em;
          color: var(--saffron-300);
        }
        .vc2-hero__texte h1 {
          font-size: clamp(1.65rem, 1.1rem + 2.1vw, 2.5rem);
          line-height: 1.5;
          margin: 0 0 12px;
          max-inline-size: 24ch;
          color: var(--inverse-fg-strong);
        }
        .vc2-hero__sous {
          margin: 0;
          font-size: 1.02rem;
          line-height: 1.95;
          color: var(--inverse-muted);
          max-inline-size: 46ch;
        }
        .vc2-hero__faits {
          list-style: none;
          margin: 20px 0 0;
          padding: 0;
          display: flex;
          flex-wrap: wrap;
          gap: 8px 18px;
          font-size: 0.85rem;
          color: var(--inverse-muted);
        }
        .vc2-hero__faits li { display: inline-flex; align-items: center; gap: 7px; }
        .vc2-hero__faits svg { color: var(--accent-on-dark, var(--saffron-300)); }

        .vc2-hero__actions {
          display: flex;
          align-items: center;
          gap: 18px;
          flex-wrap: wrap;
          margin-block-start: 26px;
        }
        .vc2-hero__prix { display: grid; gap: 2px; }
        .vc2-hero__prix span { font-size: 0.74rem; color: var(--inverse-muted); }
        .vc2-hero__prix strong {
          font-size: 1.24rem;
          color: var(--saffron-300);
          font-weight: 800;
        }

        .vc2-hero__visuel { margin: 0; }
        .vc2-hero__visuel img {
          inline-size: 100%;
          block-size: auto;
          aspect-ratio: 3 / 2;
          object-fit: cover;
          display: block;
          border-radius: var(--radius);
          box-shadow: 0 18px 40px rgba(12, 26, 21, 0.35);
          outline: 1px solid oklch(1 0 0 / 0.12);
          outline-offset: -1px;
        }

        /* ---------- corps ---------- */
        .vc2-corps {
          display: grid;
          grid-template-columns: minmax(0, 1fr) 340px;
          gap: clamp(28px, 4vw, 54px);
          align-items: start;
        }
        .vc2-texte { min-inline-size: 0; }
        .vc2-texte p.vc2-accroche {
          font-size: 1.06rem;
          line-height: 2.15;
          color: var(--text);
          margin: 0 0 28px;
          padding-inline-start: 18px;
          border-inline-start: 3px solid var(--accent-text);
        }
        .vc2-texte h2 {
          font-size: clamp(1.18rem, 1rem + 0.6vw, 1.42rem);
          line-height: 1.65;
          margin: 0 0 12px;
        }
        .vc2-texte p { font-size: 1rem; line-height: 2.1; color: var(--text-muted); margin: 0 0 14px; }

        .vc2-pourquoi {
          background: var(--paper);
          border-inline-start: 3px solid var(--forest-300);
          border-radius: 0 var(--radius-s) var(--radius-s) 0;
          padding: 20px 24px 22px;
        }
        .vc2-pourquoi h2 { font-size: 1.08rem; margin-block-end: 8px; }
        .vc2-pourquoi p { font-size: 0.98rem; line-height: 2.1; margin-block-end: 10px; }
        .vc2-pourquoi p:last-child { margin-block-end: 0; }

        .vc2-encart {
          background: var(--forest-50);
          border: 1px solid var(--forest-100, var(--border));
          border-radius: var(--radius);
          padding: clamp(18px, 2.4vw, 26px);
          margin-block-end: 34px;
        }
        .vc2-encart h2 { color: var(--heading); }
        .vc2-encart p:last-child { margin-block-end: 0; }

        .vc2-bloc { margin-block-end: 38px; }

        .vc2-modules {
          list-style: none;
          margin: 0;
          padding: 0;
          display: grid;
          gap: 10px;
          counter-reset: none;
        }
        .vc2-modules li {
          display: flex;
          gap: 14px;
          align-items: flex-start;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          padding: 16px 18px;
        }
        .vc2-modules__num {
          flex: none;
          inline-size: 28px;
          block-size: 28px;
          border-radius: 50%;
          display: grid;
          place-items: center;
          background: var(--cream);
          color: var(--accent-text);
          font-size: 0.78rem;
          font-weight: 800;
          margin-block-start: 2px;
        }
        .vc2-modules h3 { margin: 0 0 4px; font-size: 0.98rem; line-height: 1.75; color: var(--heading); }
        .vc2-modules p { margin: 0; font-size: 0.92rem; line-height: 2; }

        .vc2-points {
          list-style: none;
          margin: 16px 0 0;
          padding: 0;
          display: grid;
          gap: 10px;
        }
        .vc2-points li {
          display: flex;
          gap: 10px;
          align-items: flex-start;
          font-size: 0.96rem;
          line-height: 2;
          color: var(--text-muted);
        }
        .vc2-points svg { flex: none; margin-block-start: 5px; color: var(--forest-600, var(--forest-700)); }

        .vc2-liste-titre { font-weight: 700; color: var(--heading); margin-block: 18px 8px; }
        .vc2-inci {
          list-style: none;
          margin: 0;
          padding: 0;
          display: flex;
          flex-wrap: wrap;
          gap: 8px;
        }
        .vc2-inci li {
          font-size: 0.8rem;
          line-height: 1.6;
          border: 1px solid var(--border-strong);
          background: var(--surface);
          border-radius: 999px;
          padding: 6px 12px;
          color: var(--text);
        }

        .vc2-alerte {
          background: var(--blush-l, var(--cream));
          border: 1px solid var(--border);
          border-inline-start: 3px solid var(--accent-text);
          border-radius: var(--radius-s);
          padding: 18px 20px;
        }
        .vc2-alerte p:last-child { margin-block-end: 0; }

        .vc2-faq { display: grid; gap: 10px; }
        .vc2-faq__item {
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          background: var(--surface);
          padding: 2px 18px;
        }
        .vc2-faq__item summary {
          cursor: pointer;
          padding-block: 14px;
          font-weight: 700;
          line-height: 1.8;
          list-style: none;
          display: flex;
          justify-content: space-between;
          gap: 12px;
          align-items: center;
        }
        .vc2-faq__item summary::-webkit-details-marker { display: none; }
        .vc2-faq__item summary::after { content: "+"; color: var(--accent-text); font-size: 1.1rem; flex: none; }
        .vc2-faq__item[open] summary::after { content: "−"; }
        .vc2-faq__item p { margin: 0; padding-block-end: 16px; font-size: 0.94rem; line-height: 2; }

        /* ---------- encart d'inscription ---------- */
        .vc2-aside {
          position: sticky;
          inset-block-start: 92px;
          display: grid;
          gap: 14px;
          scroll-margin-block-start: 100px;
        }
        .vc2-panel {
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          padding: 22px;
          box-shadow: var(--shadow);
        }
        .vc2-panel__titre {
          margin: 0 0 6px;
          font-size: 0.8rem;
          font-weight: 700;
          color: var(--text-muted);
        }
        .vc2-panel .price { margin-block-end: 16px; }
        .vc2-panel__liste {
          list-style: none;
          margin: 18px 0 0;
          padding: 16px 0 0;
          border-block-start: 1px solid var(--border);
          display: grid;
          gap: 9px;
          font-size: 0.85rem;
          line-height: 1.85;
          color: var(--text-muted);
        }
        .vc2-panel__liste li { padding-inline-start: 16px; position: relative; }
        .vc2-panel__liste li::before {
          content: "";
          position: absolute;
          inset-inline-start: 0;
          inset-block-start: 10px;
          inline-size: 6px;
          block-size: 6px;
          border-radius: 50%;
          background: var(--forest-300);
        }
        .vc2-panel__note {
          display: flex;
          gap: 7px;
          align-items: center;
          margin: 14px 0 0;
          font-size: 0.76rem;
          color: var(--text-muted);
        }
        .vc2-panel--aide { box-shadow: none; background: var(--paper); }
        .vc2-panel--aide p { font-size: 0.88rem; line-height: 1.95; color: var(--text-muted); margin: 0 0 10px; }
        .vc2-panel__lien { font-size: 0.85rem; font-weight: 700; color: var(--link); }
        .vc2-panel__lien:hover { color: var(--link-hover); }

        /* ---------- sections basses ---------- */
        .vc2-entete { max-inline-size: 70ch; margin-block-end: clamp(20px, 2.6vw, 30px); }
        .vc2-entete h2 { margin-block: 6px 10px; }
        .vc2-entete p { color: var(--text-muted); line-height: 1.95; }

        .vc2-lies {
          list-style: none;
          margin: 0;
          padding: 0;
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 16px;
        }
        .vc2-lie {
          display: flex;
          flex-direction: column;
          background: var(--paper);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          overflow: hidden;
          color: inherit;
          text-decoration: none;
          block-size: 100%;
          transition: transform 0.2s var(--ease-out-quint), box-shadow 0.2s var(--ease-out-quint), border-color 0.2s;
        }
        .vc2-lie:hover { transform: translateY(-3px); box-shadow: var(--shadow); border-color: var(--forest-300); }
        .vc2-lie:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: -2px; }
        .vc2-lie__media { display: block; aspect-ratio: 3 / 2; overflow: hidden; background: var(--cream); }
        .vc2-lie__media img { inline-size: 100%; block-size: 100%; object-fit: cover; display: block; }
        .vc2-lie__corps { display: grid; gap: 7px; padding: 14px 16px 16px; align-content: start; }
        .vc2-lie__corps .badge { justify-self: start; }
        .vc2-lie__corps strong { font-size: 0.94rem; line-height: 1.7; color: var(--heading); }

        .vc2-livres { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
        .vc2-livre {
          display: flex;
          flex-direction: column;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          overflow: hidden;
          color: inherit;
          text-decoration: none;
          transition: transform 0.2s var(--ease-out-quint), box-shadow 0.2s var(--ease-out-quint), border-color 0.2s;
        }
        .vc2-livre:hover { transform: translateY(-2px); box-shadow: var(--shadow); border-color: var(--forest-300); }
        .vc2-livre__cover { display: block; background: var(--espresso); }
        .vc2-livre__corps { display: grid; gap: 3px; padding: 13px 14px 15px; align-content: start; }
        .vc2-livre__corps strong { font-size: 0.9rem; line-height: 1.7; color: var(--heading); }
        .vc2-livre__corps .price { font-size: 0.95rem; margin-block-start: 2px; }

        .vc2-autres { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
        .vc2-autre {
          display: flex;
          align-items: center;
          gap: 16px;
          background: var(--paper);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          padding: 20px 22px;
          color: inherit;
          text-decoration: none;
          transition: transform 0.2s var(--ease-out-quint), box-shadow 0.2s var(--ease-out-quint), border-color 0.2s;
        }
        .vc2-autre:hover { transform: translateY(-2px); box-shadow: var(--shadow); border-color: var(--forest-300); }
        .vc2-autre:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: -2px; }
        .vc2-autre__icone {
          flex: none;
          inline-size: 42px;
          block-size: 42px;
          border-radius: 50%;
          display: grid;
          place-items: center;
          background: var(--forest-50);
          color: var(--forest-700);
        }
        .vc2-autre__corps { display: grid; gap: 4px; }
        .vc2-autre__corps strong { font-size: 0.98rem; color: var(--heading); }
        .vc2-autre__corps span { font-size: 0.86rem; line-height: 1.9; color: var(--text-muted); }
        .vc2-autre__fleche { margin-inline-start: auto; color: var(--link); font-size: 1.1rem; }

        @media (max-width: 1024px) {
          .vc2-hero__grille { grid-template-columns: 1fr; }
          .vc2-hero__visuel { order: -1; }
          .vc2-corps { grid-template-columns: 1fr; }
          .vc2-aside { position: static; order: -1; grid-template-columns: 1fr 1fr; }
          .vc2-lies, .vc2-livres { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        }
        @media (max-width: 760px) {
          .vc2-aside, .vc2-autres { grid-template-columns: 1fr; }
        }
        @media (max-width: 560px) {
          .vc2-lies, .vc2-livres { grid-template-columns: 1fr; }
          .vc2-hero__actions { align-items: stretch; flex-direction: column; }
          .vc2-hero__actions .btn { text-align: center; }
        }
        @media (prefers-reduced-motion: reduce) {
          .vc2-lie, .vc2-livre, .vc2-autre { transition: none; }
          .vc2-lie:hover, .vc2-livre:hover, .vc2-autre:hover { transform: none; }
        }
      `}</style>
    </main>
  );
}
