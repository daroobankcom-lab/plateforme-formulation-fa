import BlogCatalog from "@/components/BlogCatalog";
import { lireArticlesResumes } from "@/lib/catalog";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL, descriptionSeo } from "@/lib/seo";

export const dynamic = "force-dynamic";

export const metadata = {
  ...alternates("/blog"),
  title: "وبلاگ آموزشی و دانشنامه تخصصی فرمولاسیون آرایشی ایران",
  description:
    "بیش از ۱۰۰ مقاله جامع و آزمایشگاهی درباره فرمولاسیون آرایشی و بهداشتی، درموکازمتیک، امولسیون‌ها، سورفکتانت‌ها، صابون‌سازی و کنترل کیفیت ویژه بازار و اقلیم ایران.",
};

export default function BlogPage() {
  const articles = lireArticlesResumes();

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "Blog",
    name: "وبلاگ تخصصی فرمولاسیون آرایشی",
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
      <section className="section section--tight page-intro">
        <div className="container">
          <p className="eyebrow">دانشنامه و وبلاگ تخصصی آزمایشگاه</p>
          <h1 style={{ fontSize: "2.25rem" }}>مقالات و تجربه‌های عمیق فرمولاسیون آرایشی</h1>
          <p className="lede">
            راهنماهای جامع، انسانی و آزمایشگاهی از دل بنچ فرمولاسیون؛ طراحی‌شده بر اساس نیازهای پوست و موی ایرانی، شرایط اقلیمی ایران و استانداردهای جهانی.
          </p>
        </div>
      </section>

      <section className="section" style={{ paddingTop: 20 }}>
        <div className="container">
          <BlogCatalog articles={articles} />
        </div>
      </section>
    </main>
  );
}
