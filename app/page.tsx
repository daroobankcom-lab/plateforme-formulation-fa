import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";
import { lireCours, lireLivresPublies, lireFaq } from "@/lib/catalog";
import { toman, num } from "@/lib/store";

export const dynamic = "force-dynamic";

const benefits = [
  { icon: "flask" as const, title: "یادگیری با عمل", text: "از نوشتن فرمول تا ساخت و آزمون پایداری؛ هر درس یک قدم واقعی است." },
  { icon: "book" as const, title: "منابع کنار دست شما", text: "کتاب‌ها و پروتکل‌هایی که هر وقت لازم باشد به آن‌ها برمی‌گردید." },
  { icon: "award" as const, title: "مسیر روشن رشد", text: "از مبانی شروع کنید و با تمرین، بازخورد و گواهی پیش بروید." },
  { icon: "infinity" as const, title: "دسترسی ماندگار", text: "دوره‌ها و کتاب‌های خریداری‌شده در حساب شما باقی می‌مانند." },
];

const steps = [
  { number: "۰۱", title: "مفهوم را بفهمید", text: "بدانید هر ماده چرا در فرمول حضور دارد." },
  { number: "۰۲", title: "با راهنما بسازید", text: "فرمول را مرحله‌به‌مرحله اجرا کنید." },
  { number: "۰۳", title: "بسنجید و اصلاح کنید", text: "نتایج را ثبت کنید و از خطاها یاد بگیرید." },
  { number: "۰۴", title: "به محصول برسید", text: "فرمولی مستند و قابل تکرار داشته باشید." },
];

export default function HomePage() {
  const courses = lireCours().slice(0, 3);
  const books = lireLivresPublies().slice(0, 3);
  const faq = lireFaq().slice(0, 4);

  return (
    <main>
      <section className="home-hero">
        <div className="container home-hero__grid">
          <div className="home-hero__copy">
            <p className="eyebrow"><span className="eyebrow__line" /> آکادمی تخصصی فرمولاسیون آرایشی</p>
            <h1>از کنجکاوی تا <span>خلق یک محصول واقعی.</span></h1>
            <p className="home-hero__lead">فرمولاسیون فقط یک دستور نیست؛ ترکیبی از علم، دقت و تجربه است. با دوره‌های کاربردی و منابع آزمایشگاهی ما، مسیر ساختن را از همان قدم اول آغاز کنید.</p>
            <div className="home-hero__actions">
              <Link href="/courses" className="btn btn--primary">دوره مناسبم را پیدا کنم ←</Link>
              <Link href="/about" className="text-link">با روش ما آشنا شوید <span aria-hidden="true">↗</span></Link>
            </div>
            <div className="home-hero__trust" aria-label="ویژگی‌های آموزش">
              <span>آموزش به زبان فارسی</span><span>تمرین عملی</span><span>دسترسی دائمی</span>
            </div>
          </div>
          <div className="home-hero__visual">
            <img src="/images/hero-lab.jpg" alt="میز فرمولاسیون با مواد اولیه گیاهی، شیشه‌آلات و ترازوی آزمایشگاهی" fetchPriority="high" />
            <div className="home-hero__image-label"><span>دفترچهٔ فرمولیست / ۰۱</span><strong>یادگیری از دل آزمایشگاه</strong></div>
            <span className="home-hero__seal" aria-hidden="true">علم<br />+<br />ساخت</span>
          </div>
        </div>
        <div className="container home-hero__bottom"><span>بیایید از همین‌جا شروع کنیم</span><a href="#learning" aria-label="رفتن به مسیرهای یادگیری">↓</a><span lang="en" dir="ltr">COSMETIQUE PRO / ACADEMY</span></div>
      </section>

      <section className="home-benefits" aria-label="چرا کاسمتیک‌پرو">
        <div className="container home-benefits__grid">
          {benefits.map((benefit) => <div key={benefit.title} className="home-benefit">
            <span className="home-benefit__icon"><Icon name={benefit.icon} size={24} /></span>
            <div><h2>{benefit.title}</h2><p>{benefit.text}</p></div>
          </div>)}
        </div>
      </section>

      <section id="learning" className="section section--cream">
        <div className="container">
          <div className="section-heading"><div><p className="eyebrow">راه‌های یادگیری</p><h2>مسیر شما، با زمان و هدف شما.</h2></div><p>می‌خواهید در خانه تمرین کنید، با مدرس در کلاس باشید یا پشت میز آزمایشگاه بسازید؟ از اینجا شروع کنید.</p></div>
          <div className="learning-paths">
            <Link href="/courses" className="learning-path learning-path--featured"><span className="learning-path__number">۰۱ / ویدیویی</span><Icon name="circle-play" size={36} /><div><h3>با سرعت خودتان یاد بگیرید</h3><p>دوره‌های ویدیویی از مبانی تا موضوعات پیشرفته، هر زمان و هر جا.</p></div><span className="learning-path__link">مشاهده دوره‌ها ←</span></Link>
            <Link href="/in-person" className="learning-path"><span className="learning-path__number">۰۲ / حضوری</span><Icon name="flask" size={36} /><div><h3>پشت میز کارگاه بسازید</h3><p>تجربه ساخت عملی در گروه کوچک و کنار مدرس.</p></div><span className="learning-path__link">آشنایی با کارگاه‌ها ←</span></Link>
            <Link href="/distance-learning" className="learning-path"><span className="learning-path__number">۰۳ / آنلاین زنده</span><Icon name="video" size={36} /><div><h3>از هر شهر همراه شوید</h3><p>کلاس تعاملی، پرسش زنده و بازخورد برای تمرین شما.</p></div><span className="learning-path__link">مشاهده کلاس‌ها ←</span></Link>
          </div>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <div className="section-heading"><div><p className="eyebrow">منتخب آکادمی</p><h2>از یک دوره خوب شروع کنید.</h2></div><Link href="/courses" className="text-link">همه دوره‌ها را ببینید ←</Link></div>
          <div className="grid grid--3">
            {courses.map((course, index) => <Link key={course.slug} href={`/courses/${course.slug}`} className="card course-card">
              <div className={`course-visual course-visual--${course.couleur}`}><span className="course-visual__index">دوره / {num(index + 1)}</span><Icon name="flask" size={48} /><span className="course-visual__label">{course.pole.replace(/^قطب [۰-۹0-9]+ — /, "")}</span></div>
              <div className="card-body"><div className="course-badges"><span className="badge">{course.niveau}</span><span className="badge badge--line">{num(course.dureeHeures)} ساعت آموزش</span></div><h3 className="card-title">{course.titre}</h3><p className="card-sub">{course.sousTitre}</p><div className="card-end"><span className="price">{toman(course.prix)}</span><span className="card-end__arrow" aria-hidden="true">↗</span></div></div>
            </Link>)}
          </div>
        </div>
      </section>

      <section className="section section--pine home-method">
        <div className="container home-method__grid">
          <div className="home-method__intro"><p className="eyebrow">روش ما</p><h2>دانستن کافی نیست. <span>باید ساخت.</span></h2><p>در هر مرحله کنار شماییم؛ از شناخت ماده اولیه تا آزمون محصول نهایی. آموزش را با مشاهده شروع می‌کنیم و با تجربه واقعی کامل می‌کنیم.</p><Link href="/about" className="btn btn--light">بیشتر درباره آکادمی ←</Link></div>
          <div className="home-method__steps">{steps.map((step) => <div key={step.number} className="home-method__step"><span>{step.number}</span><div><h3>{step.title}</h3><p>{step.text}</p></div></div>)}</div>
        </div>
      </section>

      <section className="section section--cream">
        <div className="container">
          <div className="section-heading"><div><p className="eyebrow">برای روی میز کار شما</p><h2>کتاب‌هایی برای رجوع دوباره.</h2></div><Link href="/books" className="text-link">ورود به فروشگاه کتاب ←</Link></div>
          <div className="grid grid--3">{books.map((book) => <Link key={book.slug} href={`/books/${book.slug}`} className="card book-card"><div className="book-card__visual"><BookCover titre={book.titre} auteur={book.auteur} couleur={book.couleur} image={book.couverture} ratio="bandeau" /></div><div className="card-body"><span className="eyebrow">کتاب دیجیتال / {book.format}</span><h3 className="card-title">{book.titre}</h3><p className="card-sub">{book.sousTitre}</p><div className="card-end"><span className="price">{toman(book.prix)}</span><span className="card-end__arrow" aria-hidden="true">↗</span></div></div></Link>)}</div>
        </div>
      </section>

      <section className="section home-quote"><div className="container home-quote__grid"><div><p className="eyebrow">تجربه هنرجویان</p><h2>پشت هر فرمول، یک داستان یادگیری است.</h2></div><div className="home-quote__body"><span aria-hidden="true">“</span><blockquote>برای اولین بار توانستم فرمول کرم خودم را بنویسم و بعد از دو ماه هم پایدار بماند. انضباط آزمایشگاهی این دوره واقعاً فرق می‌کند.</blockquote><p>مریم احمدی <span>— فرمولیست مستقل</span></p></div></div></section>

      <section className="section section--cream"><div className="container faq-preview"><div><p className="eyebrow">راهنمای شما</p><h2>شاید پاسخ سؤال شما همین‌جاست.</h2><p className="muted">درباره ثبت‌نام، دسترسی به دوره‌ها و کتاب‌ها بیشتر بدانید.</p><Link href="/faq" className="text-link">تمام پرسش‌ها ←</Link></div><div className="faq-list">{faq.map((item) => <details key={item.q} className="faq-item"><summary>{item.q}</summary><p>{item.a}</p></details>)}</div></div></section>

      <section className="section"><div className="container"><div className="closing-cta"><div><p className="eyebrow">نوبت شماست</p><h2>اولین فرمول، از یک تصمیم شروع می‌شود.</h2><p>مسیر یادگیری خود را پیدا کنید. اگر هنوز مطمئن نیستید، ما راهنمای شما هستیم.</p></div><div className="closing-cta__actions"><Link href="/register" className="btn btn--gold">ثبت‌نام رایگان ←</Link><Link href="/contact" className="btn btn--outline-light">درخواست مشاوره</Link></div></div></div></section>
    </main>
  );
}
