import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL } from "@/lib/seo";

export const metadata = {
  ...alternates("/distance-learning"),
  title: "دوره آنلاین فرمولاسیون آرایشی | کاسمتیک‌پرو",
  description: "برای اطلاع از کلاس آنلاین فرمولاسیون آرایشی و بهداشتی درخواست بفرستید؛ زمان، سرفصل، شهریه و شیوه برگزاری هر نوبت پس از تأیید برنامه اعلام می‌شود.",
};

const FEATURES = [
  { icon: "📡", title: "شیوه برگزاری", text: "زنده، ترکیبی یا ویدیویی‌بودن هر نوبت باید در برنامه همان دوره تأیید شود." },
  { icon: "🧾", title: "سرفصل و پیش‌نیاز", text: "موضوع‌ها، سطح و پیش‌نیازها را پیش از تصمیم‌گیری از برگزارکننده بپرسید." },
  { icon: "🎬", title: "ضبط جلسه", text: "وجود بازپخش یا فایل ضبط‌شده به شرایط هر نوبت بستگی دارد و باید جداگانه تأیید شود." },
  { icon: "💬", title: "تعامل و پشتیبانی", text: "شیوه پرسش‌وپاسخ، تمرین و بازخورد در جزئیات نهایی هر برنامه اعلام می‌شود." },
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
      <section className="online-hero">
        <div className="container online-hero__grid">
          <div>
            <p className="eyebrow">اطلاعات و درخواست کلاس آنلاین</p>
            <h1>کلاس آنلاین فرمولاسیون آرایشی و بهداشتی</h1>
            <p className="online-lede">
              برای اطلاع از امکان برگزاری کلاس آنلاین زنده درباره فرمولاسیون آرایشی و بهداشتی،
              موضوع و سطح موردنظر را بفرستید. زمان، شیوه اجرا و شهریه هر نوبت پس از تأیید برنامه اعلام می‌شود.
            </p>
            <div className="online-actions">
              <Link href="/contact" className="btn btn--gold">درخواست اطلاع از برنامه</Link>
              <a href="#paths" className="btn btn--light">موضوعات پیشنهادی</a>
            </div>
          </div>
          <aside className="online-screen" aria-label="اطلاعات کلاس آنلاین">
            <div className="online-screen__top"><i /><i /><i /><span>برنامه کلاس آنلاین</span></div>
            <div className="online-screen__body"><span aria-hidden="true">⚗️</span><strong>موضوع و سرفصل</strong><small>جزئیات پس از تأیید هر نوبت اعلام می‌شود</small></div>
            <div className="online-screen__people"><span>زمان</span><span>شیوه اجرا</span><span>شرایط</span></div>
          </aside>
        </div>
      </section>

      <section className="online-strip">
        <div className="container online-strip__grid">
          <div><strong>برگزاری</strong><span>پس از نهایی‌شدن برنامه اعلام می‌شود</span></div>
          <div><strong>شیوه اجرا</strong><span>شرایط هر نوبت باید تأیید شود</span></div>
          <div><strong>بازپخش</strong><span>در صورت ارائه، در توضیحات دوره درج می‌شود</span></div>
          <div><strong>گواهی</strong><span>شرایط صدور باید برای هر نوبت اعلام شود</span></div>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <p className="eyebrow">پیش از انتخاب</p>
          <h2>چه جزئیاتی را درباره کلاس آنلاین بررسی کنید؟</h2>
          <p className="lede">شیوه برگزاری، سرفصل، تمرین، بازپخش و پشتیبانی را برای هر نوبت جداگانه تأیید کنید.</p>
          <div className="online-features">
            {FEATURES.map((feature) => (
              <article key={feature.title}><span aria-hidden="true">{feature.icon}</span><h3>{feature.title}</h3><p>{feature.text}</p></article>
            ))}
          </div>
        </div>
      </section>

      <section id="paths" className="section section--cream" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <p className="eyebrow">موضوعات پیشنهادی کلاس آنلاین</p>
          <h2>موضوع را بر اساس سطح و هدف خود بررسی کنید</h2>
          <div className="online-paths">
            {PATHS.map((path, index) => (
              <article key={path.title}>
                <div className="online-paths__number">{new Intl.NumberFormat("fa-IR").format(index + 1)}</div>
                <div className="online-paths__badges"><span>موضوع پیشنهادی</span></div>
                <h3>{path.title}</h3><p>{path.text}</p>
                <Link href="/contact">درخواست اطلاعات این موضوع ←</Link>
              </article>
            ))}
          </div>
          <p className="online-notice">پیش از ثبت‌نام، تاریخ شروع، ساعت، ظرفیت، شهریه و شیوه ارائه را برای همان نوبت از برگزارکننده تأیید کنید.</p>
        </div>
      </section>

      <section className="section">
        <div className="container online-two">
          <div>
            <p className="eyebrow">پرسش‌های پیش از ثبت‌نام</p><h2>چه اطلاعاتی را از برگزارکننده بخواهید؟</h2>
            <ul className="online-checks">
              <li>سرفصل‌ها، سطح و پیش‌نیازهای کلاس</li>
              <li>آنلاین یا ترکیبی‌بودن شیوه برگزاری هر نوبت</li>
              <li>مواد اولیه و تجهیزاتی که برای تمرین لازم است</li>
              <li>وجود یا نبود بازپخش، فایل‌ها و پشتیبانی</li>
              <li>قواعد ایمنی در صورت انجام تمرین عملی</li>
            </ul>
          </div>
          <aside className="online-box">
            <h2>نیازهای احتمالی کلاس</h2>
            <dl><div><dt>اینترنت</dt><dd>در صورت برگزاری جلسه زنده، کیفیت کافی</dd></div><div><dt>دستگاه</dt><dd>بر اساس شیوه اجرای همان نوبت</dd></div><div><dt>تعامل</dt><dd>میکروفون، اگر پرسش‌وپاسخ زنده ارائه شود</dd></div><div><dt>تمرین عملی</dt><dd>فضای مناسب، فقط در صورت اعلام تمرین ساخت</dd></div></dl>
            <Link href="/contact" className="btn btn--primary btn--block">پرسش درباره شرایط کلاس</Link>
          </aside>
        </div>
      </section>

      <section className="section section--pine">
        <div className="container online-final">
          <div><p className="eyebrow">گزینه‌های آموزشی</p><h2>شیوه یادگیری موردنظر خود را بررسی کنید</h2><p>برای دوره‌های ویدیویی، کاتالوگ دوره‌ها را ببینید؛ برای آگاهی از امکان کلاس آنلاین یا کارگاه حضوری، درخواست اطلاعات بفرستید.</p></div>
          <div className="online-actions"><Link href="/in-person" className="btn btn--gold">اطلاع از کارگاه حضوری</Link><Link href="/courses" className="btn btn--light">۳۱ دوره ویدیویی</Link></div>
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
