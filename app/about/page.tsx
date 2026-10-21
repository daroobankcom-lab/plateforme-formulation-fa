import JsonLd from "@/components/JsonLd";
import { lireArticlesResumes, lireCours, lireLivresPublies } from "@/lib/catalog";
import { num } from "@/lib/store";
import { alternates, SITE_URL } from "@/lib/seo";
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
      <section className="page-hero">
        <div className="container">
          <p className="eyebrow">درباره ما</p>
          <h1 style={{ marginBottom: 10 }}>آموزش فرمولاسیون آرایشی و بهداشتی؛ ساختار و محتوا</h1>
          <p className="lede">
            کاسمتیک‌پرو مجموعه‌ای فارسی از دوره‌ها، کتاب‌های دیجیتال و مقاله‌های تخصصی درباره طراحی
            محصولات آرایشی و بهداشتی است؛ از شناخت مواد اولیه و فرایند ساخت تا پایداری و کنترل کیفیت.
          </p>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <div className="fiche-grid" style={{ alignItems: "center" }}>
            <div className="about-photo">
              <img
                src="/images/about-lab.jpg"
                alt="میز کار فرمولاسیون"
              />
            </div>
            <div className="prose" style={{ maxWidth: "none" }}>
              <p className="eyebrow">چرا ما متفاوتیم؟</p>
              <h2 style={{ fontSize: "1.6rem", marginTop: 4 }}>انضباط آزمایشگاهی، به زبان ساده</h2>
              <p>
                محتوای آموزشی از مبانی طراحی فرمول تا موضوعات تخصصی پوست، مو، شوینده، صابون و ارزیابی
                محصول را پوشش می‌دهد. هدف، توضیح نقش مواد و مراحل تصمیم‌گیری در کنار فرمول‌نویسی است.
              </p>
              <p>
                در هر موضوع می‌توانید ابتدا مقاله یا کتاب مرتبط را مرور کنید و سپس از میان دوره‌های
                ویدیویی، مسیر متناسب با سطح و مسئله خود را انتخاب کنید. ادعاهای ایمنی و کارایی محصول
                نهایی همچنان به آزمون و بررسی تخصصی نیاز دارند.
              </p>
              <div className="about-stats">
                {[
                  { n: num(courseCount), t: "دوره ویدیویی" },
                  { n: num(bookCount), t: "کتاب دیجیتال" },
                  { n: num(articleCount), t: "مقاله آموزشی" },
                ].map((s) => (
                  <div key={s.t}>
                    <div className="stat__n" style={{ color: "var(--forest-700)" }}>{s.n}</div>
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
          <h2 style={{ textAlign: "center", marginBlockEnd: "36px" }}>ارزش‌های ما</h2>
          <div className="grid grid--3 grid--loose">
            {[
              { t: "ساختار آموزشی", d: "مقاله‌ها، کتاب‌ها و دوره‌ها موضوعات فرمولاسیون را از مبانی تا انتخاب مواد و فرایند ساخت پوشش می‌دهند." },
              { t: "شفافیت درباره آزمون", d: "محتوای آموزشی جایگزین آزمون ایمنی، کنترل کیفیت یا تأیید مقرراتی محصول نهایی نیست." },
              { t: "یادگیری فارسی", d: "منابع دیجیتال و دوره‌های فارسی درباره محصولات پوست، مو، شوینده و موضوعات مرتبط را یک‌جا مرور کنید." },
            ].map((v, i) => (
              <div key={v.t} className="feature-card" style={{ textAlign: "start" }}>
                <span className="feature-icon" aria-hidden="true" style={{ background: "var(--saffron-50)", borderColor: "var(--saffron-100)", color: "var(--saffron-700)", fontSize: ".9rem", fontWeight: 800 }}>
                  ۰{i + 1}
                </span>
                <h3>{v.t}</h3>
                <p>{v.d}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <style>{`
        .about-photo { position: relative }
        .about-photo::after {
          content: ""; position: absolute; inset-inline-start: -14px; inset-block-end: -14px;
          inline-size: 120px; block-size: 120px; border: 2px solid var(--saffron-200);
          border-radius: var(--radius); z-index: -1;
        }
        .about-photo img {
          border-radius: var(--radius-l);
          width: 100%;
          block-size: clamp(260px, 38vw, 400px);
          object-fit: cover;
          display: block;
          border: 1px solid var(--border);
          box-shadow: var(--shadow-l);
        }
        .about-stats { display: flex; gap: 40px; margin-top: 26px; flex-wrap: wrap; border-block-start: 1px solid var(--border); padding-block-start: 22px }
        .about-stats .stat__n { font-size: 1.6rem }
        @media (max-width: 900px) { .fiche-grid { grid-template-columns: 1fr } }
      `}</style>
    </main>
  );
}
