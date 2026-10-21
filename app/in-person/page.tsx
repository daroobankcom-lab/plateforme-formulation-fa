import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import Icon from "@/components/Icon";
import { alternates, SITE_URL } from "@/lib/seo";

export const metadata = {
  ...alternates("/in-person"),
  title: "آموزش حضوری فرمولاسیون آرایشی در ایران — کاسمتیک‌پرو",
  description: "کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی؛ ساخت محصول در آزمایشگاه، گروه کوچک، بازخورد مستقیم مدرس و گواهی پایان دوره.",
};

const ATELIERS = [
  {
    icon: "droplets" as const,
    title: "کارگاه کرم و امولسیون",
    text: "ساخت یک لوسیون و یک کرم پایدار؛ انتخاب امولسیفایر، کنترل دما، همگن‌سازی و ارزیابی بافت.",
    duration: "۲ روز · ۱۲ ساعت",
    level: "مبتدی تا متوسط",
  },
  {
    icon: "droplet" as const,
    title: "کارگاه شوینده و شامپو",
    text: "طراحی سامانه سورفکتانت، کنترل کف و ملایمت، تنظیم ویسکوزیته، pH و نگهدارنده.",
    duration: "۲ روز · ۱۰ ساعت",
    level: "متوسط",
  },
  {
    icon: "flask" as const,
    title: "کارگاه عیب‌یابی و پایداری",
    text: "بررسی فرمول‌های واقعی هنرجویان، آزمون سانتریفیوژ و چرخه دمایی، تحلیل شکست و اصلاح فرمول.",
    duration: "۱ روز · ۷ ساعت",
    level: "پیشرفته",
  },
];

const JSON_LD = {
  "@context": "https://schema.org",
  "@type": "Course",
  name: "کارگاه حضوری فرمولاسیون آرایشی",
  description:
    "کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی؛ ساخت محصول در آزمایشگاه، گروه کوچک، بازخورد مستقیم مدرس و گواهی پایان دوره.",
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
            <h1>دوره‌های حضوری فرمولاسیون آرایشی و بهداشتی</h1>
            <p className="hero__lede">
              مواد را وزن کنید، فرمول را بسازید و نتیجه را همان‌جا کنار مدرس تحلیل کنید. کارگاه‌های
              حضوری در گروه‌های کوچک برگزار می‌شوند تا هر هنرجو زمان کافی برای کار عملی و پرسش داشته باشد.
            </p>
            <div className="hero-actions">
              <Link href="/contact" className="btn btn--gold btn--lg">درخواست برنامه و ثبت علاقه‌مندی</Link>
              <a href="#workshops" className="btn--outline-light">مشاهده کارگاه‌ها</a>
            </div>
          </div>
          <aside className="mode-summary" aria-label="مشخصات آموزش حضوری">
            <span className="feature-icon" style={{ background: "rgba(242,239,228,.1)", borderColor: "var(--inverse-border)", color: "var(--saffron-300)" }} aria-hidden="true">
              <Icon name="users" size={22} />
            </span>
            <h2>یادگیری واقعی پشت میز آزمایشگاه</h2>
            <ul className="checklist" style={{ color: "var(--inverse-muted)" }}>
              <li>گروه کوچک و بازخورد مستقیم مدرس</li>
              <li>مواد اولیه و تجهیزات کارگاهی</li>
              <li>جزوه، پروتکل ساخت و برگه ثبت نتایج</li>
              <li>گواهی پایان کارگاه</li>
            </ul>
          </aside>
        </div>
      </section>

      <section className="strip">
        <div className="container strip__grid">
          <div className="strip__cell"><strong>۱۰۰٪ عملی</strong><span>ساخت محصول توسط خود هنرجو</span></div>
          <div className="strip__cell"><strong>ظرفیت محدود</strong><span>برای حفظ کیفیت آموزش</span></div>
          <div className="strip__cell"><strong>در ایران</strong><span>محل دقیق با هر نوبت اعلام می‌شود</span></div>
          <div className="strip__cell"><strong>پشتیبانی</strong><span>پیگیری پرسش‌ها پس از کارگاه</span></div>
        </div>
      </section>

      <section id="workshops" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">کارگاه‌های پیشنهادی</p>
              <h2 style={{ margin: 0 }}>یک موضوع، یک خروجی قابل اندازه‌گیری</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>
              تاریخ، شهر محل برگزاری، ظرفیت و شهریه هر نوبت پس از قطعی‌شدن برنامه اعلام می‌شود.
            </p>
          </div>
          <div className="grid grid--3 grid--loose">
            {ATELIERS.map((item) => (
              <article className="mode-card" key={item.title}>
                <span className="feature-icon" aria-hidden="true">
                  <Icon name={item.icon} size={22} />
                </span>
                <div className="mode-card__badges">
                  <span className="badge badge--pine">{item.level}</span>
                  <span className="badge badge--line">{item.duration}</span>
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
            <h2>از انتخاب کارگاه تا محصول نهایی</h2>
            <ol className="steps">
              <li><span>۱</span><div><strong>ثبت علاقه‌مندی</strong><p>موضوع موردنظر، سطح تجربه و شهر خود را برای ما بفرستید.</p></div></li>
              <li><span>۲</span><div><strong>دریافت برنامه قطعی</strong><p>تاریخ، نشانی، ظرفیت، شهریه و فهرست وسایل شخصی اعلام می‌شود.</p></div></li>
              <li><span>۳</span><div><strong>کار عملی هدایت‌شده</strong><p>هر مرحله را اجرا، اندازه‌گیری و در برگه ساخت ثبت می‌کنید.</p></div></li>
              <li><span>۴</span><div><strong>ارزیابی و پشتیبانی</strong><p>محصول، فرمول و نتایج شما مرور می‌شود و گواهی دریافت می‌کنید.</p></div></li>
            </ol>
          </div>
          <aside className="panel mode-note">
            <h2>برای چه کسانی مناسب است؟</h2>
            <p>فرمولیست‌های تازه‌کار، صاحبان برند، مسئولان تولید و علاقه‌مندانی که می‌خواهند پیش از سرمایه‌گذاری، فرایند آزمایشگاهی را تجربه کنند.</p>
            <hr className="hairline" style={{ margin: "20px 0" }} />
            <h3>کارگاه اختصاصی سازمانی</h3>
            <p>برای آزمایشگاه‌ها و تیم‌های تولید، امکان طراحی محتوای اختصاصی بر اساس تجهیزات و محصولات مجموعه وجود دارد.</p>
            <Link href="/contact" className="btn btn--primary btn--block">درخواست مشاوره</Link>
          </aside>
        </div>
      </section>

      <section className="section section--tight">
        <div className="container">
          <div className="cta-band">
            <div>
              <h2>امکان حضور در کارگاه را ندارید؟</h2>
              <p>در کلاس آنلاین زنده از هر شهر ایران شرکت کنید یا آموزش‌های ویدیویی را با برنامه خودتان ببینید.</p>
            </div>
            <div className="cta-actions">
              <Link href="/distance-learning" className="btn btn--gold">آموزش آنلاین زنده</Link>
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
