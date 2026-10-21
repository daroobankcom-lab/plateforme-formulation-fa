import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import Icon from "@/components/Icon";
import { alternates, SITE_URL } from "@/lib/seo";

export const metadata = {
  ...alternates("/distance-learning"),
  title: "آموزش آنلاین زنده فرمولاسیون آرایشی — کاسمتیک‌پرو",
  description: "کلاس‌های آنلاین و تعاملی فرمولاسیون آرایشی برای هنرجویان سراسر ایران؛ جلسه زنده، تمرین، بازخورد مدرس و فایل ضبط‌شده کلاس.",
};

const FEATURES = [
  { icon: "broadcast" as const, title: "کلاس زنده و تعاملی", text: "مدرس فرایند را مرحله‌به‌مرحله اجرا می‌کند و شما همان لحظه پرسش می‌پرسید." },
  { icon: "file-text" as const, title: "پروتکل پیش از کلاس", text: "فهرست مواد، تجهیزات، نکات ایمنی و برگه ساخت را پیش از جلسه دریافت می‌کنید." },
  { icon: "circle-play" as const, title: "بازپخش جلسه", text: "فایل ضبط‌شده برای مرور مراحل و تکمیل تمرین در حساب شما قرار می‌گیرد." },
  { icon: "message-circle" as const, title: "بازخورد روی فرمول", text: "تمرین و نتایج خود را می‌فرستید و درباره اصلاح فرمول بازخورد تخصصی می‌گیرید." },
];

const PATHS = [
  { title: "مبانی تا اولین فرمول", level: "مبتدی", sessions: "۴ جلسه زنده", text: "خواندن فرمول، درصدها، انتخاب مواد و ساخت نخستین امولسیون ساده." },
  { title: "امولسیون و طراحی بافت", level: "متوسط", sessions: "۵ جلسه زنده", text: "HLB، امولسیفایر، رئولوژی، همگن‌سازی و عیب‌یابی کرم و لوسیون." },
  { title: "پایداری و کنترل کیفیت", level: "پیشرفته", sessions: "۴ جلسه زنده", text: "طراحی آزمون، تحلیل pH و ویسکوزیته، چرخه دمایی و اصلاح داده‌محور." },
];

const JSON_LD = {
  "@context": "https://schema.org",
  "@type": "Course",
  name: "آموزش آنلاین زنده فرمولاسیون آرایشی",
  description:
    "کلاس‌های آنلاین و تعاملی فرمولاسیون آرایشی برای هنرجویان سراسر ایران؛ جلسه زنده، تمرین، بازخورد مدرس و فایل ضبط‌شده کلاس.",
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
            <p className="eyebrow">کلاس مجازی از سراسر ایران</p>
            <h1>آموزش آنلاین زنده؛ نزدیک به کارگاه، بدون محدودیت شهر</h1>
            <p className="hero__lede">
              جلسه را زنده دنبال کنید، هم‌زمان با مدرس فرمول بسازید و برای نتیجه کارتان بازخورد بگیرید.
              این مسیر برای کسانی طراحی شده که تعامل مستقیم می‌خواهند اما امکان حضور فیزیکی ندارند.
            </p>
            <div className="hero-actions">
              <Link href="/contact" className="btn btn--gold btn--lg">درخواست تقویم کلاس‌ها</Link>
              <a href="#paths" className="btn--outline-light">مشاهده مسیرها</a>
            </div>
          </div>
          <aside className="online-screen" aria-label="نمای کلاس آنلاین">
            <div className="online-screen__top"><i aria-hidden="true" /><span>کلاس زنده فرمولاسیون</span></div>
            <div className="online-screen__body">
              <span aria-hidden="true"><Icon name="flask" size={44} /></span>
              <strong>آزمایشگاه مدرس</strong>
              <small>نمایش زنده مراحل ساخت و کنترل کیفیت</small>
            </div>
            <div className="online-screen__people">
              <span>مدرس</span><span>پرسش زنده</span><span>تمرین گروهی</span>
            </div>
          </aside>
        </div>
      </section>

      <section className="strip">
        <div className="container strip__grid">
          <div className="strip__cell"><strong>زنده</strong><span>پرسش و پاسخ در همان جلسه</span></div>
          <div className="strip__cell"><strong>آنلاین</strong><span>قابل شرکت از سراسر ایران</span></div>
          <div className="strip__cell"><strong>ضبط جلسه</strong><span>فرصت مرور پس از کلاس</span></div>
          <div className="strip__cell"><strong>گواهی</strong><span>پس از تکمیل مسیر و تمرین‌ها</span></div>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">تجربه کامل یادگیری</p>
              <h2 style={{ margin: 0 }}>کلاس آنلاین فقط تماشای یک ویدیو نیست</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>هر چرخه از آماده‌سازی پیش از جلسه تا بازخورد بعد از تمرین همراه شماست.</p>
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
          <p className="eyebrow">مسیرهای کلاس زنده</p>
          <h2>متناسب با تجربه و هدف شما</h2>
          <div className="grid grid--3 grid--loose" style={{ marginTop: 28 }}>
            {PATHS.map((path, index) => (
              <article key={path.title} className="panel online-path">
                <div className="online-path__n">{new Intl.NumberFormat("fa-IR").format(index + 1)}</div>
                <div style={{ display: "flex", gap: 8, flexWrap: "wrap", marginBlockEnd: 14 }}>
                  <span className="badge">{path.level}</span>
                  <span className="badge badge--line">{path.sessions}</span>
                </div>
                <h3 style={{ fontSize: "1.12rem" }}>{path.title}</h3>
                <p style={{ color: "var(--text-muted)", lineHeight: 2, minBlockSize: 84 }}>{path.text}</p>
                <Link href="/contact" className="link-more">دریافت برنامه این مسیر <span aria-hidden="true">←</span></Link>
              </article>
            ))}
          </div>
          <p className="notice" style={{ marginTop: 24 }}>
            تاریخ شروع، ساعت جلسات، ظرفیت و شهریه هر چرخه پس از نهایی‌شدن تقویم در همین صفحه و از طریق پاسخ مشاوره اعلام می‌شود.
          </p>
        </div>
      </section>

      <section className="section">
        <div className="container mode-two">
          <div>
            <p className="eyebrow">نحوه برگزاری</p>
            <h2>پیش از نخستین جلسه چه دریافت می‌کنید؟</h2>
            <ul className="checklist" style={{ marginTop: 22 }}>
              <li>راهنمای ورود به کلاس و آزمون صدا و تصویر</li>
              <li>فهرست مواد اولیه با نام INCI و مقدار پیشنهادی</li>
              <li>فهرست تجهیزات جایگزین برای کار در خانه یا آزمایشگاه کوچک</li>
              <li>برگه فرمول، جدول ثبت دما، pH، زمان و مشاهده‌های حسی</li>
              <li>قواعد ایمنی و مدیریت مواد حساس پیش از شروع ساخت</li>
            </ul>
          </div>
          <aside className="panel online-box">
            <h2 style={{ fontSize: "1.16rem" }}>نیاز فنی ساده</h2>
            <dl style={{ margin: "10px 0 20px" }}>
              <div className="defrow"><dt>اینترنت</dt><dd>پایدار برای تصویر زنده</dd></div>
              <div className="defrow"><dt>دستگاه</dt><dd>رایانه، تبلت یا تلفن همراه</dd></div>
              <div className="defrow"><dt>تعامل</dt><dd>میکروفون برای پرسش و پاسخ</dd></div>
              <div className="defrow"><dt>فضای کار</dt><dd>میز تمیز و قابل شست‌وشو</dd></div>
            </dl>
            <Link href="/contact" className="btn btn--primary btn--block">بررسی مسیر مناسب من</Link>
          </aside>
        </div>
      </section>

      <section className="section section--tight">
        <div className="container">
          <div className="cta-band">
            <div>
              <p className="eyebrow" style={{ color: "var(--saffron-300)" }}>آماده شروع هستید؟</p>
              <h2>شیوه یادگیری مناسب خود را انتخاب کنید</h2>
              <p>کلاس زنده برای تعامل مستقیم، کارگاه برای تجربه آزمایشگاه، و دوره ویدیویی برای آزادی کامل زمان.</p>
            </div>
            <div className="cta-actions">
              <Link href="/in-person" className="btn btn--gold">کارگاه حضوری</Link>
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
