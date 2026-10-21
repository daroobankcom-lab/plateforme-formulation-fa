import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL } from "@/lib/seo";

export const metadata = {
  ...alternates("/in-person"),
  title: "کارگاه حضوری فرمولاسیون آرایشی | کاسمتیک‌پرو",
  description: "کارگاه حضوری فرمولاسیون آرایشی و بهداشتی درباره کرم، شامپو و پایداری محصول؛ شهر، تاریخ، ظرفیت و شهریه هر نوبت پس از نهایی‌شدن برنامه اعلام می‌شود.",
};

const ATELIERS = [
  {
    icon: "🧴",
    title: "کرم و امولسیون",
    text: "موضوع‌های قابل بررسی: انتخاب امولسیفایر، ترتیب افزودن، فرایند ساخت و ارزیابی بافت.",
  },
  {
    icon: "🧼",
    title: "شوینده و شامپو",
    text: "موضوع‌های قابل بررسی: سامانه سورفکتانت، کف، ویسکوزیته، pH و انتخاب نگهدارنده.",
  },
  {
    icon: "🧪",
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
      <section className="mode-hero mode-hero--lab">
        <div className="container mode-hero__grid">
          <div>
            <p className="eyebrow">آموزش در کارگاه</p>
            <h1>کارگاه حضوری فرمولاسیون آرایشی و بهداشتی</h1>
            <p className="mode-lede">
              این صفحه موضوع‌های پیشنهادی برای کارگاه حضوری فرمولاسیون را معرفی می‌کند. زمان، شهر،
              ظرفیت، شهریه و شرایط هر نوبت هنوز باید نهایی و از طریق صفحه تماس تأیید شود.
            </p>
            <div className="mode-actions">
              <Link href="/contact" className="btn btn--gold">درخواست برنامه و ثبت علاقه‌مندی</Link>
              <a href="#workshops" className="btn btn--light">مشاهده کارگاه‌ها</a>
            </div>
          </div>
          <aside className="mode-summary" aria-label="مشخصات آموزش حضوری">
            <span className="mode-summary__icon" aria-hidden="true">🧑‍🔬</span>
            <h2>اطلاعاتی که باید برای هر نوبت تأیید شود</h2>
            <ul>
              <li>شهر، محل و تاریخ برگزاری</li>
              <li>ظرفیت، سطح و پیش‌نیازها</li>
              <li>محتوا، امکانات و وسایل موردنیاز</li>
              <li>شهریه و شرایط ثبت‌نام</li>
            </ul>
          </aside>
        </div>
      </section>

      <section className="mode-strip">
        <div className="container mode-strip__grid">
          <div><strong>موضوع‌ها</strong><span>کرم، امولسیون، شامپو و پایداری</span></div>
          <div><strong>زمان</strong><span>پس از نهایی‌شدن برنامه اعلام می‌شود</span></div>
          <div><strong>مکان</strong><span>شهر هر نوبت باید تأیید شود</span></div>
          <div><strong>هزینه</strong><span>شهریه پیش از ثبت‌نام اعلام می‌شود</span></div>
        </div>
      </section>

      <section id="workshops" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <p className="eyebrow">موضوع‌های پیشنهادی</p>
          <h2>موضوع‌های قابل بررسی در کارگاه حضوری</h2>
          <p className="lede">این موارد فهرست موضوعی هستند، نه برنامه قطعی. جزئیات هر کارگاه پس از تأیید برگزارکننده اعلام خواهد شد.</p>
          <div className="mode-cards">
            {ATELIERS.map((item) => (
              <article className="mode-card" key={item.title}>
                <span className="mode-card__icon" aria-hidden="true">{item.icon}</span>
                <div className="mode-card__badges"><span>موضوع پیشنهادی</span></div>
                <h3>{item.title}</h3>
                <p>{item.text}</p>
                <Link href="/contact">اطلاع از نوبت بعدی ←</Link>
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
            <ol className="mode-steps">
              <li><span>۱</span><div><strong>ارسال درخواست</strong><p>موضوع موردنظر، سطح تجربه و شهر پیشنهادی خود را در فرم تماس بنویسید.</p></div></li>
              <li><span>۲</span><div><strong>تأیید امکان برگزاری</strong><p>برگزاری هر موضوع و شهر باید جداگانه بررسی و نهایی شود.</p></div></li>
              <li><span>۳</span><div><strong>دریافت جزئیات</strong><p>در صورت برنامه‌ریزی، تاریخ، نشانی، ظرفیت، شهریه و پیش‌نیازها اعلام می‌شود.</p></div></li>
              <li><span>۴</span><div><strong>تصمیم برای ثبت‌نام</strong><p>پس از دریافت شرایط کامل، می‌توانید درباره ثبت‌نام تصمیم بگیرید.</p></div></li>
            </ol>
          </div>
          <aside className="mode-note">
            <h2>مخاطبان احتمالی</h2>
            <p>موضوع‌های پیشنهادی می‌توانند برای فرمولیست‌های تازه‌کار، صاحبان برند و مسئولان تولید جالب باشند؛ سطح و پیش‌نیاز هر نوبت باید جداگانه اعلام شود.</p>
            <hr />
            <h3>درخواست گروهی یا سازمانی</h3>
            <p>اگر برای تیم خود کارگاه حضوری می‌خواهید، موضوع، شهر و تعداد افراد را ارسال کنید تا امکان برگزاری بررسی شود.</p>
            <Link href="/contact" className="btn btn--primary btn--block">ارسال درخواست</Link>
          </aside>
        </div>
      </section>

      <section className="section section--tight">
        <div className="container mode-final">
          <div><p className="eyebrow">گزینه دیگر</p><h2>اگر ترجیح می‌دهید از راه دور یاد بگیرید</h2><p>برای اطلاع از امکان کلاس آنلاین زنده، درباره برنامه هر نوبت پرس‌وجو کنید؛ دوره‌های ویدیویی را نیز می‌توانید با برنامه خودتان بررسی کنید.</p></div>
          <div className="mode-actions"><Link href="/distance-learning" className="btn btn--primary">درخواست اطلاعات کلاس آنلاین</Link><Link href="/courses" className="btn btn--ghost">۳۱ دوره ویدیویی</Link></div>
        </div>
      </section>
      <ModeStyles />
    </main>
  );
}

function ModeStyles() {
  return <style>{`
    .mode-hero{padding:72px 0;background:linear-gradient(135deg,#102b22,#1f5848);color:var(--white)}.mode-hero .eyebrow{color:var(--sand-m)}.mode-hero h1{color:var(--white);font-size:clamp(2rem,4vw,3rem);max-width:760px}.mode-hero__grid{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:54px;align-items:center}.mode-lede{color:#d7e4df;font-size:1.07rem;line-height:2;max-width:720px}.mode-actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:25px}.mode-summary{background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.2);border-radius:18px;padding:26px}.mode-summary__icon{font-size:2.2rem}.mode-summary h2{color:var(--white);font-size:1.25rem;margin:10px 0}.mode-summary ul{margin:0;padding-right:20px;color:#d7e4df;line-height:2}.mode-strip{background:var(--white);border-bottom:1px solid var(--line)}.mode-strip__grid{display:grid;grid-template-columns:repeat(4,1fr)}.mode-strip__grid>div{padding:22px 16px;border-left:1px solid var(--line)}.mode-strip strong,.mode-strip span{display:block}.mode-strip strong{color:var(--pine);font-size:1.05rem}.mode-strip span{color:var(--mut);font-size:.82rem}.mode-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:30px}.mode-card{background:var(--white);border:1px solid var(--line);border-radius:16px;padding:25px;display:flex;flex-direction:column}.mode-card__icon{font-size:2rem}.mode-card__badges{display:flex;gap:7px;flex-wrap:wrap;margin:12px 0}.mode-card__badges span{font-size:.72rem;font-weight:800;background:var(--cream);border-radius:999px;padding:4px 9px}.mode-card h3{font-size:1.16rem}.mode-card p{color:var(--mut);font-size:.92rem;line-height:1.9;flex:1}.mode-card a{font-weight:800}.mode-two{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:55px;align-items:start}.mode-steps{list-style:none;padding:0;margin:24px 0 0}.mode-steps li{display:flex;gap:15px;padding:15px 0;border-bottom:1px solid var(--line)}.mode-steps li>span{flex:none;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:var(--pine);color:var(--white);font-weight:800}.mode-steps p{margin:3px 0 0;color:var(--mut)}.mode-note{background:var(--white);border:1px solid var(--line);border-radius:16px;padding:26px;box-shadow:var(--shadow)}.mode-note h2{font-size:1.25rem}.mode-note h3{font-size:1rem}.mode-note p{color:var(--mut);font-size:.9rem}.mode-note hr{border:0;border-top:1px solid var(--line);margin:20px 0}.mode-final{background:var(--brass-l);border:1px solid #e5d1aa;border-radius:18px;padding:34px!important;display:flex;justify-content:space-between;align-items:center;gap:25px}.mode-final p{margin-bottom:0;color:var(--mut)}
    @media(max-width:900px){.mode-hero__grid,.mode-two{grid-template-columns:1fr}.mode-cards{grid-template-columns:1fr 1fr}.mode-strip__grid{grid-template-columns:1fr 1fr}.mode-final{display:block}.mode-final .mode-actions{margin-top:20px}}
    @media(max-width:620px){.mode-cards{grid-template-columns:1fr}.mode-strip__grid{grid-template-columns:1fr}.mode-strip__grid>div{border-left:0;border-bottom:1px solid var(--line)}}
  `}</style>;
}
