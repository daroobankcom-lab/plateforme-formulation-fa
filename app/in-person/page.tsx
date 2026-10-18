import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL } from "@/lib/seo";

export const metadata = {
  ...alternates("/in-person"),
  title: "آموزش حضوری فرمولاسیون آرایشی در ایران — کاسمتیک‌پرو",
  description: "کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی؛ ساخت محصول در آزمایشگاه، گروه کوچک، بازخورد مستقیم مدرس و گواهی پایان دوره.",
};

const ATELIERS = [
  {
    icon: "🧴",
    title: "کارگاه کرم و امولسیون",
    text: "ساخت یک لوسیون و یک کرم پایدار؛ انتخاب امولسیفایر، کنترل دما، همگن‌سازی و ارزیابی بافت.",
    duration: "۲ روز · ۱۲ ساعت",
    level: "مبتدی تا متوسط",
  },
  {
    icon: "🧼",
    title: "کارگاه شوینده و شامپو",
    text: "طراحی سامانه سورفکتانت، کنترل کف و ملایمت، تنظیم ویسکوزیته، pH و نگهدارنده.",
    duration: "۲ روز · ۱۰ ساعت",
    level: "متوسط",
  },
  {
    icon: "🧪",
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
      <section className="mode-hero mode-hero--lab">
        <div className="container mode-hero__grid">
          <div>
            <p className="eyebrow">آموزش در کارگاه</p>
            <h1>دوره‌های حضوری فرمولاسیون آرایشی و بهداشتی</h1>
            <p className="mode-lede">
              مواد را وزن کنید، فرمول را بسازید و نتیجه را همان‌جا کنار مدرس تحلیل کنید. کارگاه‌های
              حضوری در گروه‌های کوچک برگزار می‌شوند تا هر هنرجو زمان کافی برای کار عملی و پرسش داشته باشد.
            </p>
            <div className="mode-actions">
              <Link href="/contact" className="btn btn--gold">درخواست برنامه و ثبت علاقه‌مندی</Link>
              <a href="#workshops" className="btn btn--light">مشاهده کارگاه‌ها</a>
            </div>
          </div>
          <aside className="mode-summary" aria-label="مشخصات آموزش حضوری">
            <span className="mode-summary__icon" aria-hidden="true">🧑‍🔬</span>
            <h2>یادگیری واقعی پشت میز آزمایشگاه</h2>
            <ul>
              <li>گروه کوچک و بازخورد مستقیم مدرس</li>
              <li>مواد اولیه و تجهیزات کارگاهی</li>
              <li>جزوه، پروتکل ساخت و برگه ثبت نتایج</li>
              <li>گواهی پایان کارگاه</li>
            </ul>
          </aside>
        </div>
      </section>

      <section className="mode-strip">
        <div className="container mode-strip__grid">
          <div><strong>۱۰۰٪ عملی</strong><span>ساخت محصول توسط خود هنرجو</span></div>
          <div><strong>ظرفیت محدود</strong><span>برای حفظ کیفیت آموزش</span></div>
          <div><strong>در ایران</strong><span>محل دقیق با هر نوبت اعلام می‌شود</span></div>
          <div><strong>پشتیبانی</strong><span>پیگیری پرسش‌ها پس از کارگاه</span></div>
        </div>
      </section>

      <section id="workshops" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <p className="eyebrow">کارگاه‌های پیشنهادی</p>
          <h2>یک موضوع، یک خروجی قابل اندازه‌گیری</h2>
          <p className="lede">تاریخ، شهر محل برگزاری، ظرفیت و شهریه هر نوبت پس از قطعی‌شدن برنامه اعلام می‌شود.</p>
          <div className="mode-cards">
            {ATELIERS.map((item) => (
              <article className="mode-card" key={item.title}>
                <span className="mode-card__icon" aria-hidden="true">{item.icon}</span>
                <div className="mode-card__badges"><span>{item.level}</span><span>{item.duration}</span></div>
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
            <h2>از انتخاب کارگاه تا محصول نهایی</h2>
            <ol className="mode-steps">
              <li><span>۱</span><div><strong>ثبت علاقه‌مندی</strong><p>موضوع موردنظر، سطح تجربه و شهر خود را برای ما بفرستید.</p></div></li>
              <li><span>۲</span><div><strong>دریافت برنامه قطعی</strong><p>تاریخ، نشانی، ظرفیت، شهریه و فهرست وسایل شخصی اعلام می‌شود.</p></div></li>
              <li><span>۳</span><div><strong>کار عملی هدایت‌شده</strong><p>هر مرحله را اجرا، اندازه‌گیری و در برگه ساخت ثبت می‌کنید.</p></div></li>
              <li><span>۴</span><div><strong>ارزیابی و پشتیبانی</strong><p>محصول، فرمول و نتایج شما مرور می‌شود و گواهی دریافت می‌کنید.</p></div></li>
            </ol>
          </div>
          <aside className="mode-note">
            <h2>برای چه کسانی مناسب است؟</h2>
            <p>فرمولیست‌های تازه‌کار، صاحبان برند، مسئولان تولید و علاقه‌مندانی که می‌خواهند پیش از سرمایه‌گذاری، فرایند آزمایشگاهی را تجربه کنند.</p>
            <hr />
            <h3>کارگاه اختصاصی سازمانی</h3>
            <p>برای آزمایشگاه‌ها و تیم‌های تولید، امکان طراحی محتوای اختصاصی بر اساس تجهیزات و محصولات مجموعه وجود دارد.</p>
            <Link href="/contact" className="btn btn--primary btn--block">درخواست مشاوره</Link>
          </aside>
        </div>
      </section>

      <section className="section section--tight">
        <div className="container mode-final">
          <div><p className="eyebrow">گزینه دیگر</p><h2>امکان حضور در کارگاه را ندارید؟</h2><p>در کلاس آنلاین زنده از هر شهر ایران شرکت کنید یا آموزش‌های ویدیویی را با برنامه خودتان ببینید.</p></div>
          <div className="mode-actions"><Link href="/distance-learning" className="btn btn--primary">آموزش آنلاین زنده</Link><Link href="/courses" className="btn btn--ghost">۳۱ دوره ویدیویی</Link></div>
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
