import Link from "next/link";
import { notFound } from "next/navigation";
import { lireArticle, lireArticles } from "@/lib/catalog";
import { dateFa } from "@/lib/store";
import JsonLd from "@/components/JsonLd";
import { alternates } from "@/lib/seo";

export const dynamic = "force-dynamic";

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props) {
  const { slug } = await params;
  const a = lireArticle(slug);
  return {
    title: (a ? a.titre + " — " : "") + "وبلاگ",
    description: a?.extrait,
    ...alternates(`/blog/${slug}`),
  };
}

export default async function ArticlePage({ params }: Props) {
  const { slug } = await params;
  const article = lireArticle(slug);
  if (!article) notFound();

  const autres = lireArticles()
    .filter((a) => a.slug !== slug)
    .slice(0, 2);

  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";
  const urlArticle = `${siteUrl}/blog/${article.slug}`;

  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "Article",
          headline: article.titre,
          description: article.extrait,
          url: urlArticle,
          datePublished: article.date,
          dateModified: article.date,
          inLanguage: "fa",
          author: { "@type": "Organization", name: article.auteur },
          publisher: {
            "@type": "Organization",
            name: "کاسمتیک‌پرو",
            url: siteUrl,
            logo: { "@type": "ImageObject", url: `${siteUrl}/icon.svg` },
          },
          mainEntityOfPage: urlArticle,
        }}
      />
      <section className="section section--tight">
        <div className="container" style={{ maxWidth: 780 }}>
          <p style={{ fontSize: "0.88rem", color: "var(--mut)", marginBottom: 20 }}>
            <Link href="/blog">وبلاگ</Link>
            <span aria-hidden="true"> / </span>
            <span>{article.categorie}</span>
          </p>
          <span className="badge badge--pine" style={{ marginBottom: 12 }}>
            {article.categorie}
          </span>
          <h1 style={{ fontSize: "2.15rem", lineHeight: 1.55 }}>{article.titre}</h1>
          <p className="meta" style={{ marginBottom: 30 }}>
            {article.auteur} · {dateFa(article.date)}
          </p>

          <article style={{ fontSize: "1.05rem", lineHeight: 2.2 }}>
            {article.blocs.map((b, i) => {
              if (b.t === "h2") return <h2 key={i} style={{ fontSize: "1.4rem", marginTop: 34 }}>{b.c}</h2>;
              if (b.t === "h3") return <h3 key={i} style={{ fontSize: "1.15rem", marginTop: 26 }}>{b.c}</h3>;
              if (b.t === "quote")
                return (
                  <blockquote
                    key={i}
                    style={{
                      margin: "24px 0",
                      padding: "16px 22px",
                      borderInlineStart: "4px solid var(--brass)",
                      background: "var(--brass-l)",
                      borderRadius: 10,
                      fontStyle: "italic",
                    }}
                  >
                    {b.c}
                  </blockquote>
                );
              if (b.t === "ul")
                return (
                  <ul key={i} style={{ paddingInlineStart: 22, margin: "16px 0" }}>
                    {b.items.map((it, j) => (
                      <li key={j} style={{ marginBottom: 8 }}>
                        {it}
                      </li>
                    ))}
                  </ul>
                );
              return <p key={i} style={{ margin: "0 0 18px" }}>{b.c}</p>;
            })}
          </article>

          <hr className="divider" />

          <div style={{ background: "var(--cream)", borderRadius: 14, padding: "26px 30px" }}>
            <h2 style={{ fontSize: "1.25rem", marginBottom: 8 }}>این مطلب را دوست داشتید؟</h2>
            <p className="muted" style={{ margin: "0 0 16px" }}>
              در دوره‌های ما، این مفاهیم را با تمرین عملی و پشتیبانی می‌آموزید.
            </p>
            <Link href="/courses" className="btn btn--primary">
              مشاهده دوره‌ها ←
            </Link>
          </div>

          {autres.length > 0 && (
            <div style={{ marginTop: 44 }}>
              <h2 style={{ fontSize: "1.3rem", marginBottom: 16 }}>مقالات بیشتر</h2>
              <div className="grid grid--2">
                {autres.map((a) => (
                  <Link key={a.slug} href={"/blog/" + a.slug} className="card" style={{ padding: 20, textDecoration: "none", color: "inherit" }}>
                    <span className="badge badge--pine" style={{ alignSelf: "flex-start", marginBottom: 10 }}>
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
