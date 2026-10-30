import Link from "next/link";
import { lireCours, urlSlugCours } from "@/lib/catalog";
import { num } from "@/lib/store";
import CourseCatalog from "@/components/CourseCatalog";
import CourseTrainer from "@/components/CourseTrainer";
import Icon from "@/components/Icon";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL, descriptionSeo } from "@/lib/seo";
import { visuelCours } from "@/lib/cours-images";

export const dynamic = "force-dynamic";

export const metadata = {
  ...alternates("/video-cosmetic-formulation-courses"),
  title: "دوره‌های ویدیویی فرمولاسیون آرایشی و بهداشتی | کاسمتیک‌پرو",
  description:
    "۳۱ دورهٔ ویدیویی فرمولاسیون آرایشی و بهداشتی در شش قطب: پیش‌فرمولاسیون، گالنیک، پوست، مو، صابون و ارزیابی. برنامه، سطح و قیمت هر دوره را ببینید.",
  openGraph: {
    locale: "fa_IR",
    siteName: "کاسمتیک‌پرو",
    title: "۳۱ دورهٔ ویدیویی فرمولاسیون آرایشی و بهداشتی",
    description:
      "از پیش‌فرمولاسیون و مواد اولیه تا امولسیون، محصولات پوست و مو، صابون‌سازی و کنترل کیفیت — ۳۱ دوره با برنامهٔ مشخص.",
    type: "website",
    images: [
      {
        url: "/images/courses/pre-formulation-and-product-design.webp",
        width: 1200,
        height: 800,
        alt: "میز کار آزمایشگاه فرمولاسیون آرایشی و بهداشتی",
      },
    ],
  },
};

/** Questions posées le plus souvent avant l'achat d'une formation vidéo. */
const FAQ = [
  {
    q: "دوره‌های ویدیویی با دوره‌های آنلاین و کارگاه حضوری چه تفاوتی دارند؟",
    a: "این ۳۱ دوره از پیش ضبط شده‌اند: بی‌درنگ پس از خرید باز می‌شوند و با سرعت خودتان تماشا می‌شوند. دوره‌های آنلاین زنده‌اند و در ساعت مشخص با مدرس برگزار می‌شوند؛ کارگاه حضوری هم ساخت محصول با تجهیزات و اصلاح فرمول کنار مدرس است. محتوای علمی هر سه قالب هم‌راستاست، اما شیوهٔ تحویل و میزان تعامل تفاوت دارد.",
  },
  {
    q: "برای شروع باید دانش شیمی داشته باشم؟",
    a: "هر دوره سطح خودش را اعلام می‌کند. دوره‌های سطح «مبتدی» از واژگان پایه و محاسبات ساده آغاز می‌شوند؛ دوره‌های «پیشرفته» فرض می‌کنند با امولسیون‌سازی، pH و ثبت آزمون آشنا هستید. اگر تازه شروع کرده‌اید، ترتیب پیشنهادی این است: پیش‌فرمولاسیون، امولسیون، سپس قطب تخصصی مورد نظرتان.",
  },
  {
    q: "آیا در دوره‌ها فرمول واقعی ساخته می‌شود؟",
    a: "بله. هر دوره بر پایهٔ یک یا چند فرمول مرجع پیش می‌رود و در طول جلسات، درصدها، ترتیب افزودن فازها، محدودهٔ pH و آزمون‌های پذیرش بررسی می‌شود. متن فرمول‌ها و برگه‌های محاسبه در اختیار شماست تا در آزمایشگاه خودتان تکرار کنید.",
  },
  {
    q: "دسترسی به دوره محدود به زمان است؟",
    a: "خیر. پس از خرید، دوره در بخش «دوره‌های من» در حساب کاربری‌تان باقی می‌ماند و در هر زمان قابل تماشاست. اصلاح‌ها و به‌روزرسانی‌های همان دوره هم بدون هزینهٔ اضافه در دسترس قرار می‌گیرد.",
  },
  {
    q: "اگر دورهٔ مناسبم را پیدا نکردم چه؟",
    a: "کاتالوگ بر پایهٔ قطب آموزشی و سطح فیلتر می‌شود و جست‌وجو در عنوان، سرفصل و نام مواد اولیه (INCI) کار می‌کند. اگر باز هم مطمئن نبودید، از صفحهٔ تماس بپرسید؛ پاسخ بر اساس تجربهٔ کاری خودتان داده می‌شود.",
  },
];

export default function VideoCoursesPage() {
  const courses = lireCours();
  const heures = courses.reduce((total, course) => total + course.dureeHeures, 0);

  // Les six pôles, avec leur volume réel — construit à partir du catalogue.
  const poles = Array.from(
    courses.reduce((carte, course) => {
      const actuel = carte.get(course.pole) ?? { nombre: 0, heures: 0 };
      carte.set(course.pole, { nombre: actuel.nombre + 1, heures: actuel.heures + course.dureeHeures });
      return carte;
    }, new Map<string, { nombre: number; heures: number }>()),
  );

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    name: "دوره‌های ویدیویی فرمولاسیون آرایشی و بهداشتی",
    description: metadata.description,
    url: new URL("/video-cosmetic-formulation-courses", SITE_URL).toString(),
    inLanguage: "fa-IR",
    mainEntity: {
      "@type": "ItemList",
      numberOfItems: courses.length,
      itemListElement: courses.map((c, i) => {
        const visuel = visuelCours(urlSlugCours(c));
        return {
          "@type": "ListItem",
          position: i + 1,
          item: {
            "@type": "Course",
            name: c.titre,
            url: new URL(`/video-cosmetic-formulation-courses/${urlSlugCours(c)}`, SITE_URL).toString(),
            description: descriptionSeo(c.description || c.resume),
            ...(visuel ? { image: new URL(visuel.src, SITE_URL).toString() } : {}),
            provider: { "@type": "Organization", name: "کاسمتیک‌پرو", url: SITE_URL },
          },
        };
      }),
    },
  };

  const jsonLdFaq = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: FAQ.map((f) => ({
      "@type": "Question",
      name: f.q,
      acceptedAnswer: { "@type": "Answer", text: f.a },
    })),
  };

  return (
    <main>
      <JsonLd data={jsonLd} />
      <JsonLd data={jsonLdFaq} />

      {/* ---------------------------------------------------------------- */}
      {/* Bandeau d'ouverture                                               */}
      {/* ---------------------------------------------------------------- */}
      <section className="hero hero--plain vc-hero">
        <div className="container vc-hero__inner">
          <div className="vc-hero__texte">
            <p className="eyebrow">آموزش ویدیویی پیش‌ضبط‌شده</p>
            <h1>۳۱ دورهٔ حرفه‌ای فرمولاسیون آرایشی و بهداشتی</h1>
            <p className="hero__lede">
              یک کاتالوگ واحد، شش قطب آموزشی و یک مسیر روشن: از بریف فنی و انتخاب مواد اولیه تا
              ساخت امولسیون، محصولات پوست و مو، صابون و ارزیابی عملکرد. هر دوره یک مسئلهٔ واقعی
              فرمولاسیون را باز می‌کند و با محاسبه، اجرا و سنجش به پاسخ می‌رسد.
            </p>
            <div className="hero-actions" style={{ marginTop: "26px" }}>
              <a href="#catalogue" className="btn btn--gold btn--lg">مشاهدهٔ کاتالوگ ۳۱ دوره</a>
              <Link href="/online-cosmetic-formulation-courses" className="btn--outline-light">
                دوره‌های آنلاین زنده
              </Link>
              <Link href="/in-person-cosmetic-formulation-workshops" className="btn--outline-light">
                کارگاه حضوری
              </Link>
            </div>
          </div>

          <dl className="vc-stats" aria-label="آمار کاتالوگ">
            <div>
              <dt>دورهٔ تخصصی</dt>
              <dd>{num(courses.length)}</dd>
            </div>
            <div>
              <dt>قطب آموزشی</dt>
              <dd>{num(poles.length)}</dd>
            </div>
            <div>
              <dt>ساعت آموزش</dt>
              <dd>{num(heures)}</dd>
            </div>
            <div>
              <dt>دسترسی</dt>
              <dd>دائمی</dd>
            </div>
          </dl>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Ce que change une formation construite autour d'un problème réel  */}
      {/* ---------------------------------------------------------------- */}
      <section className="section section--tight" aria-labelledby="vc-pourquoi">
        <div className="container">
          <header className="vc-entete">
            <p className="eyebrow">روش این کاتالوگ</p>
            <h2 id="vc-pourquoi">هر دوره از یک تصمیم فنی شروع می‌شود، نه از یک فهرست مادهٔ اولیه</h2>
            <p>
              فرمولاسیون پیش از آن‌که ساخت باشد، مجموعه‌ای از تصمیم‌هاست: کدام سامانهٔ امولسیونی،
              کدام نسبت فازها، کدام نگه‌دارنده در آن pH، و کدام آزمون ثابت می‌کند تصمیم درست بوده
              است. ساختار هر ۳۱ دوره بر همین منطق بنا شده است.
            </p>
          </header>

          <div className="vc-atouts">
            <article>
              <span className="vc-atouts__icone"><Icon name="flask" size={20} /></span>
              <h3>از بریف فنی تا فرمول قابل اجرا</h3>
              <p>
                هر دوره با یک بریف مشخص آغاز می‌شود و به برگهٔ فرمول، جدول درصدها، محدودهٔ pH و
                فهرست آزمون‌های پذیرش می‌رسد — همان چیزی که در آزمایشگاه به آن نیاز دارید.
              </p>
            </article>
            <article>
              <span className="vc-atouts__icone"><Icon name="droplets" size={20} /></span>
              <h3>سازگاری مواد، پیش از توزین</h3>
              <p>
                ناسازگاری فازها، بار یونی، حلالیت مواد فعال و اثر کلاتورها بررسی می‌شود تا خطای
                گران‌قیمت در مرحلهٔ ساخت تکرار نشود.
              </p>
            </article>
            <article>
              <span className="vc-atouts__icone"><Icon name="shield-check" size={20} /></span>
              <h3>سنجش به‌جای حدس</h3>
              <p>
                ویسکوزیته، pH، پایداری تسریع‌شده و ارزیابی کارایی، بخشی از خود دوره است؛ نتیجه با
                عدد و روش سنجیده می‌شود، نه با حس شخصی.
              </p>
            </article>
            <article>
              <span className="vc-atouts__icone"><Icon name="infinity" size={20} /></span>
              <h3>دسترسی دائمی و به‌روزرسانی</h3>
              <p>
                دوره در حساب کاربری شما می‌ماند و اصلاح‌ها و به‌روزرسانی‌های همان دوره بدون هزینهٔ
                اضافه در دسترس قرار می‌گیرد.
              </p>
            </article>
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* À qui s'adressent ces formations                                  */}
      {/* ---------------------------------------------------------------- */}
      <section className="section section--cream" aria-labelledby="vc-public">
        <div className="container">
          <header className="vc-entete">
            <p className="eyebrow">مخاطب دوره‌ها</p>
            <h2 id="vc-public">این کاتالوگ برای چه کسی نوشته شده است</h2>
          </header>
          <div className="vc-public">
            <article>
              <h3>فرمولاتور تازه‌کار</h3>
              <p>
                کسی که شیمی خوانده یا در آزمایشگاه کار کرده، اما هنوز یک فرمول کامل را از صفر تا
                آزمون پایداری پیش نبرده است. مسیر پیشنهادی: پیش‌فرمولاسیون، امولسیون، سپس قطب
                تخصصی.
              </p>
            </article>
            <article>
              <h3>کارشناس کنترل کیفیت و تولید</h3>
              <p>
                کسی که فرمول را اجرا می‌کند و باید بداند انحراف ویسکوزیته، تغییر pH یا جدایش فاز از
                کجا آمده است؛ دوره‌های ارزیابی و پایداری پاسخ همین پرسش‌هاست.
              </p>
            </article>
            <article>
              <h3>صاحب برند و توسعهٔ محصول</h3>
              <p>
                کسی که می‌خواهد ادعای محصول را با فرمول و آزمون پشتیبانی کند؛ انتخاب مواد مؤثر،
                نگه‌دارنده و روش ارزیابی، پیش از سفارش تولید تعیین می‌شود.
              </p>
            </article>
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Les six pôles                                                     */}
      {/* ---------------------------------------------------------------- */}
      <section className="section" aria-labelledby="vc-poles">
        <div className="container">
          <header className="vc-entete vc-entete--double">
            <div>
              <p className="eyebrow">ساختار کاتالوگ</p>
              <h2 id="vc-poles">شش قطب، یک زنجیرهٔ کامل</h2>
            </div>
            <p>
              ترتیب قطب‌ها تصادفی نیست: ابتدا پایه‌های فنی، سپس سامانه‌های گالنیک، بعد کاربرد
              پوستی و مویی، و در پایان صابون و ارزیابی. می‌توانید از هر نقطه شروع کنید، اما مسیر
              پیشنهادی همین ترتیب است.
            </p>
          </header>

          <ol className="vc-poles">
            {poles.map(([nom, stat], i) => (
              <li key={nom}>
                <span className="vc-poles__num" aria-hidden="true">{num(i + 1)}</span>
                <div>
                  <h3>{nom.replace(/^قطب [۰-۹0-9]+ — /, "")}</h3>
                  <p className="vc-poles__meta">
                    {num(stat.nombre)} دوره · {num(stat.heures)} ساعت آموزش
                  </p>
                </div>
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Déroulé d'une formation                                           */}
      {/* ---------------------------------------------------------------- */}
      <section className="section section--tight" aria-labelledby="vc-deroule">
        <div className="container">
          <header className="vc-entete">
            <p className="eyebrow">ساختار هر دوره</p>
            <h2 id="vc-deroule">یک دوره چگونه پیش می‌رود</h2>
          </header>
          <ol className="vc-etapes">
            <li>
              <span className="vc-etapes__num" aria-hidden="true">{num(1)}</span>
              <h3>بریف و محدودهٔ محصول</h3>
              <p>هدف محصول، نوع پوست یا مو، محدودهٔ pH و بازار هدف مشخص می‌شود.</p>
            </li>
            <li>
              <span className="vc-etapes__num" aria-hidden="true">{num(2)}</span>
              <h3>انتخاب مواد و سامانه</h3>
              <p>امولسیفایر، روغن‌ها، غلظت‌دهنده، نگه‌دارنده و مواد مؤثر با دلیل انتخاب می‌شوند.</p>
            </li>
            <li>
              <span className="vc-etapes__num" aria-hidden="true">{num(3)}</span>
              <h3>محاسبه و ساخت</h3>
              <p>درصدها، ترتیب فازها، دمای فازها و روش اختلاط گام‌به‌گام اجرا می‌شود.</p>
            </li>
            <li>
              <span className="vc-etapes__num" aria-hidden="true">{num(4)}</span>
              <h3>ارزیابی و مستندسازی</h3>
              <p>pH، ویسکوزیته، پایداری و کارایی سنجیده و در برگهٔ آزمون ثبت می‌شود.</p>
            </li>
          </ol>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Catalogue                                                         */}
      {/* ---------------------------------------------------------------- */}
      <section id="catalogue" className="section section--cream" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <header className="vc-entete vc-entete--double">
            <div>
              <p className="eyebrow">کاتالوگ رسمی</p>
              <h2 id="vc-catalogue">۳۱ دوره، با برنامه، سطح و قیمت مشخص</h2>
            </div>
            <p>
              با جست‌وجو در عنوان، سرفصل و نام مواد اولیه (INCI) یا با فیلتر قطب و سطح، دورهٔ
              مناسب خود را پیدا کنید. هر کارت به صفحهٔ کامل دوره می‌رود.
            </p>
          </header>
          <CourseCatalog courses={courses} />
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Trois formats                                                     */}
      {/* ---------------------------------------------------------------- */}
      <section className="section" aria-labelledby="vc-formats">
        <div className="container">
          <header className="vc-entete">
            <p className="eyebrow">قالب‌های آموزش</p>
            <h2 id="vc-formats">سه راه برای یادگیری، یک محتوای هم‌راستا</h2>
            <p>
              انتخاب قالب به زمان، محل و میزان تعاملی که می‌خواهید بستگی دارد؛ سطح علمی و
              استانداردهای مورد اشاره در هر سه یکی است.
            </p>
          </header>
          <div className="vc-formats">
            <article className="vc-format vc-format--actif">
              <span className="vc-format__icone"><Icon name="video" size={20} /></span>
              <h3>ویدیوی پیش‌ضبط‌شده</h3>
              <p>شروع فوری، تماشای نامحدود و پیشرفت با سرعت خودتان — همین صفحه.</p>
              <a href="#catalogue" className="vc-format__lien">انتخاب از ۳۱ دوره</a>
            </article>
            <article className="vc-format">
              <span className="vc-format__icone"><Icon name="broadcast" size={20} /></span>
              <h3>کلاس آنلاین زنده</h3>
              <p>جلسهٔ تعاملی از هر شهر ایران، پرسش و پاسخ مستقیم با مدرس.</p>
              <Link href="/online-cosmetic-formulation-courses" className="vc-format__lien">
                مشاهدهٔ دوره‌های آنلاین
              </Link>
            </article>
            <article className="vc-format">
              <span className="vc-format__icone"><Icon name="flask" size={20} /></span>
              <h3>کارگاه حضوری</h3>
              <p>ساخت محصول با تجهیزات، اصلاح فرمول کنار مدرس و کار گروهی.</p>
              <Link href="/in-person-cosmetic-formulation-workshops" className="vc-format__lien">
                مشاهدهٔ آموزش حضوری
              </Link>
            </article>
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* FAQ                                                               */}
      {/* ---------------------------------------------------------------- */}
      <section className="section section--cream" aria-labelledby="vc-faq">
        <div className="container vc-faq-wrap">
          <header className="vc-entete">
            <p className="eyebrow">پیش از خرید</p>
            <h2 id="vc-faq">پرسش‌های پرتکرار</h2>
          </header>
          <div className="vc-faq">
            {FAQ.map((f) => (
              <details key={f.q} className="vc-faq__item">
                <summary>{f.q}</summary>
                <p>{f.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Formateur                                                         */}
      {/* ---------------------------------------------------------------- */}
      <section id="formateur" className="section" style={{ scrollMarginTop: 90 }} aria-labelledby="vc-formateur">
        <div className="container">
          <header className="vc-entete" style={{ marginBlockEnd: 22 }}>
            <p className="eyebrow">مدرس</p>
            <h2 id="vc-formateur">چه کسی این دوره‌ها را تدریس می‌کند</h2>
          </header>
          <CourseTrainer />
        </div>
      </section>

      <style>{`
        .vc-hero__inner {
          display: grid;
          grid-template-columns: minmax(0, 1.55fr) minmax(0, 1fr);
          gap: clamp(28px, 5vw, 64px);
          align-items: end;
          padding-block: clamp(48px, 6vw, 76px);
        }
        .vc-hero__texte h1 { max-inline-size: 20ch; }

        .vc-stats {
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 10px;
          margin: 0;
        }
        .vc-stats > div {
          background: rgba(242, 239, 228, 0.06);
          border: 1px solid var(--inverse-border);
          border-radius: var(--radius-s);
          padding: 14px 16px;
        }
        .vc-stats dt {
          font-size: 0.72rem;
          color: var(--inverse-muted);
          letter-spacing: 0.02em;
        }
        .vc-stats dd {
          margin: 4px 0 0;
          font-size: clamp(1.3rem, 1.1rem + 0.9vw, 1.7rem);
          font-weight: 800;
          color: var(--inverse-fg-strong);
        }

        .vc-entete { max-inline-size: 74ch; margin-block-end: clamp(24px, 3vw, 36px); }
        .vc-entete h2 { margin-block: 6px 12px; }
        .vc-entete p { margin: 0; color: var(--text-muted); line-height: 2; font-size: 1rem; }
        .vc-entete--double {
          max-inline-size: none;
          display: grid;
          grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr);
          gap: 28px;
          align-items: end;
        }
        .vc-entete--double h2 { margin-block-end: 0; }

        .vc-atouts {
          display: grid;
          grid-template-columns: repeat(4, minmax(0, 1fr));
          gap: 16px;
        }
        .vc-atouts article {
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          padding: 22px 22px 24px;
        }
        .vc-atouts__icone {
          display: inline-grid;
          place-items: center;
          inline-size: 40px;
          block-size: 40px;
          border-radius: 50%;
          background: var(--forest-50);
          color: var(--forest-700);
          margin-block-end: 12px;
        }
        .vc-atouts h3 { font-size: 1rem; line-height: 1.7; margin: 0 0 8px; }
        .vc-atouts p { margin: 0; font-size: 0.9rem; line-height: 1.95; color: var(--text-muted); }

        .vc-public {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 16px;
        }
        .vc-public article {
          background: var(--paper);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          padding: 22px 24px 24px;
        }
        .vc-public h3 { margin: 0 0 8px; font-size: 1.02rem; }
        .vc-public p { margin: 0; font-size: 0.9rem; line-height: 1.95; color: var(--text-muted); }

        .vc-poles {
          list-style: none;
          margin: 0;
          padding: 0;
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 12px;
        }
        .vc-poles li {
          display: flex;
          gap: 14px;
          align-items: flex-start;
          padding: 18px 20px;
          border: 1px solid var(--border);
          border-radius: var(--radius);
          background: var(--surface);
        }
        .vc-poles__num {
          font-size: 0.8rem;
          font-weight: 800;
          color: var(--accent-text);
          background: var(--cream);
          border-radius: 50%;
          inline-size: 28px;
          block-size: 28px;
          display: grid;
          place-items: center;
          flex: none;
          margin-block-start: 2px;
        }
        .vc-poles h3 { margin: 0 0 4px; font-size: 0.98rem; line-height: 1.7; }
        .vc-poles__meta { margin: 0; font-size: 0.8rem; color: var(--text-muted); }

        .vc-etapes {
          counter-reset: etape;
          list-style: none;
          margin: 0;
          padding: 0;
          display: grid;
          grid-template-columns: repeat(4, minmax(0, 1fr));
          gap: 16px;
        }
        .vc-etapes li {
          position: relative;
          padding-block-start: 26px;
          border-block-start: 2px solid var(--border);
        }
        .vc-etapes__num {
          position: absolute;
          inset-block-start: -2px;
          inset-inline-start: 0;
          transform: translateY(-50%);
          background: var(--accent-text);
          color: #fff;
          font-size: 0.72rem;
          font-weight: 800;
          inline-size: 24px;
          block-size: 24px;
          border-radius: 50%;
          display: grid;
          place-items: center;
        }
        .vc-etapes h3 { font-size: 0.98rem; margin: 0 0 6px; }
        .vc-etapes p { margin: 0; font-size: 0.88rem; line-height: 1.9; color: var(--text-muted); }

        .vc-formats {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 16px;
        }
        .vc-format {
          display: flex;
          flex-direction: column;
          gap: 8px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          padding: 22px 24px 24px;
        }
        .vc-format--actif { border-color: var(--forest-300); background: var(--forest-50); }
        .vc-format__icone { color: var(--forest-700); }
        .vc-format h3 { margin: 0; font-size: 1rem; }
        .vc-format p { margin: 0; font-size: 0.9rem; line-height: 1.95; color: var(--text-muted); }
        .vc-format__lien {
          margin-block-start: auto;
          padding-block-start: 10px;
          font-size: 0.82rem;
          font-weight: 700;
          color: var(--link);
        }
        .vc-format__lien:hover { color: var(--link-hover); }

        .vc-faq-wrap { max-inline-size: 900px; }
        .vc-faq { display: grid; gap: 10px; }
        .vc-faq__item {
          background: var(--paper);
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          padding: 4px 18px;
        }
        .vc-faq__item summary {
          cursor: pointer;
          padding-block: 14px;
          font-weight: 700;
          line-height: 1.8;
          list-style: none;
          display: flex;
          justify-content: space-between;
          gap: 12px;
          align-items: center;
        }
        .vc-faq__item summary::-webkit-details-marker { display: none; }
        .vc-faq__item summary::after {
          content: "+";
          font-size: 1.15rem;
          color: var(--accent-text);
          flex: none;
        }
        .vc-faq__item[open] summary::after { content: "−"; }
        .vc-faq__item p {
          margin: 0;
          padding-block-end: 16px;
          font-size: 0.92rem;
          line-height: 2;
          color: var(--text-muted);
        }

        @media (max-width: 1024px) {
          .vc-hero__inner { grid-template-columns: 1fr; align-items: start; }
          .vc-atouts { grid-template-columns: repeat(2, minmax(0, 1fr)); }
          .vc-poles { grid-template-columns: repeat(2, minmax(0, 1fr)); }
          .vc-etapes { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        }
        @media (max-width: 780px) {
          .vc-entete--double { grid-template-columns: 1fr; gap: 12px; }
          .vc-public,
          .vc-formats { grid-template-columns: 1fr; }
        }
        @media (max-width: 560px) {
          .vc-atouts,
          .vc-poles,
          .vc-etapes { grid-template-columns: 1fr; }
        }
      `}</style>
    </main>
  );
}
