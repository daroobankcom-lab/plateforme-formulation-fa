import Link from "next/link";
import { notFound } from "next/navigation";
import JsonLd from "@/components/JsonLd";
import Icon from "@/components/Icon";
import { lireArticle, lireArticles, lireCoursParSlug } from "@/lib/catalog";
import { dateFa, num } from "@/lib/store";
import { alternates, SITE_URL, titreSeoMarque, descriptionSeo, resumeComplet } from "@/lib/seo";

export const dynamic = "force-dynamic";

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props) {
  const { slug } = await params;
  const a = lireArticle(slug);
  return {
    title: titreSeoMarque(a?.titre, "کاسمتیک‌پرو"),
    description: descriptionSeo(a?.extrait),
    ...alternates(`/blog/${slug}`),
  };
}

export default async function ArticlePage({ params }: Props) {
  const { slug } = await params;
  const article = lireArticle(slug);
  if (!article) notFound();

  const coursLie = article.coursLie ? lireCoursParSlug(article.coursLie) : null;

  const tous = lireArticles();
  const total = tous.length;
  const rang = Math.max(0, tous.findIndex((a) => a.slug === slug));

  // 1) Deux voisins « en anneau » : l'article de rang N cite ceux de rangs N+1
  //    et N+2 (modulo le nombre total). Dans un anneau, CHAQUE article est cité
  //    par exactement deux autres — donc aucun article ne reste orphelin.
  const anneau = [tous[(rang + 1) % total], tous[(rang + 2) % total]].filter(Boolean);

  // 2) Deux articles de la même catégorie, pour la pertinence thématique.
  const thematiques = tous.filter(
    (a) => a.slug !== slug && a.categorie === article.categorie,
  );

  // 3) Fusion sans doublon : l'anneau passe en premier, car c'est lui qui
  //    garantit la couverture ; la pertinence thématique complète ensuite.
  const vus = new Set([slug]);
  const autres = [];
  for (const a of [...anneau, ...thematiques, ...tous]) {
    if (autres.length >= 3) break;
    if (a?.slug && !vus.has(a.slug)) {
      vus.add(a.slug);
      autres.push(a);
    }
  }

  const articleUrl = new URL(`/blog/${article.slug}`, SITE_URL).toString();
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "BlogPosting",
    headline: article.titre,
    description: article.extrait,
    url: articleUrl,
    datePublished: article.date,
    dateModified: article.date,
    inLanguage: "fa-IR",
    author: {
      "@type": "Organization",
      name: article.auteur,
    },
    publisher: {
      "@type": "Organization",
      name: "کاسمتیک‌پرو",
      url: SITE_URL,
      logo: { "@type": "ImageObject", url: new URL("/icon.svg", SITE_URL).toString() },
    },
    mainEntityOfPage: articleUrl,
    image: article.image ? new URL(article.image, SITE_URL).toString() : undefined,
    articleSection: article.categorie,
  };

  return (
    <main>
      <JsonLd data={jsonLd} />

      {/* En-tête éditorial de l'article */}
      <header className="hero hero--plain">
        <div className="container article-head">
          <p className="breadcrumbs" style={{ color: "var(--inverse-muted)" }}>
            <Link href="/blog" style={{ color: "var(--inverse-muted)" }}>وبلاگ تخصصی</Link>
            <span aria-hidden="true"> / </span>
            {article.categorie}
          </p>
          <div style={{ display: "flex", gap: 8, flexWrap: "wrap", marginBlockEnd: 16 }}>
            <span className="badge badge--inverse">{article.categorie}</span>
            {article.tempsLecture && (
              <span className="badge badge--inverse-muted">
                زمان مطالعه: {num(article.tempsLecture)} دقیقه
              </span>
            )}
          </div>
          <h1 style={{ maxWidth: "26ch", fontSize: "clamp(1.8rem, 1.15rem + 2.6vw, 2.7rem)", lineHeight: 1.5 }}>{article.titre}</h1>
          <p className="article-byline">
            {article.auteur} <span aria-hidden="true">·</span> {dateFa(article.date)}
          </p>
        </div>
      </header>

      <article className="container article-content">
        {article.image && (
          <figure className="article-figure article-figure--cover">
            <img
              src={article.image}
              alt={article.titre}
            />
          </figure>
        )}

        <div className="prose" style={{ maxWidth: "none", marginInline: "auto" }}>
          {article.blocs.map((b, i) => {
            if (b.t === "h2")
              return <h2 key={i}>{b.c}</h2>;
            if (b.t === "h3")
              return <h3 key={i}>{b.c}</h3>;
            if (b.t === "img")
              return (
                <figure key={i} className="article-figure">
                  <img src={b.src} alt={b.alt} loading="lazy" />
                  {b.legende && <figcaption>{b.legende}</figcaption>}
                </figure>
              );
            if (b.t === "quote")
              return <blockquote key={i}>{b.c}</blockquote>;
            if (b.t === "ul")
              return (
                <ul key={i}>
                  {b.items.map((it, j) => (
                    <li key={j}>{it}</li>
                  ))}
                </ul>
              );
            return <p key={i}>{b.c}</p>;
          })}
        </div>

        <hr className="divider" />

        <div className="panel panel--tint article-cta">
          <div>
            <p className="eyebrow" style={{ marginBottom: 6 }}>ادامه یادگیری</p>
            <h2 style={{ fontSize: "1.25rem", marginBottom: 8 }}>
              {coursLie ? `دوره تخصصی مرتبط: ${coursLie.titre}` : "این مبحث آزمایشگاهی را عمیق‌تر دنبال کنید"}
            </h2>
            <p className="muted" style={{ margin: 0, lineHeight: 2 }}>
              {coursLie
                ? resumeComplet(coursLie.resume, coursLie.description)
                : "در دوره‌ها و کتاب‌های آزمایشگاهی ما، این مفاهیم را با فرمول‌های کامل، محاسبات دقیق و پروتکل‌های کنترل کیفیت BPL می‌آموزید."}
            </p>
          </div>
          <div className="cta-actions">
            {coursLie && (
              <Link href={`/courses/${coursLie.slug}`} className="btn btn--primary">
                مشاهده دوره تخصصی ←
              </Link>
            )}
            <Link href="/courses" className={coursLie ? "btn btn--ghost" : "btn btn--primary"}>
              همه دوره‌های فرمولاسیون
            </Link>
            <Link href="/books" className="btn btn--ghost">
              فروشگاه کتاب‌ها
            </Link>
          </div>
        </div>

        {autres.length > 0 && (
          <section className="article-related">
            <h2 style={{ fontSize: "1.3rem", marginBottom: 16 }}>مقالات مرتبط در همین حوزه</h2>
            <div className="grid grid--3">
              {autres.map((a) => (
                <Link
                  key={a.slug}
                  href={"/blog/" + a.slug}
                  className="card"
                  style={{ textDecoration: "none", color: "inherit" }}
                >
                  <div className="card-body" style={{ padding: 20 }}>
                    <span className="badge badge--pine" style={{ alignSelf: "flex-start", marginBottom: 10 }}>
                      {a.categorie}
                    </span>
                    <strong style={{ fontSize: "1rem", lineHeight: 1.75 }}>{a.titre}</strong>
                    <span className="meta" style={{ marginTop: 10, display: "flex", alignItems: "center", gap: 6 }}>
                      <Icon name="clock" size={14} />
                      {a.tempsLecture ? `${num(a.tempsLecture)} دقیقه مطالعه` : dateFa(a.date)}
                    </span>
                  </div>
                </Link>
              ))}
            </div>
          </section>
        )}
      </article>
    </main>
  );
}
