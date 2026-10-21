import Link from "next/link";
import { lireCours } from "@/lib/catalog";
import { num } from "@/lib/store";
import CourseCatalog from "@/components/CourseCatalog";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL, descriptionSeo } from "@/lib/seo";

export const dynamic = "force-dynamic";
export const metadata = {
  ...alternates("/courses"),
  title: "دوره فرمولاسیون آرایشی و بهداشتی | کاسمتیک‌پرو",
  description: "از میان ۳۱ دوره ویدیویی فرمولاسیون آرایشی و بهداشتی در شش حوزه انتخاب کنید؛ مبانی، پوست و مو، امولسیون، صابون و کنترل کیفیت.",
};

export default function CoursesPage() {
  const courses = lireCours();
  const hours = courses.reduce((total, course) => total + course.dureeHeures, 0);

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    name: "دوره‌های ویدیویی فرمولاسیون آرایشی",
    url: new URL("/courses", SITE_URL).toString(),
    inLanguage: "fa-IR",
    mainEntity: {
      "@type": "ItemList",
      numberOfItems: courses.length,
      itemListElement: courses.map((c, i) => ({
        "@type": "ListItem",
        position: i + 1,
        item: {
          "@type": "Course",
          name: c.titre,
          url: new URL(`/courses/${c.slug}`, SITE_URL).toString(),
          description: descriptionSeo(c.description || c.resume),
        },
      })),
    },
  };

  return (
    <main>
      <JsonLd data={jsonLd} />
      <section className="courses-hero">
        <div className="container">
          <p className="eyebrow">آموزش ویدیویی پیش‌ضبط‌شده</p>
          <h1>۳۱ دوره حرفه‌ای فرمولاسیون آرایشی و بهداشتی</h1>
          <p className="courses-lede">دوره‌های ویدیویی فرمولاسیون آرایشی و بهداشتی را بر اساس موضوع و سطح بررسی کنید: از پیش‌فرمولاسیون و مواد اولیه تا مراقبت پوست و مو، شوینده، صابون‌سازی و ارزیابی محصول. جزئیات، برنامه و مدت هر دوره در صفحه اختصاصی آن آمده است.</p>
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
          <Mode icon="🎥" title="ویدیوی پیش‌ضبط‌شده" text="شروع فوری، تماشای نامحدود و یادگیری با برنامه شخصی شما." href="#catalogue" cta="انتخاب از ۳۱ دوره" />
          <Mode icon="💻" title="کلاس آنلاین زنده" text="جلسه تعاملی از هر شهر ایران، بازخورد مدرس و تمرین هدایت‌شده." href="/distance-learning" cta="مشاهده آموزش آنلاین" />
          <Mode icon="🧪" title="کارگاه حضوری" text="ساخت محصول در کارگاه، کار با تجهیزات و اصلاح فرمول کنار مدرس." href="/in-person" cta="مشاهده آموزش حضوری" />
        </div>
      </section>
      <style>{`
        .courses-hero{background:linear-gradient(145deg,#102d23,#1b5142);color:var(--white);padding:72px 0 62px}.courses-hero .eyebrow{color:var(--sand-m)}.courses-hero h1{color:var(--white);max-width:850px;font-size:clamp(2rem,4vw,3rem)}.courses-lede{color:#d8e6e0;max-width:780px;font-size:1.08rem;line-height:2}.courses-stats{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}.courses-stats span{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:10px;padding:9px 14px}.courses-stats strong{color:var(--sand-m);margin-left:4px}.courses-actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}.btn--outline-light{display:inline-flex;align-items:center;border:1px solid rgba(255,255,255,.6);color:var(--white);border-radius:999px;padding:13px 26px;font-weight:800}.btn--outline-light:hover{background:var(--white);color:var(--pine)}.courses-intro{display:flex;justify-content:space-between;gap:24px;align-items:end;margin-bottom:28px}.courses-intro h2{margin-bottom:0}.courses-intro>p{max-width:430px;color:var(--mut);margin:0}.learning-modes{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.learning-mode{background:var(--white);border:1px solid var(--line);border-radius:14px;padding:25px}.learning-mode>span{font-size:1.8rem}.learning-mode h2{font-size:1.15rem;margin-top:10px}.learning-mode p{color:var(--mut);font-size:.92rem;min-height:58px}@media(max-width:780px){.courses-intro{display:block}.courses-intro>p{margin-top:10px}.learning-modes{grid-template-columns:1fr}}
      `}</style>
    </main>
  );
}
function Mode({ icon, title, text, href, cta }: { icon:string; title:string; text:string; href:string; cta:string }) {
  return <div className="learning-mode"><span aria-hidden="true">{icon}</span><h2>{title}</h2><p>{text}</p><Link href={href} className="btn btn--primary btn--sm">{cta}</Link></div>;
}
