import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import JsonLd from "@/components/JsonLd";
import Icon from "@/components/Icon";
import BookCover from "@/components/BookCover";
import AjouterPanier from "@/components/AjouterPanier";
import BoutonDossierPedagogique from "@/components/BoutonDossierPedagogique";
import TrainerProfile from "@/components/TrainerProfile";
import { alternates, descriptionSeo, SITE_URL, titreSeoMarque } from "@/lib/seo";
import { lireArticles, lireLivresPublies, titreAffichage, urlSlugLivre } from "@/lib/catalog";
import { trouverRessource } from "@/lib/ressources-gratuites";
import { dateFa, toman } from "@/lib/store";
import {
  BASE_FORMATIONS_EN_LIGNE,
  FORMATIONS_EN_LIGNE,
  cheminFormation,
  formationsSimilaires,
  trouverFormation,
} from "@/lib/formations-en-ligne";

/**
 * Page dédiée à **une** formation en ligne.
 *
 * Les vingt pages partagent exactement le même modèle éditorial — mêmes
 * sections, même ordre, mêmes intitulés — et ne diffèrent que par le contenu
 * propre à chaque thème : présentation, objectifs, fondamentaux, matières
 * premières, principes, étapes, paramètres, difficultés, qualité, compétences,
 * puis articles et livres réellement publiés sur le site.
 */

type Params = { slug: string };

export function generateStaticParams(): Params[] {
  return FORMATIONS_EN_LIGNE.map((formation) => ({ slug: formation.slug }));
}

export const dynamicParams = false;

export async function generateMetadata({ params }: { params: Promise<Params> }): Promise<Metadata> {
  const { slug } = await params;
  const formation = trouverFormation(slug);
  if (!formation) return { title: "دوره یافت نشد | زیبولوژی" };

  const chemin = cheminFormation(formation.slug);
  const titre = titreSeoMarque(formation.titre, "زیبولوژی");
  const description = descriptionSeo(
    `${formation.sousTitre} دورهٔ آنلاین ${formation.niveau}، ${formation.dureeHeures} ساعت در ${formation.seances} جلسه، با برنامهٔ کامل و مدرس دکتر آریا مرادخانی.`,
  );

  return {
    ...alternates(chemin),
    title: titre,
    description,
    openGraph: {
      type: "article",
      locale: "fa_IR",
      url: chemin,
      siteName: "زیبولوژی",
      title: titre,
      description,
      images: [
        {
          url: "/images/formations-en-ligne/dr-aria-moradkhani-og.jpg",
          width: 1200,
          height: 630,
          alt: "دکتر آریا مرادخانی، مدرس دوره‌های آنلاین فرمولاسیون آرایشی و بهداشتی",
        },
      ],
    },
    twitter: {
      card: "summary_large_image",
      title: titre,
      description,
      images: ["/images/formations-en-ligne/dr-aria-moradkhani-og.jpg"],
    },
  };
}

const fa = (n: number) => n.toLocaleString("fa-IR");

/** Sommaire : identique sur les vingt pages. */
const SOMMAIRE = [
  { id: "presentation", label: "معرفی دوره" },
  { id: "objectifs", label: "اهداف آموزشی" },
  { id: "fondamentaux", label: "دانش پایه" },
  { id: "matieres", label: "مواد اولیه" },
  { id: "principes", label: "اصول علمی و گالنیکی" },
  { id: "etapes", label: "مراحل ساخت" },
  { id: "parametres", label: "پارامترهای توسعه" },
  { id: "difficultes", label: "دشواری‌ها و راه‌حل‌ها" },
  { id: "qualite", label: "پایداری و کنترل کیفیت" },
  { id: "competences", label: "مهارت‌های کسب‌شده" },
];

export default async function FormationPage({ params }: { params: Promise<Params> }) {
  const { slug } = await params;
  const formation = trouverFormation(slug);
  if (!formation) notFound();

  /* دفترچهٔ آموزشی PDF این دوره — فقط اگر تولید و منتشر شده باشد
     (data/ressources-gratuites.json، تولید با scripts/generer-pdf-formations.mjs). */
  const dossier = trouverRessource(`dossier-${formation.slug}`);

  const articles = lireArticles();
  const livres = lireLivresPublies();

  const articlesLies = formation.articles
    .map((articleSlug) => articles.find((article) => article.slug === articleSlug))
    .filter((article): article is NonNullable<typeof article> => Boolean(article));

  const livresLies = formation.livres
    .map((livreSlug) => livres.find((livre) => livre.slug === livreSlug))
    .filter((livre): livre is NonNullable<typeof livre> => Boolean(livre));

  const similaires = formationsSimilaires(formation.slug, 3);

  const jsonLd = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: "خانه", item: new URL("/", SITE_URL).toString() },
          {
            "@type": "ListItem",
            position: 2,
            name: "دوره‌های آنلاین",
            item: new URL(BASE_FORMATIONS_EN_LIGNE, SITE_URL).toString(),
          },
          {
            "@type": "ListItem",
            position: 3,
            name: formation.titre,
            item: new URL(cheminFormation(formation.slug), SITE_URL).toString(),
          },
        ],
      },
      {
        "@type": "Course",
        name: formation.titre,
        description: formation.resume,
        url: new URL(cheminFormation(formation.slug), SITE_URL).toString(),
        inLanguage: "fa-IR",
        educationalLevel: formation.niveau,
        teaches: formation.objectifs,
        provider: {
          "@type": "Organization",
          name: "زیبولوژی",
          url: SITE_URL,
          employee: { "@type": "Person", name: "دکتر آریا مرادخانی", jobTitle: "داروساز و متخصص فرمولاسیون" },
        },
        hasCourseInstance: {
          "@type": "CourseInstance",
          courseMode: "online",
          courseWorkLoad: `PT${formation.dureeHeures}H`,
        },
        // Prix affiché = prix ajouté au panier (source unique : data formation).
        // La devise officielle est le rial : 1 toman = 10 rials.
        offers: {
          "@type": "Offer",
          price: formation.prix * 10,
          priceCurrency: "IRR",
          availability: "https://schema.org/InStock",
          url: new URL(cheminFormation(formation.slug), SITE_URL).toString(),
        },
      },
    ],
  };

  return (
    <main>
      <JsonLd data={jsonLd} />

      {/* ------------------------------------------------------------------ */}
      {/* En-tête                                                            */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--pine ol-course-hero">
        <div className="container">
          <nav className="ol-crumbs" aria-label="مسیر صفحه">
            <Link href="/">خانه</Link>
            <span aria-hidden="true">/</span>
            <Link href={BASE_FORMATIONS_EN_LIGNE}>دوره‌های آنلاین</Link>
            <span aria-hidden="true">/</span>
            <span aria-current="page">{formation.famille}</span>
          </nav>

          <p className="eyebrow">{formation.famille} · دورهٔ آنلاین</p>
          <h1>{formation.titre}</h1>
          <p className="lede ol-course-hero__sous">{formation.sousTitre}</p>

          <ul className="ol-course-hero__meta">
            <li>
              <Icon name="award" size={16} />
              سطح: {formation.niveau}
            </li>
            <li>
              <Icon name="clock" size={16} />
              {fa(formation.dureeHeures)} ساعت آموزشی
            </li>
            <li>
              <Icon name="calendar" size={16} />
              {fa(formation.seances)} جلسه
            </li>
            <li>
              <Icon name="broadcast" size={16} />
              کاملاً آنلاین و زنده
            </li>
          </ul>

          <p className="ol-course-hero__prix">
            <span>شهریهٔ دوره</span>
            <strong>{toman(formation.prix)}</strong>
          </p>

          <div className="hero-actions ol-course-hero__actions">
            <AjouterPanier
              type="formation"
              slug={formation.slug}
              titre={formation.titre}
              libelle="افزودن دوره به سبد خرید"
              messageSucces="دوره به سبد خرید افزوده شد"
              lienPanier
              classeBouton="btn btn--gold btn--lg"
            />
            {dossier?.publie && <BoutonDossierPedagogique slugRessource={dossier.slug} />}
            <Link href="/contact" className="btn--outline-light">
              درخواست اطلاعات
            </Link>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* Corps                                                              */}
      {/* ------------------------------------------------------------------ */}
      <div className="section ol-course-body">
        <div className="container ol-course-layout">
          <article className="ol-course-main">
            <section id="presentation" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
              <h2>
                <span className="ol-bloc__num" aria-hidden="true">۰۱</span>
                معرفی دوره
              </h2>
              <div className="prose ol-prose">
                {formation.presentation.map((paragraphe) => (
                  <p key={paragraphe.slice(0, 40)}>{paragraphe}</p>
                ))}
              </div>
            </section>

            <section id="objectifs" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
              <h2>
                <span className="ol-bloc__num" aria-hidden="true">۰۲</span>
                اهداف آموزشی
              </h2>
              <ul className="ol-objectifs">
                {formation.objectifs.map((objectif) => (
                  <li key={objectif}>
                    <Icon name="check" size={16} />
                    <span>{objectif}</span>
                  </li>
                ))}
              </ul>
            </section>

            <section id="fondamentaux" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
              <h2>
                <span className="ol-bloc__num" aria-hidden="true">۰۳</span>
                دانش پایه و پیش‌نیازها
              </h2>
              <ul className="ol-liste">
                {formation.fondamentaux.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </section>

            <section id="matieres" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
              <h2>
                <span className="ol-bloc__num" aria-hidden="true">۰۴</span>
                مواد اولیه و اجزای فرمول
              </h2>
              <div className="ol-table-wrap">
                <table className="ol-table">
                  <caption className="ol-table__caption">
                    مواد شاخص این دوره و نقش هر یک در فرمول؛ درصدها به فرمول مرجع هر جلسه بستگی دارد.
                  </caption>
                  <thead>
                    <tr>
                      <th scope="col">مادهٔ اولیه</th>
                      <th scope="col">نقش در فرمول</th>
                    </tr>
                  </thead>
                  <tbody>
                    {formation.matieres.map((matiere) => (
                      <tr key={matiere.nom}>
                        <th scope="row">{matiere.nom}</th>
                        <td>{matiere.role}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>

            <section id="principes" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
              <h2>
                <span className="ol-bloc__num" aria-hidden="true">۰۵</span>
                اصول علمی و گالنیکی
              </h2>
              <div className="prose ol-prose">
                {formation.principes.map((paragraphe) => (
                  <p key={paragraphe.slice(0, 40)}>{paragraphe}</p>
                ))}
              </div>
            </section>

            <section id="etapes" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
              <h2>
                <span className="ol-bloc__num" aria-hidden="true">۰۶</span>
                مراحل طراحی و ساخت
              </h2>
              <ol className="ol-etapes-course">
                {formation.etapes.map((etape, index) => (
                  <li key={etape.titre}>
                    <span className="ol-etapes-course__num" aria-hidden="true">
                      {fa(index + 1)}
                    </span>
                    <div>
                      <strong>{etape.titre}</strong>
                      <p>{etape.texte}</p>
                    </div>
                  </li>
                ))}
              </ol>
            </section>

            <section id="parametres" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
              <h2>
                <span className="ol-bloc__num" aria-hidden="true">۰۷</span>
                پارامترهای کلیدی توسعه
              </h2>
              <ul className="ol-liste ol-liste--tight">
                {formation.parametres.map((parametre) => (
                  <li key={parametre}>{parametre}</li>
                ))}
              </ul>
            </section>

            <section id="difficultes" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
              <h2>
                <span className="ol-bloc__num" aria-hidden="true">۰۸</span>
                دشواری‌های فنی و راه‌حل‌ها
              </h2>
              <div className="ol-difficultes">
                {formation.difficultes.map((difficulte) => (
                  <div key={difficulte.probleme} className="ol-difficulte">
                    <p className="ol-difficulte__probleme">
                      <span>مشکل</span>
                      {difficulte.probleme}
                    </p>
                    <p className="ol-difficulte__solution">
                      <span>راه‌حل</span>
                      {difficulte.solution}
                    </p>
                  </div>
                ))}
              </div>
            </section>

            <section id="qualite" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
              <h2>
                <span className="ol-bloc__num" aria-hidden="true">۰۹</span>
                پایداری، نگهداری و کنترل کیفیت
              </h2>
              <ul className="ol-liste">
                {formation.qualite.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </section>

            <section id="competences" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
              <h2>
                <span className="ol-bloc__num" aria-hidden="true">۱۰</span>
                مهارت‌های کسب‌شده
              </h2>
              <ul className="ol-check">
                {formation.competences.map((competence) => (
                  <li key={competence}>
                    <Icon name="shield-check" size={16} />
                    <span>{competence}</span>
                  </li>
                ))}
              </ul>
            </section>

            {/* ------------------------------------------------------------ */}
            {/* Formations voisines                                          */}
            {/* ------------------------------------------------------------ */}
            <section id="similaires" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
              <h2>
                <span className="ol-bloc__num" aria-hidden="true">۱۱</span>
                دوره‌های مرتبط
              </h2>
              <div className="ol-related-formations">
                {similaires.map((autre) => (
                  <Link key={autre.slug} href={cheminFormation(autre.slug)} className="ol-related-formation">
                    <span className="ol-related-formation__famille">{autre.famille}</span>
                    <strong>{autre.titre}</strong>
                    <span className="ol-related-formation__meta">
                      {autre.niveau} · {fa(autre.dureeHeures)} ساعت
                    </span>
                  </Link>
                ))}
              </div>
            </section>

            {/* ------------------------------------------------------------ */}
            {/* Articles réellement publiés                                  */}
            {/* ------------------------------------------------------------ */}
            {articlesLies.length > 0 && (
              <section id="articles" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
                <h2>
                  <span className="ol-bloc__num" aria-hidden="true">۱۲</span>
                  مقالات مرتبط در وبلاگ
                </h2>
                <p className="ol-bloc__intro">
                  این مقاله‌ها پیش از دوره یا همراه آن خواندنی‌اند و همان موضوع‌ها را از زاویهٔ
                  کاربردی باز می‌کنند.
                </p>
                <div className="ol-articles">
                  {articlesLies.map((article) => (
                    <Link key={article.slug} href={`/blog/${article.slug}`} className="ol-article">
                      {article.image ? (
                        // eslint-disable-next-line @next/next/no-img-element
                        <img
                          src={article.image}
                          alt=""
                          width={320}
                          height={200}
                          loading="lazy"
                          decoding="async"
                          className="ol-article__img"
                        />
                      ) : (
                        <span className="ol-article__img ol-article__img--vide" aria-hidden="true" />
                      )}
                      <div className="ol-article__body">
                        <span className="ol-article__cat">{article.categorie}</span>
                        <strong>{article.titre}</strong>
                        <p>{article.extrait}</p>
                        <span className="ol-article__meta">
                          {dateFa(article.date)} · {fa(Number(article.tempsLecture) || 0)} دقیقه مطالعه
                        </span>
                      </div>
                    </Link>
                  ))}
                </div>
              </section>
            )}

            {/* ------------------------------------------------------------ */}
            {/* Livres réellement publiés                                    */}
            {/* ------------------------------------------------------------ */}
            {livresLies.length > 0 && (
              <section id="livres" className="ol-bloc" style={{ scrollMarginTop: 96 }}>
                <h2>
                  <span className="ol-bloc__num" aria-hidden="true">۱۳</span>
                  کتاب‌های مرتبط در فروشگاه
                </h2>
                <p className="ol-bloc__intro">
                  برای مطالعهٔ عمیق‌تر، این کتاب‌ها در فروشگاه سایت موجودند و موضوعشان با همین دوره
                  هم‌راستا است.
                </p>
                <div className="ol-books">
                  {livresLies.map((livre) => (
                    <Link key={livre.slug} href={`/books/${urlSlugLivre(livre)}`} className="ol-book">
                      <div className="ol-book__cover">
                        <BookCover
                          titre={titreAffichage(livre)}
                          auteur={livre.auteur}
                          couleur={livre.couleur}
                          image={livre.couverture}
                          ratio="couverture"
                        />
                      </div>
                      <div className="ol-book__body">
                        <strong>{titreAffichage(livre)}</strong>
                        <span className="ol-book__sous">{livre.sousTitre}</span>
                        <span className="ol-book__prix">{toman(Number(livre.prix) || 0)}</span>
                      </div>
                    </Link>
                  ))}
                </div>
              </section>
            )}
          </article>

          {/* -------------------------------------------------------------- */}
          {/* Colonne latérale                                               */}
          {/* -------------------------------------------------------------- */}
          <aside className="ol-course-aside">
            <div className="ol-aside-card">
              <h2 className="ol-aside-card__title">در یک نگاه</h2>
              <dl className="ol-aside-facts">
                <div>
                  <dt>سطح</dt>
                  <dd>{formation.niveau}</dd>
                </div>
                <div>
                  <dt>مدت</dt>
                  <dd>{fa(formation.dureeHeures)} ساعت</dd>
                </div>
                <div>
                  <dt>جلسه‌ها</dt>
                  <dd>{fa(formation.seances)} جلسه</dd>
                </div>
                <div>
                  <dt>شیوه</dt>
                  <dd>آنلاین و زنده</dd>
                </div>
                <div>
                  <dt>شهریه</dt>
                  <dd className="ol-aside-facts__prix">{toman(formation.prix)}</dd>
                </div>
                <div>
                  <dt>مدرس</dt>
                  <dd>دکتر آریا مرادخانی</dd>
                </div>
                <div>
                  <dt>خانواده</dt>
                  <dd>{formation.famille}</dd>
                </div>
              </dl>
              <Link href="/contact" className="btn btn--ghost btn--block">
                پرسش دربارهٔ این دوره
              </Link>
              <p className="ol-aside-card__hint">
                با افزودن دوره به سبد، همین مبلغ در سبد خرید ثبت می‌شود. زمان‌بندی نوبت‌ها پیش از
                شروع دوره اعلام می‌شود.
              </p>
            </div>

            <nav className="ol-aside-toc" aria-label="فهرست بخش‌های دوره">
              <h2 className="ol-aside-toc__title">فهرست بخش‌ها</h2>
              <ol>
                {SOMMAIRE.map((item) => (
                  <li key={item.id}>
                    <a href={`#${item.id}`}>{item.label}</a>
                  </li>
                ))}
                <li>
                  <a href="#similaires">دوره‌های مرتبط</a>
                </li>
                <li>
                  <a href="#articles">مقالات مرتبط</a>
                </li>
                <li>
                  <a href="#livres">کتاب‌های مرتبط</a>
                </li>
              </ol>
            </nav>
          </aside>
        </div>
      </div>

      {/* ------------------------------------------------------------------ */}
      {/* Formateur — bloc identique sur les vingt pages                      */}
      {/* ------------------------------------------------------------------ */}
      <TrainerProfile variant="formation" />

      <section className="section">
        <div className="container ol-band">
          <div className="ol-band__text">
            <p className="eyebrow">ادامهٔ مسیر</p>
            <h2 style={{ margin: 0 }}>دوره‌های دیگر یا پرسشی دربارهٔ این دوره؟</h2>
            <p>
              فهرست کامل بیست دورهٔ آنلاین را ببینید یا موضوع و سطح خود را برای ما بفرستید تا برنامهٔ
              متناسب با هدف شما پیشنهاد شود.
            </p>
          </div>
          <div className="ol-band__actions">
            <Link href={`${BASE_FORMATIONS_EN_LIGNE}#formations`} className="btn btn--primary">
              همهٔ ۲۰ دورهٔ آنلاین
            </Link>
            <Link href="/contact" className="btn btn--ghost">
              پرسش و درخواست برنامه
            </Link>
          </div>
        </div>
      </section>

      <style>{`
        .ol-course-hero { overflow: hidden; }
        .ol-crumbs {
          display: flex;
          flex-wrap: wrap;
          align-items: center;
          gap: 8px;
          font-size: 0.8rem;
          color: var(--inverse-muted);
          margin-block-end: 18px;
        }
        .ol-crumbs a { color: var(--saffron-200); text-decoration: none; }
        .ol-crumbs a:hover { color: var(--saffron-300); text-decoration: underline; }
        .ol-course-hero h1 { color: var(--inverse-fg-strong); max-inline-size: 30ch; }
        .ol-course-hero__sous {
          color: var(--inverse-muted);
          max-inline-size: 68ch;
          font-size: 1.02rem;
        }
        .ol-course-hero__meta {
          list-style: none;
          margin: 22px 0 18px;
          padding: 0;
          display: flex;
          flex-wrap: wrap;
          gap: 10px 20px;
        }
        .ol-course-hero__meta li {
          display: inline-flex;
          align-items: center;
          gap: 7px;
          font-size: 0.85rem;
          color: var(--inverse-muted);
        }
        .ol-course-hero__meta svg { color: var(--saffron-300); flex: none; }

        .ol-course-hero__prix {
          display: flex;
          align-items: baseline;
          gap: 10px;
          margin: 0 0 16px;
        }
        .ol-course-hero__prix span {
          font-size: 0.78rem;
          color: var(--inverse-muted);
        }
        .ol-course-hero__prix strong {
          font-size: clamp(1.3rem, 2.4vw, 1.6rem);
          font-weight: 800;
          color: var(--saffron-200);
          letter-spacing: 0.01em;
        }
        .ol-course-hero__actions { align-items: center; }
        .ol-course-hero__actions > div { flex: 0 0 auto; }

        .ol-course-body { background: var(--porcelain-0); }
        .ol-course-layout {
          display: grid;
          grid-template-columns: minmax(0, 1fr) minmax(0, 300px);
          gap: clamp(26px, 4vw, 56px);
          align-items: start;
        }
        .ol-course-main { min-inline-size: 0; }

        .ol-bloc {
          padding-block-end: clamp(28px, 3.5vw, 40px);
          margin-block-end: clamp(28px, 3.5vw, 40px);
          border-block-end: 1px solid var(--border);
        }
        .ol-bloc:last-child { border-block-end: 0; margin-block-end: 0; padding-block-end: 0; }
        .ol-bloc h2 {
          display: flex;
          align-items: baseline;
          gap: 10px;
          font-size: 1.28rem;
          margin: 0 0 16px;
          color: var(--forest-900);
        }
        .ol-bloc__num {
          font-size: 0.8rem;
          font-weight: 700;
          color: var(--accent-text);
          letter-spacing: 0.06em;
          font-variant-numeric: tabular-nums;
        }
        .ol-bloc__intro {
          margin: 0 0 16px;
          font-size: 0.92rem;
          line-height: 1.95;
          color: var(--text-muted);
        }
        .ol-prose { max-inline-size: 72ch; }
        .ol-prose p { color: var(--text-muted); }

        .ol-objectifs, .ol-check, .ol-liste {
          list-style: none;
          margin: 0;
          padding: 0;
          display: grid;
          gap: 11px;
        }
        .ol-objectifs li, .ol-check li {
          display: flex;
          gap: 10px;
          font-size: 0.95rem;
          line-height: 1.95;
          color: var(--text-muted);
        }
        .ol-objectifs svg, .ol-check svg { flex: none; margin-block-start: 6px; color: var(--accent); }
        .ol-liste li {
          position: relative;
          padding-inline-start: 20px;
          font-size: 0.95rem;
          line-height: 1.95;
          color: var(--text-muted);
        }
        .ol-liste li::before {
          content: "";
          position: absolute;
          inset-inline-start: 2px;
          inset-block-start: 0.85em;
          inline-size: 7px;
          block-size: 7px;
          border-radius: 50%;
          background: var(--forest-700);
          opacity: 0.6;
        }
        .ol-liste--tight { gap: 8px; }

        .ol-table-wrap {
          overflow-x: auto;
          border: 1px solid var(--border);
          border-radius: var(--radius);
          background: var(--surface);
        }
        .ol-table {
          inline-size: 100%;
          border-collapse: collapse;
          font-size: 0.91rem;
        }
        .ol-table__caption {
          caption-side: top;
          text-align: start;
          padding: 14px 16px 10px;
          font-size: 0.82rem;
          line-height: 1.85;
          color: var(--text-muted);
        }
        .ol-table th, .ol-table td {
          padding: 12px 16px;
          text-align: start;
          vertical-align: top;
          border-block-start: 1px solid var(--border);
          line-height: 1.9;
        }
        .ol-table thead th {
          font-size: 0.8rem;
          color: var(--text-muted);
          font-weight: 600;
          background: var(--porcelain-100);
        }
        .ol-table tbody th {
          font-weight: 700;
          color: var(--forest-800);
          inline-size: 42%;
        }
        .ol-table td { color: var(--text-muted); }

        .ol-etapes-course {
          list-style: none;
          margin: 0;
          padding: 0;
          display: grid;
          gap: 16px;
        }
        .ol-etapes-course li {
          display: flex;
          gap: 14px;
          align-items: flex-start;
          padding: 16px 18px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
        }
        .ol-etapes-course__num {
          flex: none;
          display: inline-flex;
          align-items: center;
          justify-content: center;
          inline-size: 30px;
          block-size: 30px;
          border-radius: 50%;
          background: var(--forest-800);
          color: var(--saffron-300);
          font-size: 0.82rem;
          font-weight: 700;
        }
        .ol-etapes-course strong { color: var(--forest-900); font-size: 0.95rem; }
        .ol-etapes-course p {
          margin: 4px 0 0;
          font-size: 0.9rem;
          line-height: 1.95;
          color: var(--text-muted);
        }

        .ol-difficultes { display: grid; gap: 14px; }
        .ol-difficulte {
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 0;
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          overflow: hidden;
          background: var(--surface);
        }
        .ol-difficulte p {
          margin: 0;
          padding: 16px 18px;
          font-size: 0.9rem;
          line-height: 1.95;
          color: var(--text-muted);
        }
        .ol-difficulte p span {
          display: block;
          font-size: 0.72rem;
          font-weight: 700;
          letter-spacing: 0.04em;
          margin-block-end: 6px;
          color: var(--text-muted);
        }
        .ol-difficulte__probleme { background: var(--porcelain-100); }
        .ol-difficulte__solution { border-inline-start: 1px solid var(--border); }
        .ol-difficulte__solution span { color: var(--forest-700); }

        .ol-related-formations {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 14px;
        }
        .ol-related-formation {
          display: flex;
          flex-direction: column;
          gap: 8px;
          padding: 16px 16px 14px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          text-decoration: none;
          transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }
        .ol-related-formation:hover { border-color: var(--border-strong); box-shadow: var(--shadow); }
        .ol-related-formation__famille {
          font-size: 0.7rem;
          color: var(--accent-text);
          font-weight: 700;
        }
        .ol-related-formation strong {
          font-size: 0.9rem;
          line-height: 1.8;
          color: var(--forest-900);
        }
        .ol-related-formation__meta { font-size: 0.76rem; color: var(--text-muted); }

        .ol-articles { display: grid; gap: 14px; }
        .ol-article {
          display: grid;
          grid-template-columns: 190px minmax(0, 1fr);
          gap: 16px;
          text-decoration: none;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          overflow: hidden;
          transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }
        .ol-article:hover { border-color: var(--border-strong); box-shadow: var(--shadow); }
        .ol-article__img {
          inline-size: 100%;
          block-size: 100%;
          object-fit: cover;
          display: block;
        }
        .ol-article__img--vide { background: var(--forest-800); min-block-size: 120px; }
        .ol-article__body {
          display: flex;
          flex-direction: column;
          gap: 6px;
          padding: 16px 18px 16px 0;
        }
        [dir="rtl"] .ol-article__body { padding: 16px 0 16px 18px; }
        .ol-article__cat { font-size: 0.7rem; color: var(--accent-text); font-weight: 700; }
        .ol-article__body strong {
          font-size: 0.96rem;
          line-height: 1.8;
          color: var(--forest-900);
        }
        .ol-article__body p {
          margin: 0;
          font-size: 0.86rem;
          line-height: 1.9;
          color: var(--text-muted);
        }
        .ol-article__meta { font-size: 0.74rem; color: var(--text-muted); }

        .ol-books {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 16px;
        }
        .ol-book {
          display: flex;
          flex-direction: column;
          gap: 12px;
          padding: 14px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          text-decoration: none;
          transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }
        .ol-book:hover { border-color: var(--border-strong); box-shadow: var(--shadow); }
        .ol-book__cover { border-radius: 8px; overflow: hidden; background: var(--porcelain-100); }
        .ol-book__body { display: flex; flex-direction: column; gap: 5px; }
        .ol-book__body strong { font-size: 0.9rem; line-height: 1.75; color: var(--forest-900); }
        .ol-book__sous {
          font-size: 0.78rem;
          line-height: 1.8;
          color: var(--text-muted);
          display: -webkit-box;
          -webkit-line-clamp: 2;
          -webkit-box-orient: vertical;
          overflow: hidden;
        }
        .ol-book__prix { font-size: 0.82rem; font-weight: 700; color: var(--forest-700); }

        .ol-course-aside {
          position: sticky;
          top: 92px;
          display: grid;
          gap: 16px;
        }
        .ol-aside-card {
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          padding: 20px 20px 18px;
          box-shadow: var(--shadow);
        }
        .ol-aside-card__title {
          margin: 0 0 14px;
          font-size: 0.95rem;
          color: var(--forest-900);
        }
        .ol-aside-facts {
          display: grid;
          gap: 10px;
          margin: 0 0 18px;
        }
        .ol-aside-facts > div {
          display: flex;
          align-items: baseline;
          justify-content: space-between;
          gap: 10px;
          padding-block-end: 9px;
          border-block-end: 1px dashed var(--border);
        }
        .ol-aside-facts > div:last-child { border-block-end: 0; padding-block-end: 0; }
        .ol-aside-facts dt { font-size: 0.78rem; color: var(--text-muted); }
        .ol-aside-facts dd { margin: 0; font-size: 0.85rem; font-weight: 600; color: var(--forest-900); }
        .ol-aside-facts .ol-aside-facts__prix { color: var(--accent-text); font-weight: 800; }
        .ol-aside-card__hint {
          margin: 12px 0 0;
          font-size: 0.76rem;
          line-height: 1.9;
          color: var(--text-muted);
        }
        .ol-aside-toc {
          background: var(--porcelain-100);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          padding: 18px 20px;
        }
        .ol-aside-toc__title {
          margin: 0 0 10px;
          font-size: 0.82rem;
          color: var(--text-muted);
          letter-spacing: 0.02em;
        }
        .ol-aside-toc ol {
          margin: 0;
          padding: 0;
          list-style: none;
          display: grid;
          gap: 7px;
          counter-reset: toc;
        }
        .ol-aside-toc a {
          font-size: 0.85rem;
          color: var(--forest-800);
          text-decoration: none;
          line-height: 1.8;
        }
        .ol-aside-toc a:hover { color: var(--accent-text); text-decoration: underline; text-underline-offset: 3px; }

        .ol-band {
          display: flex;
          flex-wrap: wrap;
          align-items: center;
          justify-content: space-between;
          gap: 24px;
          background: var(--porcelain-100);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          padding: clamp(24px, 3.5vw, 38px);
        }
        .ol-band__text { flex: 1 1 460px; }
        .ol-band__text p {
          margin: 10px 0 0;
          font-size: 0.93rem;
          line-height: 1.95;
          color: var(--text-muted);
          max-inline-size: 62ch;
        }
        .ol-band__actions { display: flex; flex-wrap: wrap; gap: 10px; }


        /* ---------------------------------------------------------------- */
        /* Formateur — version compacte des pages de formation               */
        /* ---------------------------------------------------------------- */
        .ol-trainer__role {
          color: var(--accent-text);
          font-weight: 700;
          font-size: 0.97rem;
          margin: 0 0 18px;
          line-height: 1.9;
        }
        .ol-trainer__bio { max-inline-size: none; }
        .ol-trainer__bio p { color: var(--text-muted); }
        .ol-credentials {
          list-style: none;
          margin: 24px 0 0;
          padding: 22px 0 0;
          border-block-start: 1px solid var(--border);
          display: grid;
          gap: 12px;
        }
        .ol-credentials li {
          display: flex;
          gap: 10px;
          align-items: flex-start;
          font-size: 0.92rem;
          line-height: 1.9;
          color: var(--text-muted);
        }
        .ol-credentials svg { flex: none; margin-block-start: 4px; color: var(--forest-500); }

        .ol-trainer.ol-trainer--compact {
          display: grid;
          grid-template-columns: minmax(0, 210px) minmax(0, 1fr);
          gap: clamp(20px, 3vw, 34px);
          align-items: start;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          padding: clamp(20px, 3vw, 32px);
          box-shadow: var(--shadow);
        }
        .ol-trainer--compact .ip-portrait {
          margin: 0;
          max-inline-size: 210px;
        }
        .ol-trainer--compact .ip-portrait__frame {
          position: relative;
          aspect-ratio: 4 / 5;
          border-radius: var(--radius);
          overflow: hidden;
          border: 1px solid var(--border-strong);
          background: var(--forest-900);
          box-shadow: var(--shadow);
        }
        .ol-trainer--compact .ip-portrait__frame img {
          inline-size: 100%;
          block-size: 100%;
          object-fit: cover;
          display: block;
        }
        .ol-trainer--compact .ip-portrait__fallback {
          position: absolute;
          inset: 0;
          display: grid;
          place-content: center;
          justify-items: center;
          gap: 10px;
          color: var(--inverse-text);
          background: var(--forest-900);
        }
        .ol-trainer--compact .ip-portrait__mono { font-size: 1.4rem; font-weight: 800; color: var(--inverse-fg-strong); }
        .ol-trainer--compact .ip-portrait__rule { inline-size: 34px; block-size: 2px; background: var(--accent-on-dark); }
        .ol-trainer--compact .ip-portrait__name { font-size: 0.72rem; color: var(--inverse-muted); }
        .ol-trainer--compact .ip-portrait__caption {
          margin-block-start: 8px;
          font-size: 0.72rem;
          line-height: 1.75;
          color: var(--text-muted);
          text-align: center;
        }
        .ol-trainer--compact h2 { font-size: 1.3rem; }
        .ol-trainer--compact .ol-trainer__role { font-size: 0.88rem; margin-block-end: 12px; }
        .ol-trainer--compact .ol-trainer__bio { font-size: 0.94rem; line-height: 2.05; }
        .ol-trainer--compact .ol-trainer__bio p:last-child { margin-block-end: 0; }
        .ol-trainer--compact .ol-credentials {
          margin-block-start: 16px;
          padding-block-start: 16px;
          gap: 9px;
        }
        .ol-trainer--compact .ol-credentials li { font-size: 0.85rem; line-height: 1.85; }
        @media (max-width: 860px) {
          .ol-trainer.ol-trainer--compact { grid-template-columns: 1fr; }
          .ol-trainer--compact .ip-portrait { max-inline-size: 170px; }
        }

        @media (max-width: 1024px) {
          .ol-course-layout { grid-template-columns: 1fr; }
          .ol-course-aside { position: static; order: -1; grid-template-columns: 1fr 1fr; }
          .ol-related-formations, .ol-books { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        }
        @media (max-width: 760px) {
          .ol-course-aside { grid-template-columns: 1fr; }
          .ol-difficulte { grid-template-columns: 1fr; }
          .ol-difficulte__solution { border-inline-start: 0; border-block-start: 1px solid var(--border); }
          .ol-article { grid-template-columns: 1fr; }
          .ol-article__img { aspect-ratio: 16 / 9; }
          .ol-article__body, [dir="rtl"] .ol-article__body { padding: 14px 16px 16px; }
        }
        @media (max-width: 560px) {
          .ol-related-formations, .ol-books { grid-template-columns: 1fr; }
          .ol-table tbody th { inline-size: auto; }
        }
      `}</style>
    </main>
  );
}
