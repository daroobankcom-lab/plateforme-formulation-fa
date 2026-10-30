import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import Icon from "@/components/Icon";
import { alternates, SITE_URL } from "@/lib/seo";

export const metadata = {
  ...alternates("/distance-learning"),
  title: "دوره آنلاین فرمولاسیون آرایشی | کاسمتیک‌پرو",
  description: "برای اطلاع از کلاس آنلاین فرمولاسیون آرایشی و بهداشتی درخواست بفرستید؛ زمان، سرفصل، شهریه و شیوه برگزاری هر نوبت پس از تأیید برنامه اعلام می‌شود.",
};

const FEATURES = [
  { icon: "broadcast" as const, title: "شیوه برگزاری", text: "زنده، ترکیبی یا ویدیویی‌بودن هر نوبت باید در برنامه همان دوره تأیید شود." },
  { icon: "file-text" as const, title: "سرفصل و پیش‌نیاز", text: "موضوع‌ها، سطح و پیش‌نیازها را پیش از تصمیم‌گیری از برگزارکننده بپرسید." },
  { icon: "circle-play" as const, title: "ضبط جلسه", text: "وجود بازپخش یا فایل ضبط‌شده به شرایط هر نوبت بستگی دارد و باید جداگانه تأیید شود." },
  { icon: "message-circle" as const, title: "تعامل و پشتیبانی", text: "شیوه پرسش‌وپاسخ، تمرین و بازخورد در جزئیات نهایی هر برنامه اعلام می‌شود." },
];

const PATHS = [
  { title: "مبانی فرمولاسیون", text: "موضوع‌های پیشنهادی: خواندن فرمول، درصدها، انتخاب مواد اولیه و مبانی ساخت." },
  { title: "امولسیون و طراحی بافت", text: "موضوع‌های پیشنهادی: امولسیفایر، رئولوژی، فرایند ساخت و عیب‌یابی کرم." },
  { title: "پایداری و کنترل کیفیت", text: "موضوع‌های پیشنهادی: طراحی آزمون، ثبت pH و ویسکوزیته و تحلیل نتایج." },
];

const JSON_LD = {
  "@context": "https://schema.org",
  "@type": "WebPage",
  name: "اطلاعات کلاس آنلاین فرمولاسیون آرایشی",
  description:
    "موضوعات پیشنهادی برای کلاس آنلاین فرمولاسیون آرایشی؛ زمان، شیوه برگزاری، سرفصل و شهریه پس از تأیید هر نوبت اعلام می‌شود.",
  url: new URL("/distance-learning", SITE_URL).toString(),
  inLanguage: "fa-IR",
  provider: { "@type": "Organization", name: "کاسمتیک‌پرو", url: SITE_URL },
};

export default function DistanceLearningPage() {
  return (
    <main>
      <JsonLd data={JSON_LD} />
      <section className="hero">
        <div className="container hero__inner">
          <div className="hero__titles">
            <p className="eyebrow">اطلاعات و درخواست کلاس آنلاین</p>
            <h1>کلاس آنلاین فرمولاسیون آرایشی و بهداشتی</h1>
            <p className="hero__lede">
              برای اطلاع از امکان برگزاری کلاس آنلاین زنده درباره فرمولاسیون آرایشی و بهداشتی،
              موضوع و سطح موردنظر را بفرستید. زمان، شیوه اجرا و شهریه هر نوبت پس از تأیید برنامه اعلام می‌شود.
            </p>
            <div className="hero-actions">
              <Link href="/contact" className="btn btn--gold btn--lg">درخواست اطلاع از برنامه</Link>
              <a href="#paths" className="btn--outline-light">موضوعات پیشنهادی</a>
            </div>
          </div>
          <aside className="online-screen" aria-label="اطلاعات کلاس آنلاین">
            <div className="online-screen__top"><i aria-hidden="true" /><span>برنامه کلاس آنلاین</span></div>
            <div className="online-screen__body">
              <span aria-hidden="true"><Icon name="flask" size={44} /></span>
              <strong>موضوع و سرفصل</strong>
              <small>جزئیات پس از تأیید هر نوبت اعلام می‌شود</small>
            </div>
            <div className="online-screen__people">
              <span>زمان</span><span>شیوه اجرا</span><span>شرایط</span>
            </div>
          </aside>
        </div>
      </section>

      <section className="strip">
        <div className="container strip__grid">
          <div className="strip__cell"><strong>برگزاری</strong><span>پس از نهایی‌شدن برنامه اعلام می‌شود</span></div>
          <div className="strip__cell"><strong>شیوه اجرا</strong><span>شرایط هر نوبت باید تأیید شود</span></div>
          <div className="strip__cell"><strong>بازپخش</strong><span>در صورت ارائه، در توضیحات دوره درج می‌شود</span></div>
          <div className="strip__cell"><strong>گواهی</strong><span>شرایط صدور باید برای هر نوبت اعلام شود</span></div>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">پیش از انتخاب</p>
              <h2 style={{ margin: 0 }}>چه جزئیاتی را درباره کلاس آنلاین بررسی کنید؟</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>شیوه برگزاری، سرفصل، تمرین، بازپخش و پشتیبانی را برای هر نوبت جداگانه تأیید کنید.</p>
          </div>
          <div className="grid grid--4 grid--loose">
            {FEATURES.map((feature) => (
              <div key={feature.title} className="feature-card">
                <span className="feature-icon" aria-hidden="true">
                  <Icon name={feature.icon} size={22} />
                </span>
                <h3>{feature.title}</h3>
                <p>{feature.text}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section id="paths" className="section section--cream" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <p className="eyebrow">موضوعات پیشنهادی کلاس آنلاین</p>
          <h2>موضوع را بر اساس سطح و هدف خود بررسی کنید</h2>
          <div className="grid grid--3 grid--loose" style={{ marginTop: 28 }}>
            {PATHS.map((path, index) => (
              <article key={path.title} className="panel online-path">
                <div className="online-path__n">{new Intl.NumberFormat("fa-IR").format(index + 1)}</div>
                <div style={{ display: "flex", gap: 8, flexWrap: "wrap", marginBlockEnd: 14 }}>
                  <span className="badge">موضوع پیشنهادی</span>
                </div>
                <h3 style={{ fontSize: "1.12rem" }}>{path.title}</h3>
                <p style={{ color: "var(--text-muted)", lineHeight: 2, minBlockSize: 84 }}>{path.text}</p>
                <Link href="/contact" className="link-more">درخواست اطلاعات این موضوع <span aria-hidden="true">←</span></Link>
              </article>
            ))}
          </div>
          <p className="notice" style={{ marginTop: 24 }}>
            پیش از ثبت‌نام، تاریخ شروع، ساعت، ظرفیت، شهریه و شیوه ارائه را برای همان نوبت از برگزارکننده تأیید کنید.
          </p>
        </div>
      </section>

      <section className="section">
        <div className="container mode-two">
          <div>
            <p className="eyebrow">پرسش‌های پیش از ثبت‌نام</p>
            <h2>چه اطلاعاتی را از برگزارکننده بخواهید؟</h2>
            <ul className="checklist" style={{ marginTop: 22 }}>
              <li>سرفصل‌ها، سطح و پیش‌نیازهای کلاس</li>
              <li>آنلاین یا ترکیبی‌بودن شیوه برگزاری هر نوبت</li>
              <li>مواد اولیه و تجهیزاتی که برای تمرین لازم است</li>
              <li>وجود یا نبود بازپخش، فایل‌ها و پشتیبانی</li>
              <li>قواعد ایمنی در صورت انجام تمرین عملی</li>
            </ul>
          </div>
          <aside className="panel online-box">
            <h2 style={{ fontSize: "1.16rem" }}>نیازهای احتمالی کلاس</h2>
            <dl style={{ margin: "10px 0 20px" }}>
              <div className="defrow"><dt>اینترنت</dt><dd>در صورت برگزاری جلسه زنده، کیفیت کافی</dd></div>
              <div className="defrow"><dt>دستگاه</dt><dd>بر اساس شیوه اجرای همان نوبت</dd></div>
              <div className="defrow"><dt>تعامل</dt><dd>میکروفون، اگر پرسش‌وپاسخ زنده ارائه شود</dd></div>
              <div className="defrow"><dt>تمرین عملی</dt><dd>فضای مناسب، فقط در صورت اعلام تمرین ساخت</dd></div>
            </dl>
            <Link href="/contact" className="btn btn--primary btn--block">پرسش درباره شرایط کلاس</Link>
          </aside>
        </div>
      </section>

      <section className="section section--tight">
        <div className="container">
          <div className="cta-band">
            <div>
              <p className="eyebrow" style={{ color: "var(--saffron-300)" }}>گزینه‌های آموزشی</p>
              <h2>شیوه یادگیری موردنظر خود را بررسی کنید</h2>
              <p>برای دوره‌های ویدیویی، کاتالوگ دوره‌ها را ببینید؛ برای آگاهی از امکان کلاس آنلاین یا کارگاه حضوری، درخواست اطلاعات بفرستید.</p>
            </div>
            <div className="cta-actions">
              <Link href="/in-person-cosmetic-formulation-workshops" className="btn btn--gold">اطلاع از کارگاه حضوری</Link>
              <Link href="/courses" className="btn--outline-light">۳۱ دوره ویدیویی</Link>
            </div>
          </div>
        </div>
      </section>

      <style>{`
        .online-screen {
          border: 1px solid var(--inverse-border);
          border-radius: var(--radius-l);
          background: rgba(18, 41, 31, 0.78);
          -webkit-backdrop-filter: blur(4px);
          backdrop-filter: blur(4px);
          padding: 14px;
          box-shadow: 0 24px 60px rgba(7, 21, 18, .45);
        }
        .online-screen__top { display: flex; align-items: center; gap: 6px; padding: 3px 4px 12px; font-size: .74rem; color: var(--inverse-muted) }
        .online-screen__top i { width: 9px; height: 9px; border-radius: 50%; background: var(--accent) }
        .online-screen__top span { margin-inline-start: auto }
        .online-screen__body {
          min-height: 220px;
          border-radius: var(--radius-s);
          background: linear-gradient(160deg, var(--porcelain-100), var(--forest-50));
          display: grid;
          place-items: center;
          align-content: center;
          gap: 4px;
          color: var(--forest-700);
          text-align: center;
          padding: 18px;
        }
        .online-screen__body small { display: block; color: var(--text-muted); margin-top: 5px }
        .online-screen__people { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 8px; margin-top: 10px }
        .online-screen__people span { background: rgba(242,239,228,.08); padding: 8px; text-align: center; border-radius: var(--radius-xs); font-size: .72rem; color: #dfe7dd; border: 1px solid var(--inverse-border) }
        .online-path { position: relative; overflow: hidden; display: flex; flex-direction: column; gap: 4px }
        .online-path__n { position: absolute; inset-inline-end: 6px; inset-block-start: -14px; font-size: 4.4rem; font-weight: 800; color: var(--forest-50); line-height: 1; pointer-events: none }
        .online-box { background: var(--surface-2) }
        .online-box h2 + dl dt { font-weight: 800 }
        @media (max-width: 900px) { .mode-two { grid-template-columns: 1fr } }
        @media (max-width: 620px) { .online-screen__body { min-height: 170px } }
      `}</style>
    </main>
  );
}
