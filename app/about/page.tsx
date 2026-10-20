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
      <section className="section section--tight">
        <div className="container">
          <p className="eyebrow">درباره ما</p>
          <h1 style={{ fontSize: "2.25rem" }}>آموزش فرمولاسیون، جدی و کاربردی</h1>
          <p className="lede">
            کاسمتیک‌پرو با هدف ساختن نسلی از فرمولیست‌های توانمند فارسی‌زبان شکل گرفت؛
            کسانی که نه‌تنها دستور پخت را حفظ می‌کنند، بلکه می‌دانند چرا هر جزء در فرمول حضور دارد.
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
                آموزش فرمولاسیون وقتی ارزش دارد که به محصول واقعی منجر شود. در تمام دوره‌ها و کتاب‌های ما،
                تمرکز بر «ساختن» است: از نوشتن بریف محصول تا آزمون پایداری و مستندسازی فرمول.
              </p>
              <p style={{ lineHeight: 2.1 }}>
                ما به انضباط آزمایشگاهی باور داریم: اندازه‌گیری، ثبت، تکرار و عیب‌یابی. همین انضباط است
                که تفاوت میان یک محصول دست‌ساز و یک محصول حرفه‌ای را رقم می‌زند.
              </p>
              <div style={{ display: "flex", gap: 30, marginTop: 26, flexWrap: "wrap" }}>
                {[
                  { n: "+۱٬۲۰۰", t: "هنرجو" },
                  { n: "+۶", t: "دوره تخصصی" },
                  { n: "+۳", t: "کتاب دیجیتال" },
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
              { t: "صحت علمی", d: "هر محتوا پیش از انتشار، از فیلتر دانش فنی و تجربه عملی می‌گذرد." },
              { t: "کاربردپذیری", d: "آنچه آموزش می‌دهیم را خودمان در آزمایشگاه اجرا کرده‌ایم." },
              { t: "دسترسی عادلانه", d: "قیمت‌گذاری منصفانه و پشتیبانی واقعی، حق هر یادگیرنده است." },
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
