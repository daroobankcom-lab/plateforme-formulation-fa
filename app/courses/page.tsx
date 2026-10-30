import Link from "next/link";
import { lireCours, urlSlugCours } from "@/lib/catalog";
import { num } from "@/lib/store";
import CourseCatalog from "@/components/CourseCatalog";
import Icon from "@/components/Icon";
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
          url: new URL(`/courses/${urlSlugCours(c)}`, SITE_URL).toString(),
          description: descriptionSeo(c.description || c.resume),
        },
      })),
    },
  };

  return (
    <main>
      <JsonLd data={jsonLd} />
      <section className="hero hero--plain">
        <div className="container" style={{ paddingBlock: "clamp(52px,7vw,78px)" }}>
          <p className="eyebrow">آموزش ویدیویی پیش‌ضبط‌شده</p>
          <h1 style={{ maxWidth: "850px" }}>۳۱ دوره حرفه‌ای فرمولاسیون آرایشی و بهداشتی</h1>
          <p className="hero__lede">
            دوره‌های ویدیویی فرمولاسیون آرایشی و بهداشتی را بر اساس موضوع و سطح بررسی کنید: از
            پیش‌فرمولاسیون و مواد اولیه تا مراقبت پوست و مو، شوینده، صابون‌سازی و ارزیابی محصول.
            جزئیات، برنامه و مدت هر دوره در صفحه اختصاصی آن آمده است.
          </p>
          <div className="courses-stats">
            <span><strong>{num(courses.length)}</strong> دوره تخصصی</span>
            <span><strong>۶</strong> قطب آموزشی</span>
            <span><strong>{num(hours)}</strong> ساعت آموزش</span>
            <span><strong>∞</strong> دسترسی مادام‌العمر</span>
          </div>
          <div className="hero-actions" style={{ marginTop: "28px" }}>
            <a href="#catalogue" className="btn btn--gold btn--lg">مشاهده کاتالوگ</a>
            <Link href="/online-cosmetic-formulation-courses" className="btn--outline-light">دوره‌های آنلاین</Link>
            <Link href="/in-person-cosmetic-formulation-workshops" className="btn--outline-light">دوره حضوری</Link>
          </div>
        </div>
      </section>

      <section id="catalogue" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="courses-intro">
            <div>
              <p className="eyebrow">کاتالوگ رسمی</p>
              <h2 style={{ marginBottom: 0 }}>دوره مناسب مسیر حرفه‌ای خود را پیدا کنید</h2>
            </div>
            <p className="muted" style={{ margin: 0, maxWidth: "430px" }}>
              با جست‌وجو و فیلترهای حوزه تخصصی و سطح، میان هر ۳۱ دوره حرکت کنید.
            </p>
          </div>
          <CourseCatalog courses={courses} />
        </div>
      </section>

      <section className="section section--cream">
        <div className="container">
          <div className="grid grid--3 grid--loose">
            <Mode icon="video" title="ویدیوی پیش‌ضبط‌شده" text="شروع فوری، تماشای نامحدود و یادگیری با برنامه شخصی شما." href="#catalogue" cta="انتخاب از ۳۱ دوره" />
            <Mode icon="broadcast" title="کلاس آنلاین زنده" text="جلسه تعاملی از هر شهر ایران، بازخورد مدرس و تمرین هدایت‌شده." href="/online-cosmetic-formulation-courses" cta="مشاهدهٔ دوره‌های آنلاین" />
            <Mode icon="flask" title="کارگاه حضوری" text="ساخت محصول در کارگاه، کار با تجهیزات و اصلاح فرمول کنار مدرس." href="/in-person-cosmetic-formulation-workshops" cta="مشاهده آموزش حضوری" />
          </div>
        </div>
      </section>
      <style>{`
        .courses-stats { display: flex; gap: 10px; flex-wrap: wrap; margin-top: 28px }
        .courses-stats span { background: rgba(242,239,228,.06); border: 1px solid var(--inverse-border); border-radius: var(--radius-xs); padding: 9px 14px; font-size: .9rem; color: var(--inverse-muted) }
        .courses-stats strong { color: var(--saffron-300); margin-inline-end: 4px; font-weight: 800 }
        .courses-intro { display: flex; justify-content: space-between; gap: 24px; align-items: end; margin-bottom: 28px }
        @media (max-width: 780px) { .courses-intro { display: block } .courses-intro p { margin-top: 10px } }
      `}</style>
    </main>
  );
}

function Mode({ icon, title, text, href, cta }: { icon: "video" | "broadcast" | "flask"; title: string; text: string; href: string; cta: string }) {
  return (
    <div className="feature-card" style={{ padding: "28px 26px 26px" }}>
      <span className="feature-icon" aria-hidden="true">
        <Icon name={icon} size={22} />
      </span>
      <h2 style={{ fontSize: "1.12rem", marginTop: 2 }}>{title}</h2>
      <p>{text}</p>
      <Link href={href} className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start", marginTop: 14 }}>{cta}</Link>
    </div>
  );
}
