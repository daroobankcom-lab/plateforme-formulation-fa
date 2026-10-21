import BlogCatalog from "@/components/BlogCatalog";
import { lireArticlesResumes } from "@/lib/catalog";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL, descriptionSeo } from "@/lib/seo";

export const dynamic = "force-dynamic";

export const metadata = {
  ...alternates("/blog"),
  title: "مقالات فرمولاسیون آرایشی و بهداشتی | وبلاگ کاسمتیک‌پرو",
  description:
    "مقاله‌های فرمولاسیون آرایشی و بهداشتی درباره امولسیون، مواد اولیه، مراقبت پوست و مو، شامپو، صابون، نگهدارنده و کنترل کیفیت.",
};

export default function BlogPage() {
  // Les articles temporairement noindex restent accessibles par leur URL, mais
  // ne sont pas promus depuis l'index éditorial tant que leur corps est dupliqué.
  const articles = lireArticlesResumes().filter((article) => !article.noindex);

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "Blog",
    name: "مقالات فرمولاسیون آرایشی و بهداشتی",
    url: new URL("/blog", SITE_URL).toString(),
    inLanguage: "fa-IR",
    blogPost: articles.slice(0, 20).map((a) => ({
      "@type": "BlogPosting",
      headline: a.titre,
      url: new URL(`/blog/${a.slug}`, SITE_URL).toString(),
      description: descriptionSeo(a.extrait),
      datePublished: a.date,
      articleSection: a.categorie,
    })),
  };

  return (
    <main>
      <JsonLd data={jsonLd} />
      <section className="page-hero">
        <div className="container page-hero__row">
          <div>
            <p className="eyebrow">دانشنامه تخصصی</p>
            <h1 style={{ marginBottom: 10 }}>مقالات فرمولاسیون آرایشی و بهداشتی</h1>
            <p className="lede">
              مقاله‌های آموزشی درباره انتخاب مواد اولیه، امولسیون‌ها و محصولات مراقبت پوست و مو؛
              همراه با موضوعاتی مانند شامپو، صابون‌سازی، نگهدارنده، پایداری و ارزیابی کیفیت.
            </p>
          </div>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <BlogCatalog articles={articles} />
        </div>
      </section>
    </main>
  );
}
