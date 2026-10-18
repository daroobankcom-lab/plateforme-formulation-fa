import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL } from "@/lib/seo";

export const metadata = {
  ...alternates("/distance-learning"),
  title: "آموزش آنلاین زنده فرمولاسیون آرایشی — کاسمتیک‌پرو",
  description: "کلاس‌های آنلاین و تعاملی فرمولاسیون آرایشی برای هنرجویان سراسر ایران؛ جلسه زنده، تمرین، بازخورد مدرس و فایل ضبط‌شده کلاس.",
};

const FEATURES = [
  { icon: "📡", title: "کلاس زنده و تعاملی", text: "مدرس فرایند را مرحله‌به‌مرحله اجرا می‌کند و شما همان لحظه پرسش می‌پرسید." },
  { icon: "🧾", title: "پروتکل پیش از کلاس", text: "فهرست مواد، تجهیزات، نکات ایمنی و برگه ساخت را پیش از جلسه دریافت می‌کنید." },
  { icon: "🎬", title: "بازپخش جلسه", text: "فایل ضبط‌شده برای مرور مراحل و تکمیل تمرین در حساب شما قرار می‌گیرد." },
  { icon: "💬", title: "بازخورد روی فرمول", text: "تمرین و نتایج خود را می‌فرستید و درباره اصلاح فرمول بازخورد تخصصی می‌گیرید." },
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
      <section className="online-hero">
        <div className="container online-hero__grid">
          <div>
            <p className="eyebrow">کلاس مجازی از سراسر ایران</p>
            <h1>آموزش آنلاین زنده؛ نزدیک به کارگاه، بدون محدودیت شهر</h1>
            <p className="online-lede">
              جلسه را زنده دنبال کنید، هم‌زمان با مدرس فرمول بسازید و برای نتیجه کارتان بازخورد بگیرید.
              این مسیر برای کسانی طراحی شده که تعامل مستقیم می‌خواهند اما امکان حضور فیزیکی ندارند.
            </p>
            <div className="online-actions">
              <Link href="/contact" className="btn btn--gold">درخواست تقویم کلاس‌ها</Link>
              <a href="#paths" className="btn btn--light">مشاهده مسیرها</a>
            </div>
          </div>
          <aside className="online-screen" aria-label="نمای کلاس آنلاین">
            <div className="online-screen__top"><i /><i /><i /><span>کلاس زنده فرمولاسیون</span></div>
            <div className="online-screen__body"><span aria-hidden="true">⚗️</span><strong>آزمایشگاه مدرس</strong><small>نمایش زنده مراحل ساخت و کنترل کیفیت</small></div>
            <div className="online-screen__people"><span>مدرس</span><span>پرسش زنده</span><span>تمرین گروهی</span></div>
          </aside>
        </div>
      </section>

      <section className="online-strip">
        <div className="container online-strip__grid">
          <div><strong>زنده</strong><span>پرسش و پاسخ در همان جلسه</span></div>
          <div><strong>آنلاین</strong><span>قابل شرکت از سراسر ایران</span></div>
          <div><strong>ضبط جلسه</strong><span>فرصت مرور پس از کلاس</span></div>
          <div><strong>گواهی</strong><span>پس از تکمیل مسیر و تمرین‌ها</span></div>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <p className="eyebrow">تجربه کامل یادگیری</p>
          <h2>کلاس آنلاین فقط تماشای یک ویدیو نیست</h2>
          <p className="lede">هر چرخه از آماده‌سازی پیش از جلسه تا بازخورد بعد از تمرین همراه شماست.</p>
          <div className="online-features">
            {FEATURES.map((feature) => (
              <article key={feature.title}><span aria-hidden="true">{feature.icon}</span><h3>{feature.title}</h3><p>{feature.text}</p></article>
            ))}
          </div>
        </div>
      </section>

      <section id="paths" className="section section--cream" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <p className="eyebrow">مسیرهای کلاس زنده</p>
          <h2>متناسب با تجربه و هدف شما</h2>
          <div className="online-paths">
            {PATHS.map((path, index) => (
              <article key={path.title}>
                <div className="online-paths__number">{new Intl.NumberFormat("fa-IR").format(index + 1)}</div>
                <div className="online-paths__badges"><span>{path.level}</span><span>{path.sessions}</span></div>
                <h3>{path.title}</h3><p>{path.text}</p>
                <Link href="/contact">دریافت برنامه این مسیر ←</Link>
              </article>
            ))}
          </div>
          <p className="online-notice">تاریخ شروع، ساعت جلسات، ظرفیت و شهریه هر چرخه پس از نهایی‌شدن تقویم در همین صفحه و از طریق پاسخ مشاوره اعلام می‌شود.</p>
        </div>
      </section>

      <section className="section">
        <div className="container online-two">
          <div>
            <p className="eyebrow">نحوه برگزاری</p><h2>پیش از نخستین جلسه چه دریافت می‌کنید؟</h2>
            <ul className="online-checks">
              <li>راهنمای ورود به کلاس و آزمون صدا و تصویر</li>
              <li>فهرست مواد اولیه با نام INCI و مقدار پیشنهادی</li>
              <li>فهرست تجهیزات جایگزین برای کار در خانه یا آزمایشگاه کوچک</li>
              <li>برگه فرمول، جدول ثبت دما، pH، زمان و مشاهده‌های حسی</li>
              <li>قواعد ایمنی و مدیریت مواد حساس پیش از شروع ساخت</li>
            </ul>
          </div>
          <aside className="online-box">
            <h2>نیاز فنی ساده</h2>
            <dl><div><dt>اینترنت</dt><dd>پایدار برای تصویر زنده</dd></div><div><dt>دستگاه</dt><dd>رایانه، تبلت یا تلفن همراه</dd></div><div><dt>تعامل</dt><dd>میکروفون برای پرسش و پاسخ</dd></div><div><dt>فضای کار</dt><dd>میز تمیز و قابل شست‌وشو</dd></div></dl>
            <Link href="/contact" className="btn btn--primary btn--block">بررسی مسیر مناسب من</Link>
          </aside>
        </div>
      </section>

      <section className="section section--pine">
        <div className="container online-final">
          <div><p className="eyebrow">آماده شروع هستید؟</p><h2>شیوه یادگیری مناسب خود را انتخاب کنید</h2><p>کلاس زنده برای تعامل مستقیم، کارگاه برای تجربه آزمایشگاه، و دوره ویدیویی برای آزادی کامل زمان.</p></div>
          <div className="online-actions"><Link href="/in-person" className="btn btn--gold">کارگاه حضوری</Link><Link href="/courses" className="btn btn--light">۳۱ دوره ویدیویی</Link></div>
        </div>
      </section>

      <style>{`
        .online-hero{padding:72px 0;background:linear-gradient(135deg,#12273d,#185163);color:var(--white)}.online-hero .eyebrow{color:#f1d89a}.online-hero h1{color:var(--white);font-size:clamp(2rem,4vw,3rem);max-width:780px}.online-hero__grid{display:grid;grid-template-columns:minmax(0,1fr) 390px;gap:52px;align-items:center}.online-lede{color:#d8e7eb;font-size:1.07rem;line-height:2;max-width:720px}.online-actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:25px}.online-screen{border:1px solid rgba(255,255,255,.25);border-radius:18px;background:rgba(255,255,255,.1);padding:12px;box-shadow:0 22px 50px rgba(0,0,0,.2)}.online-screen__top{display:flex;align-items:center;gap:6px;padding:3px 4px 11px;font-size:.72rem;color:#d8e7eb}.online-screen__top i{width:8px;height:8px;border-radius:50%;background:#e2c176}.online-screen__top span{margin-right:auto}.online-screen__body{height:220px;border-radius:11px;background:linear-gradient(145deg,var(--cream),#d5e5de);display:grid;place-items:center;align-content:center;color:#143f36;text-align:center}.online-screen__body>span{font-size:3.6rem}.online-screen__body small{display:block;color:#52675f;margin-top:5px}.online-screen__people{display:grid;grid-template-columns:repeat(3,1fr);gap:7px;margin-top:9px}.online-screen__people span{background:rgba(255,255,255,.11);padding:7px;text-align:center;border-radius:7px;font-size:.7rem}.online-strip{background:var(--white);border-bottom:1px solid var(--line)}.online-strip__grid{display:grid;grid-template-columns:repeat(4,1fr)}.online-strip__grid>div{padding:22px 16px;border-left:1px solid var(--line)}.online-strip strong,.online-strip span{display:block}.online-strip strong{color:var(--pine);font-size:1.04rem}.online-strip span{font-size:.82rem;color:var(--mut)}.online-features{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:28px}.online-features article{background:var(--white);border:1px solid var(--line);border-radius:14px;padding:22px}.online-features span{font-size:1.8rem}.online-features h3{font-size:1rem;margin-top:10px}.online-features p{color:var(--mut);font-size:.88rem;margin:0}.online-paths{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:28px}.online-paths article{position:relative;background:var(--white);border:1px solid var(--line);border-radius:16px;padding:25px;overflow:hidden}.online-paths__number{position:absolute;left:15px;top:2px;font-size:4rem;font-weight:800;color:var(--pine-l);line-height:1}.online-paths__badges{position:relative;display:flex;gap:6px;flex-wrap:wrap;margin-bottom:14px}.online-paths__badges span{font-size:.72rem;font-weight:800;padding:4px 9px;background:var(--brass-l);border-radius:999px}.online-paths h3{position:relative;font-size:1.15rem}.online-paths p{position:relative;color:var(--mut);min-height:84px}.online-paths a{position:relative;font-weight:800}.online-notice{background:var(--white);border-right:4px solid var(--brass);padding:14px 17px;margin:24px 0 0;color:var(--mut);border-radius:8px}.online-two{display:grid;grid-template-columns:minmax(0,1fr) 350px;gap:55px;align-items:start}.online-checks{list-style:none;padding:0;margin:22px 0 0}.online-checks li{position:relative;padding:11px 38px 11px 0;border-bottom:1px solid var(--line)}.online-checks li:before{content:'✓';position:absolute;right:0;width:25px;height:25px;border-radius:50%;display:grid;place-items:center;background:var(--pine-l);color:var(--pine);font-weight:900}.online-box{background:var(--cream);border:1px solid var(--line);border-radius:16px;padding:25px}.online-box h2{font-size:1.18rem}.online-box dl{margin:0 0 20px}.online-box dl div{display:flex;justify-content:space-between;gap:15px;padding:9px 0;border-bottom:1px solid #ddceb5}.online-box dt{font-weight:800}.online-box dd{margin:0;color:var(--mut);font-size:.85rem}.online-final{display:flex;justify-content:space-between;align-items:center;gap:30px}.online-final h2{margin-bottom:7px}.online-final p{max-width:700px}
        @media(max-width:950px){.online-hero__grid,.online-two{grid-template-columns:1fr}.online-features{grid-template-columns:1fr 1fr}.online-paths{grid-template-columns:1fr}.online-final{display:block}}
        @media(max-width:620px){.online-features{grid-template-columns:1fr}.online-strip__grid{grid-template-columns:1fr 1fr}.online-strip__grid>div{border-bottom:1px solid var(--line)}.online-screen__body{height:170px}}
      `}</style>
    </main>
  );
}
