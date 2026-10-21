import Link from "next/link";
import { notFound } from "next/navigation";
import JsonLd from "@/components/JsonLd";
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
    robots: a?.noindex ? { index: false, follow: true } : undefined,
    ...alternates(`/blog/${slug}`),
  };
}

export default async function ArticlePage({ params }: Props) {
  const { slug } = await params;
  const article = lireArticle(slug);
  if (!article) notFound();

  const coursLie = article.coursLie ? lireCoursParSlug(article.coursLie) : null;

  const tous = lireArticles();
  const ordreParSlug = new Map(tous.map((a, index) => [a.slug, index]));
  const rang = ordreParSlug.get(slug) ?? 0;
  // Nearby links within the same category keep the editorial path contextual.
  const autres = tous
    .filter((a) => a.slug !== slug && !a.noindex && a.categorie === article.categorie)
    .sort((a, b) => Math.abs((ordreParSlug.get(a.slug) ?? 0) - rang) - Math.abs((ordreParSlug.get(b.slug) ?? 0) - rang))
    .slice(0, 3);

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
    <main className="detail-page">
      <JsonLd data={jsonLd} />
      <section className="section section--tight">
        <div className="container" style={{ maxWidth: 840 }}>
          <p style={{ fontSize: "0.88rem", color: "var(--mut)", marginBottom: 20 }}>
            <Link href="/blog">وبلاگ تخصصی</Link>
            <span aria-hidden="true"> / </span>
            <span>{article.categorie}</span>
          </p>

          <div style={{ display: "flex", gap: 8, flexWrap: "wrap", marginBottom: 14 }}>
            <span className="badge badge--pine">{article.categorie}</span>
            {article.tempsLecture && (
              <span className="badge badge--line">زمان مطالعه: {num(article.tempsLecture)} دقیقه</span>
            )}
          </div>

          <h1 style={{ fontSize: "2.15rem", lineHeight: 1.55 }}>{article.titre}</h1>
          <p className="lede" style={{ margin: "10px 0 14px", maxWidth: 780 }}>
            {article.extrait}
          </p>
          <p className="meta" style={{ marginBottom: 24 }}>
            {article.auteur} · {dateFa(article.date)}
          </p>

          {article.image && (
            <figure
              style={{
                margin: "0 0 32px",
                borderRadius: "var(--radius)",
                overflow: "hidden",
                border: "1px solid var(--line)",
                background: "var(--cream)",
                boxShadow: "var(--shadow)",
              }}
            >
              <img
                src={article.image}
                alt={article.titre}
                style={{ width: "100%", maxHeight: 440, objectFit: "cover", display: "block" }}
              />
            </figure>
          )}

          <article className="article-content" style={{ fontSize: "1.06rem", lineHeight: 2.2 }}>
            {article.blocs.map((b, i) => {
              if (b.t === "h2")
                return (
                  <h2 key={i} style={{ fontSize: "1.45rem", marginTop: 38, marginBottom: 14 }}>
                    {b.c}
                  </h2>
                );
              if (b.t === "h3")
                return (
                  <h3 key={i} style={{ fontSize: "1.18rem", marginTop: 28, marginBottom: 10 }}>
                    {b.c}
                  </h3>
                );
              if (b.t === "img")
                return (
                  <figure
                    key={i}
                    style={{
                      margin: "28px 0",
                      borderRadius: "var(--radius)",
                      overflow: "hidden",
                      border: "1px solid var(--line)",
                      background: "var(--white)",
                      boxShadow: "var(--shadow)",
                    }}
                  >
                    <img
                      src={b.src}
                      alt={b.alt}
                      loading="lazy"
                      style={{
                        width: "100%",
                        maxHeight: 420,
                        objectFit: b.src.endsWith(".svg") ? "contain" : "cover",
                        display: "block",
                        background: "var(--paper)",
                      }}
                    />
                    {b.legende && (
                      <figcaption
                        style={{
                          padding: "12px 18px",
                          fontSize: "0.88rem",
                          color: "var(--mut)",
                          background: "var(--cream)",
                          borderTop: "1px solid var(--line)",
                          lineHeight: 1.7,
                        }}
                      >
                        {b.legende}
                      </figcaption>
                    )}
                  </figure>
                );
              if (b.t === "quote")
                return (
                  <blockquote
                    key={i}
                    style={{
                      margin: "26px 0",
                      padding: "18px 24px",
                      borderInlineStart: "4px solid var(--brass)",
                      background: "var(--brass-l)",
                      borderRadius: "var(--radius-s)",
                      fontStyle: "italic",
                    }}
                  >
                    {b.c}
                  </blockquote>
                );
              if (b.t === "ul")
                return (
                  <ul key={i} style={{ paddingInlineStart: 22, margin: "18px 0" }}>
                    {b.items.map((it, j) => (
                      <li key={j} style={{ marginBottom: 10 }}>
                        {it}
                      </li>
                    ))}
                  </ul>
                );
              return (
                <p key={i} style={{ margin: "0 0 18px" }}>
                  {b.c}
                </p>
              );
            })}
          </article>

          <hr className="divider" />

          <div
            style={{
              background: "var(--cream)",
              borderRadius: "var(--radius)",
              padding: "26px 30px",
              border: "1px solid var(--line)",
            }}
          >
            <h2 style={{ fontSize: "1.25rem", marginBottom: 8 }}>
              {coursLie ? `دوره تخصصی مرتبط: ${coursLie.titre}` : "این مبحث آزمایشگاهی را عمیق‌تر دنبال کنید"}
            </h2>
            <p className="muted" style={{ margin: "0 0 16px" }}>
              {coursLie
                ? resumeComplet(coursLie.resume, coursLie.description)
                : "برای ادامه مطالعه، دوره‌های ویدیویی و کتاب‌های دیجیتال مرتبط با این حوزه را مرور کنید."}
            </p>
            <div style={{ display: "flex", gap: 12, flexWrap: "wrap" }}>
              {coursLie && (
                <Link href={`/courses/${coursLie.slug}`} className="btn btn--primary">
                  مشاهده دوره تخصصی ←
                </Link>
              )}
              <Link href="/courses" className={coursLie ? "btn btn--ghost" : "btn btn--primary"}>
                همه دوره‌های فرمولاسیون
              </Link>
              <Link href="/books" className="btn btn--ghost">
                فروشگاه کتاب‌های آزمایشگاهی
              </Link>
            </div>
          </div>

          {autres.length > 0 && (
            <div style={{ marginTop: 44 }}>
              <h2 style={{ fontSize: "1.3rem", marginBottom: 16 }}>مقالات مرتبط در همین حوزه</h2>
              <div className="grid grid--3">
                {autres.map((a) => (
                  <Link
                    key={a.slug}
                    href={"/blog/" + a.slug}
                    className="card"
                    style={{ padding: 20, textDecoration: "none", color: "inherit" }}
                  >
                    <span
                      className="badge badge--pine"
                      style={{ alignSelf: "flex-start", marginBottom: 10 }}
                    >
                      {a.categorie}
                    </span>
                    <strong style={{ fontSize: "1.02rem", lineHeight: 1.7 }}>{a.titre}</strong>
                  </Link>
                ))}
              </div>
            </div>
          )}
        </div>
      </section>
    </main>
  );
}
