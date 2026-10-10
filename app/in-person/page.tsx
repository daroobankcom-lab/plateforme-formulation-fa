import Link from "next/link";
import Icon from "@/components/Icon";

export const metadata = {
  title: "آموزش حضوری فرمولاسیون آرایشی در ایران — کاسمتیک‌پرو",
  description: "کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی؛ ساخت محصول در آزمایشگاه، گروه کوچک، بازخورد مستقیم مدرس و گواهی پایان دوره.",
};

const ATELIERS = [
  {
    icon: "droplet" as const,
    title: "کارگاه کرم و امولسیون",
    text: "ساخت یک لوسیون و یک کرم پایدار؛ انتخاب امولسیفایر، کنترل دما، همگن‌سازی و ارزیابی بافت.",
    duration: "۲ روز · ۱۲ ساعت",
    level: "مبتدی تا متوسط",
  },
  {
    icon: "droplets" as const,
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

export default function InPersonPage() {
  return (
    <main>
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
            <span className="mode-summary__icon" aria-hidden="true"><Icon name="flask" size={34} /></span>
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
                <span className="mode-card__icon" aria-hidden="true"><Icon name={item.icon} size={30} /></span>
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
    </main>
  );
}
