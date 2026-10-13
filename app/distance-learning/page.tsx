import Link from "next/link";
import Icon from "@/components/Icon";

export const metadata = {
  title: "آموزش آنلاین زنده فرمولاسیون آرایشی — کاسمتیک‌پرو",
  description: "کلاس‌های آنلاین و تعاملی فرمولاسیون آرایشی برای هنرجویان سراسر ایران؛ جلسه زنده، تمرین، بازخورد مدرس و فایل ضبط‌شده کلاس.",
};

const FEATURES = [
  { icon: "video" as const, title: "کلاس زنده و تعاملی", text: "مدرس فرایند را مرحله‌به‌مرحله اجرا می‌کند و شما همان لحظه پرسش می‌پرسید." },
  { icon: "file-text" as const, title: "پروتکل پیش از کلاس", text: "فهرست مواد، تجهیزات، نکات ایمنی و برگه ساخت را پیش از جلسه دریافت می‌کنید." },
  { icon: "circle-play" as const, title: "بازپخش جلسه", text: "فایل ضبط‌شده برای مرور مراحل و تکمیل تمرین در حساب شما قرار می‌گیرد." },
  { icon: "message-circle" as const, title: "بازخورد روی فرمول", text: "تمرین و نتایج خود را می‌فرستید و درباره اصلاح فرمول بازخورد تخصصی می‌گیرید." },
];

const PATHS = [
  { title: "مبانی تا اولین فرمول", level: "مبتدی", sessions: "۴ جلسه زنده", text: "خواندن فرمول، درصدها، انتخاب مواد و ساخت نخستین امولسیون ساده." },
  { title: "امولسیون و طراحی بافت", level: "متوسط", sessions: "۵ جلسه زنده", text: "HLB، امولسیفایر، رئولوژی، همگن‌سازی و عیب‌یابی کرم و لوسیون." },
  { title: "پایداری و کنترل کیفیت", level: "پیشرفته", sessions: "۴ جلسه زنده", text: "طراحی آزمون، تحلیل pH و ویسکوزیته، چرخه دمایی و اصلاح داده‌محور." },
];

export default function DistanceLearningPage() {
  return (
    <main>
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
            <div className="online-screen__body"><span aria-hidden="true"><Icon name="flask" size={30} /></span><strong>آزمایشگاه مدرس</strong><small>نمایش زنده مراحل ساخت و کنترل کیفیت</small></div>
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
              <article key={feature.title}><span aria-hidden="true"><Icon name={feature.icon} size={28} /></span><h3>{feature.title}</h3><p>{feature.text}</p></article>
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


    </main>
  );
}
