import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import Icon from "@/components/Icon";
import { alternates, SITE_URL } from "@/lib/seo";

export const metadata = {
  ...alternates("/in-person"),
  title: "کارگاه حضوری فرمولاسیون آرایشی | کاسمتیک‌پرو",
  description: "کارگاه حضوری فرمولاسیون آرایشی و بهداشتی درباره کرم، شامپو و پایداری محصول؛ شهر، تاریخ، ظرفیت و شهریه هر نوبت پس از نهایی‌شدن برنامه اعلام می‌شود.",
};

const ATELIERS = [
  {
    icon: "droplets" as const,
    title: "کرم و امولسیون",
    text: "موضوع‌های قابل بررسی: انتخاب امولسیفایر، ترتیب افزودن، فرایند ساخت و ارزیابی بافت.",
  },
  {
    icon: "droplet" as const,
    title: "شوینده و شامپو",
    text: "موضوع‌های قابل بررسی: سامانه سورفکتانت، کف، ویسکوزیته، pH و انتخاب نگهدارنده.",
  },
  {
    icon: "flask" as const,
    title: "عیب‌یابی و پایداری",
    text: "موضوع‌های قابل بررسی: طراحی آزمون، مشاهده ناپایداری و شیوه مستندسازی نتایج.",
  },
];

const JSON_LD = {
  "@context": "https://schema.org",
  "@type": "WebPage",
  name: "اطلاعات کارگاه حضوری فرمولاسیون آرایشی",
  description:
    "موضوعات پیشنهادی کارگاه حضوری فرمولاسیون آرایشی و بهداشتی؛ شهر، تاریخ، ظرفیت، پیش‌نیاز و شهریه پس از نهایی‌شدن هر نوبت اعلام می‌شود.",
  url: new URL("/in-person", SITE_URL).toString(),
  inLanguage: "fa-IR",
  provider: { "@type": "Organization", name: "کاسمتیک‌پرو", url: SITE_URL },
};

export default function InPersonPage() {
  return (
    <main>
      <JsonLd data={JSON_LD} />
      <section className="hero hero--plain mode-hero">
        <div className="container hero__inner">
          <div className="hero__titles">
            <p className="eyebrow">آموزش در کارگاه</p>
            <h1>کارگاه حضوری فرمولاسیون آرایشی و بهداشتی</h1>
            <p className="hero__lede">
              این صفحه موضوع‌های پیشنهادی برای کارگاه حضوری فرمولاسیون را معرفی می‌کند. زمان، شهر،
              ظرفیت، شهریه و شرایط هر نوبت هنوز باید نهایی و از طریق صفحه تماس تأیید شود.
            </p>
            <div className="hero-actions">
              <Link href="/contact" className="btn btn--gold btn--lg">درخواست برنامه و ثبت علاقه‌مندی</Link>
              <a href="#workshops" className="btn--outline-light">مشاهده کارگاه‌ها</a>
            </div>
          </div>
          <aside className="mode-summary" aria-label="اطلاعات موردنیاز برای هر نوبت">
            <span className="feature-icon" style={{ background: "rgba(242,239,228,.1)", borderColor: "var(--inverse-border)", color: "var(--saffron-300)" }} aria-hidden="true">
              <Icon name="users" size={22} />
            </span>
            <h2>اطلاعاتی که باید برای هر نوبت تأیید شود</h2>
            <ul className="checklist" style={{ color: "var(--inverse-muted)" }}>
              <li>شهر، محل و تاریخ برگزاری</li>
              <li>ظرفیت، سطح و پیش‌نیازها</li>
              <li>محتوا، امکانات و وسایل موردنیاز</li>
              <li>شهریه و شرایط ثبت‌نام</li>
            </ul>
          </aside>
        </div>
      </section>

      <section className="strip">
        <div className="container strip__grid">
          <div className="strip__cell"><strong>موضوع‌ها</strong><span>کرم، امولسیون، شامپو و پایداری</span></div>
          <div className="strip__cell"><strong>زمان</strong><span>پس از نهایی‌شدن برنامه اعلام می‌شود</span></div>
          <div className="strip__cell"><strong>مکان</strong><span>شهر هر نوبت باید تأیید شود</span></div>
          <div className="strip__cell"><strong>هزینه</strong><span>شهریه پیش از ثبت‌نام اعلام می‌شود</span></div>
        </div>
      </section>

      <section id="workshops" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">موضوع‌های پیشنهادی</p>
              <h2 style={{ margin: 0 }}>موضوع‌های قابل بررسی در کارگاه حضوری</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>
              این موارد فهرست موضوعی هستند، نه برنامه قطعی. جزئیات هر کارگاه پس از تأیید برگزارکننده اعلام خواهد شد.
            </p>
          </div>
          <div className="grid grid--3 grid--loose">
            {ATELIERS.map((item) => (
              <article className="mode-card" key={item.title}>
                <span className="feature-icon" aria-hidden="true">
                  <Icon name={item.icon} size={22} />
                </span>
                <div className="mode-card__badges">
                  <span className="badge badge--line">موضوع پیشنهادی</span>
                </div>
                <h3>{item.title}</h3>
                <p>{item.text}</p>
                <Link href="/contact" className="link-more">اطلاع از نوبت بعدی <span aria-hidden="true">←</span></Link>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="section section--cream">
        <div className="container mode-two">
          <div>
            <p className="eyebrow">روند حضور</p>
            <h2>چطور درباره برگزاری کارگاه اطلاعات بگیرید</h2>
            <ol className="steps">
              <li><span>۱</span><div><strong>ارسال درخواست</strong><p>موضوع موردنظر، سطح تجربه و شهر پیشنهادی خود را در فرم تماس بنویسید.</p></div></li>
              <li><span>۲</span><div><strong>تأیید امکان برگزاری</strong><p>برگزاری هر موضوع و شهر باید جداگانه بررسی و نهایی شود.</p></div></li>
              <li><span>۳</span><div><strong>دریافت جزئیات</strong><p>در صورت برنامه‌ریزی، تاریخ، نشانی، ظرفیت، شهریه و پیش‌نیازها اعلام می‌شود.</p></div></li>
              <li><span>۴</span><div><strong>تصمیم برای ثبت‌نام</strong><p>پس از دریافت شرایط کامل، می‌توانید درباره ثبت‌نام تصمیم بگیرید.</p></div></li>
            </ol>
          </div>
          <aside className="panel mode-note">
            <h2>مخاطبان احتمالی</h2>
            <p>موضوع‌های پیشنهادی می‌توانند برای فرمولیست‌های تازه‌کار، صاحبان برند و مسئولان تولید جالب باشند؛ سطح و پیش‌نیاز هر نوبت باید جداگانه اعلام شود.</p>
            <hr className="hairline" style={{ margin: "20px 0" }} />
            <h3>درخواست گروهی یا سازمانی</h3>
            <p>اگر برای تیم خود کارگاه حضوری می‌خواهید، موضوع، شهر و تعداد افراد را ارسال کنید تا امکان برگزاری بررسی شود.</p>
            <Link href="/contact" className="btn btn--primary btn--block">ارسال درخواست</Link>
          </aside>
        </div>
      </section>

      <section className="section section--tight">
        <div className="container">
          <div className="cta-band">
            <div>
              <p className="eyebrow" style={{ color: "var(--saffron-300)" }}>گزینه دیگر</p>
              <h2>اگر ترجیح می‌دهید از راه دور یاد بگیرید</h2>
              <p>برای اطلاع از امکان کلاس آنلاین زنده، درباره برنامه هر نوبت پرس‌وجو کنید؛ دوره‌های ویدیویی را نیز می‌توانید با برنامه خودتان بررسی کنید.</p>
            </div>
            <div className="cta-actions">
              <Link href="/distance-learning" className="btn btn--gold">درخواست اطلاعات کلاس آنلاین</Link>
              <Link href="/courses" className="btn--outline-light">۳۱ دوره ویدیویی</Link>
            </div>
          </div>
        </div>
      </section>

      <style>{`
    .mode-hero { padding: 0 }
    .mode-summary {
      background: rgba(18, 41, 31, 0.72);
      border: 1px solid var(--inverse-border);
      border-radius: var(--radius-l);
      padding: 28px 30px 24px;
      -webkit-backdrop-filter: blur(4px);
      backdrop-filter: blur(4px);
    }
    .mode-summary h2 { color: var(--inverse-fg-strong); font-size: 1.18rem; margin: 16px 0 12px }
    .mode-summary .checklist li::before { background-color: rgba(242,239,228,.1); border-color: var(--inverse-border); }
    .mode-card { display: flex; flex-direction: column }
    .mode-card__badges { display: flex; gap: 8px; flex-wrap: wrap; margin: 4px 0 12px }
    .mode-card h3 { font-size: 1.12rem }
    .mode-card p { color: var(--text-muted); font-size: 0.92rem; line-height: 1.95; flex: 1; margin-block-end: 16px }
    .mode-two { display: grid; grid-template-columns: minmax(0,1fr) 360px; gap: clamp(30px, 5vw, 56px); align-items: start }
    .mode-note h2 { font-size: 1.22rem }
    .mode-note h3 { font-size: 1rem }
    .mode-note p { color: var(--text-muted); font-size: 0.92rem; line-height: 2 }
    @media (max-width: 900px) { .mode-two { grid-template-columns: 1fr } }
  `}</style>
    </main>
  );
}
