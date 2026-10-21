import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL } from "@/lib/seo";
export const metadata = {
  ...alternates("/about"),
  title: "درباره ما — کاسمتیک‌پرو",
  description: "آکادمی تخصصی آموزش فرمولاسیون آرایشی و بهداشتی؛ رسالت آموزشی، روش کار و تیم علمی ما در یک نگاه.",
};

export default function AboutPage() {
  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "AboutPage",
          name: "درباره کاسمتیک‌پرو",
          description: "آکادمی تخصصی آموزش فرمولاسیون آرایشی و بهداشتی؛ رسالت آموزشی، روش کار و تیم علمی ما در یک نگاه.",
          url: new URL("/about", SITE_URL).toString(),
          inLanguage: "fa-IR",
          mainEntity: { "@type": "Organization", name: "کاسمتیک‌پرو", url: SITE_URL },
        }}
      />
      <section className="page-hero">
        <div className="container">
          <p className="eyebrow">درباره ما</p>
          <h1 style={{ marginBottom: 10 }}>آموزش فرمولاسیون، جدی و کاربردی</h1>
          <p className="lede">
            کاسمتیک‌پرو با هدف ساختن نسلی از فرمولیست‌های توانمند فارسی‌زبان شکل گرفت؛
            کسانی که نه‌تنها دستور پخت را حفظ می‌کنند، بلکه می‌دانند چرا هر جزء در فرمول حضور دارد.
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
                آموزش فرمولاسیون وقتی ارزش دارد که به محصول واقعی منجر شود. در تمام دوره‌ها و کتاب‌های ما،
                تمرکز بر «ساختن» است: از نوشتن بریف محصول تا آزمون پایداری و مستندسازی فرمول.
              </p>
              <p>
                ما به انضباط آزمایشگاهی باور داریم: اندازه‌گیری، ثبت، تکرار و عیب‌یابی. همین انضباط است
                که تفاوت میان یک محصول دست‌ساز و یک محصول حرفه‌ای را رقم می‌زند.
              </p>
              <div className="about-stats">
                {[
                  { n: "+۱٬۲۰۰", t: "هنرجو" },
                  { n: "۳۱", t: "دوره تخصصی" },
                  { n: "۵۵", t: "کتاب دیجیتال" },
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
              { t: "صحت علمی", d: "هر محتوا پیش از انتشار، از فیلتر دانش فنی و تجربه عملی می‌گذرد." },
              { t: "کاربردپذیری", d: "آنچه آموزش می‌دهیم را خودمان در آزمایشگاه اجرا کرده‌ایم." },
              { t: "دسترسی عادلانه", d: "قیمت‌گذاری منصفانه و پشتیبانی واقعی، حق هر یادگیرنده است." },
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
