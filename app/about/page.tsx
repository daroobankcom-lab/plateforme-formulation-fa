import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL } from "@/lib/seo";
import { lireArticlesResumes, lireCours, lireLivresPublies } from "@/lib/catalog";
import { num } from "@/lib/store";
export const metadata = {
  ...alternates("/about"),
  title: "درباره کاسمتیک‌پرو | آموزش فرمولاسیون آرایشی",
  description: "با ساختار آموزشی کاسمتیک‌پرو آشنا شوید: دوره‌های فرمولاسیون آرایشی، کتاب‌های دیجیتال و مقالات تخصصی درباره محصولات پوست و مو.",
};

export default function AboutPage() {
  const courseCount = lireCours().length;
  const bookCount = lireLivresPublies().length;
  const articleCount = lireArticlesResumes().filter((article) => !article.noindex).length;

  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "AboutPage",
          name: "درباره کاسمتیک‌پرو",
          description: "مجموعه‌ای فارسی از دوره‌ها، کتاب‌های دیجیتال و مقاله‌های تخصصی درباره فرمولاسیون آرایشی و بهداشتی.",
          url: new URL("/about", SITE_URL).toString(),
          inLanguage: "fa-IR",
          mainEntity: { "@type": "Organization", name: "کاسمتیک‌پرو", url: SITE_URL },
        }}
      />
      <section className="section section--tight">
        <div className="container">
          <p className="eyebrow">درباره ما</p>
          <h1 style={{ fontSize: "2.25rem" }}>آموزش فرمولاسیون آرایشی و بهداشتی؛ ساختار و محتوا</h1>
          <p className="lede">
            کاسمتیک‌پرو مجموعه‌ای فارسی از دوره‌ها، کتاب‌های دیجیتال و مقاله‌های تخصصی درباره طراحی
            محصولات آرایشی و بهداشتی است؛ از شناخت مواد اولیه و فرایند ساخت تا پایداری و کنترل کیفیت.
          </p>
        </div>
      </section>

      <section className="section" style={{ paddingTop: 10 }}>
        <div className="container">
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 48, alignItems: "center" }} className="about-grid">
            <div>
              <img
                src="/images/about-lab.jpg"
                alt="میز کار فرمولاسیون"
                style={{ borderRadius: 16, width: "100%", height: 380, objectFit: "cover", border: "1px solid var(--line)" }}
              />
            </div>
            <div>
              <h2 style={{ fontSize: "1.65rem" }}>چرا ما متفاوتیم؟</h2>
              <p style={{ lineHeight: 2.1 }}>
                محتوای آموزشی از مبانی طراحی فرمول تا موضوعات تخصصی پوست، مو، شوینده، صابون و ارزیابی
                محصول را پوشش می‌دهد. هدف، توضیح نقش مواد و مراحل تصمیم‌گیری در کنار فرمول‌نویسی است.
              </p>
              <p style={{ lineHeight: 2.1 }}>
                در هر موضوع می‌توانید ابتدا مقاله یا کتاب مرتبط را مرور کنید و سپس از میان دوره‌های
                ویدیویی، مسیر متناسب با سطح و مسئله خود را انتخاب کنید. ادعاهای ایمنی و کارایی محصول
                نهایی همچنان به آزمون و بررسی تخصصی نیاز دارند.
              </p>
              <div style={{ display: "flex", gap: 30, marginTop: 26, flexWrap: "wrap" }}>
                {[
                  { n: num(courseCount), t: "دوره ویدیویی" },
                  { n: num(bookCount), t: "کتاب دیجیتال" },
                  { n: num(articleCount), t: "مقاله آموزشی" },
                ].map((s) => (
                  <div key={s.t}>
                    <div style={{ fontSize: "1.7rem", fontWeight: 800, color: "var(--pine-d)" }}>{s.n}</div>
                    <div className="meta">{s.t}</div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="section section--cream">
        <div className="container">
          <h2 style={{ fontSize: "1.75rem", textAlign: "center", marginBottom: 36 }}>ارزش‌های ما</h2>
          <div className="grid grid--3">
            {[
              { t: "ساختار آموزشی", d: "مقاله‌ها، کتاب‌ها و دوره‌ها موضوعات فرمولاسیون را از مبانی تا انتخاب مواد و فرایند ساخت پوشش می‌دهند." },
              { t: "شفافیت درباره آزمون", d: "محتوای آموزشی جایگزین آزمون ایمنی، کنترل کیفیت یا تأیید مقرراتی محصول نهایی نیست." },
              { t: "یادگیری فارسی", d: "منابع دیجیتال و دوره‌های فارسی درباره محصولات پوست، مو، شوینده و موضوعات مرتبط را یک‌جا مرور کنید." },
            ].map((v) => (
              <div key={v.t} className="card" style={{ padding: 28 }}>
                <h3 style={{ fontSize: "1.12rem" }}>{v.t}</h3>
                <p className="muted" style={{ margin: 0, lineHeight: 2 }}>{v.d}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <style>{`@media (max-width: 880px){.about-grid{grid-template-columns:1fr !important}}`}</style>
    </main>
  );
}
