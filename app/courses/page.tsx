import Link from "next/link";
import Icon from "@/components/Icon";
import { lireCours } from "@/lib/catalog";
import { num } from "@/lib/store";
import CourseCatalog from "@/components/CourseCatalog";

export const dynamic = "force-dynamic";
export const metadata = {
  title: "۳۱ دوره ویدیویی فرمولاسیون آرایشی — کاسمتیک‌پرو",
  description: "کاتالوگ کامل ۳۱ آموزش ویدیویی پیش‌ضبط‌شده فرمولاسیون آرایشی در شش حوزه تخصصی؛ با دسترسی مادام‌العمر.",
};

export default function CoursesPage() {
  const courses = lireCours();
  const hours = courses.reduce((total, course) => total + course.dureeHeures, 0);
  return (
    <main>
      <section className="courses-hero">
        <div className="container">
          <p className="eyebrow">آموزش ویدیویی پیش‌ضبط‌شده</p>
          <h1>۳۱ دوره حرفه‌ای فرمولاسیون آرایشی و بهداشتی</h1>
          <p className="courses-lede">همان کاتالوگ کامل مرجع فرانسوی، اکنون به زبان فارسی: از پیش‌فرمولاسیون و مواد اولیه تا درموکازمتیک، علوم مو، صابون‌سازی و ارزیابی بالینی. با سرعت خودتان یاد بگیرید و برای همیشه به محتوای خریداری‌شده دسترسی داشته باشید.</p>
          <div className="courses-stats">
            <span><strong>{num(courses.length)}</strong> دوره تخصصی</span><span><strong>۶</strong> قطب آموزشی</span>
            <span><strong>{num(hours)}</strong> ساعت آموزش</span><span><strong>∞</strong> دسترسی مادام‌العمر</span>
          </div>
          <div className="courses-actions">
            <a href="#catalogue" className="btn btn--gold">مشاهده کاتالوگ</a>
            <Link href="/distance-learning" className="btn btn--light">کلاس آنلاین زنده</Link>
            <Link href="/in-person" className="btn btn--outline-light">دوره حضوری</Link>
          </div>
        </div>
      </section>

      <section id="catalogue" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="courses-intro"><div><p className="eyebrow">کاتالوگ رسمی</p><h2>دوره مناسب مسیر حرفه‌ای خود را پیدا کنید</h2></div><p>با جست‌وجو و فیلترهای حوزه تخصصی و سطح، میان هر ۳۱ دوره حرکت کنید.</p></div>
          <CourseCatalog courses={courses} />
        </div>
      </section>

      <section className="section section--cream">
        <div className="container learning-modes">
          <Mode icon="video" title="ویدیوی پیش‌ضبط‌شده" text="شروع فوری، تماشای نامحدود و یادگیری با برنامه شخصی شما." href="#catalogue" cta="انتخاب از ۳۱ دوره" />
          <Mode icon="circle-play" title="کلاس آنلاین زنده" text="جلسه تعاملی از هر شهر ایران، بازخورد مدرس و تمرین هدایت‌شده." href="/distance-learning" cta="مشاهده آموزش آنلاین" />
          <Mode icon="flask" title="کارگاه حضوری" text="ساخت محصول در کارگاه، کار با تجهیزات و اصلاح فرمول کنار مدرس." href="/in-person" cta="مشاهده آموزش حضوری" />
        </div>
      </section>

    </main>
  );
}
function Mode({ icon, title, text, href, cta }: { icon: "video" | "circle-play" | "flask"; title: string; text: string; href: string; cta: string }) {
  return <div className="learning-mode"><span aria-hidden="true"><Icon name={icon} size={30} /></span><h2>{title}</h2><p>{text}</p><Link href={href} className="btn btn--primary btn--sm">{cta}</Link></div>;
}
