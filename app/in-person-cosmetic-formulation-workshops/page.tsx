import type { Metadata } from "next";
import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import Icon from "@/components/Icon";
import TrainerPortrait from "@/components/TrainerPortrait";
import { alternates, SITE_URL } from "@/lib/seo";
import { ATELIERS } from "@/lib/ateliers";

/**
 * Page « ateliers présentiels de formulation cosmétique » (version persane).
 *
 * URL publique retenue — anglais, minuscules, mots séparés par des tirets,
 * sans accent : `/in-person-cosmetic-formulation-workshops`.
 * L'ancienne adresse `/in-person` est redirigée définitivement (308) dans
 * `next.config.ts`.
 *
 * Choix rédactionnels demandés :
 *   • les thèmes sont annoncés comme **définis à l'avance** (plus de mention
 *     « liste indicative » ni de rubrique « sujets / suggestions ») ;
 *   • durée, calendrier et organisation sont annoncés après validation du
 *     programme définitif ;
 *   • lieu : bureau principal à Téhéran, quartier Koy-e Nasr (Gisha) ;
 *   • tarifs accessibles et aussi économiques que possible ;
 *   • public concerné (sans « potentiels »), formations collectives,
 *     présentation du formateur.
 */

const CHEMIN = "/in-person-cosmetic-formulation-workshops";

export const metadata: Metadata = {
  ...alternates(CHEMIN),
  title: "کارگاه حضوری فرمولاسیون آرایشی و بهداشتی | کاسمتیک‌پرو",
  description:
    "کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی در تهران با سیزده محور تخصصی؛ آموزش عملی آزمایشگاهی، مکان، شهریه و شرایط ثبت‌نام.",
  openGraph: {
    type: "website",
    locale: "fa_IR",
    url: CHEMIN,
    siteName: "کاسمتیک‌پرو",
    title: "کارگاه حضوری فرمولاسیون آرایشی و بهداشتی | کاسمتیک‌پرو",
    description:
      "کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی در تهران؛ محورهای تخصصی، آموزش عملی در آزمایشگاه، مکان و شرایط ثبت‌نام.",
    images: [
      {
        url: "/images/trainer/dr-aria-moradkhani-og.jpg",
        width: 1200,
        height: 628,
        alt: "دکتر آریا مرادخانی، مدرس کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "کارگاه حضوری فرمولاسیون آرایشی و بهداشتی | کاسمتیک‌پرو",
    description: "سیزده محور تخصصی در کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی؛ تهران، کوی نصر (گیشا).",
    images: ["/images/trainer/dr-aria-moradkhani-og.jpg"],
  },
};

/* -------------------------------------------------------------------------- */
/* Les ateliers : thèmes arrêtés à l'avance                                    */
/* -------------------------------------------------------------------------- */



/* -------------------------------------------------------------------------- */
/* Contenus annexes                                                            */
/* -------------------------------------------------------------------------- */

const POURQUOI = [
  {
    icone: "flask" as const,
    titre: "تمرین در آزمایشگاه",
    texte:
      "هر کارگاه با ساخت یک نمونه واقعی پیش می‌رود؛ شرکت‌کننده فقط تماشا نمی‌کند، بلکه فازها را می‌سازد، pH و ویسکوزیته را می‌سنجد و نتیجه را ثبت می‌کند.",
  },
  {
    icone: "message-circle" as const,
    titre: "بازخورد مستقیم مدرس",
    texte:
      "فرمول در همان جلسه خوانده و اصلاح می‌شود؛ پرسش‌ها درباره انتخاب مواد، نسبت‌ها و خطاهای رایج در همان لحظه پاسخ می‌گیرند.",
  },
  {
    icone: "circle-play" as const,
    titre: "عیب‌یابی به‌جای حفظ‌کردن",
    texte:
      "به‌جای فهرست‌های آماده، منطق تصمیم‌گیری آموزش داده می‌شود: چرا یک امولسیون می‌شکند، چرا ویسکوزیته افت می‌کند و کدام تغییر آن را اصلاح می‌کند.",
  },
  {
    icone: "file-text" as const,
    titre: "مستندسازی حرفه‌ای",
    texte:
      "هر شرکت‌کننده با برگه فرمول، معیارهای پذیرش و ثبت نتایج کار می‌کند؛ همان روشی که در واحد تحقیق و توسعه و کنترل کیفیت انتظار می‌رود.",
  },
];

const PROFILS = [
  "داروسازان و متخصصان حوزه سلامت که می‌خواهند دانش فرمولاسیون آرایشی و بهداشتی خود را عمیق‌تر کنند.",
  "دانشجویان داروسازی، شیمی، زیست‌شناسی، علوم آرایشی (کاسمتولوژی) و رشته‌های علمی مرتبط.",
  "کارشناسان و متخصصان صنایع دارویی، آرایشی و بهداشتی.",
  "مدیران و همکاران واحدهای تحقیق و توسعه (R&D).",
  "مسئولان و کارشناسان کنترل کیفیت و تضمین کیفیت.",
  "کارآفرینانی که می‌خواهند برند آرایشی یا محصولات بهداشتی خود را راه‌اندازی کنند.",
  "افرادی که قصد دارند کسب‌وکاری در حوزه زیبایی راه بیندازند و محصول خود را تولید کنند.",
  "بنیان‌گذاران برندهای مستقل و صاحبان ایده در حوزه آرایشی و بهداشتی.",
  "هر کسی که به دنبال مهارت علمی و عملی در فرمولاسیون محصولات آرایشی و بهداشتی است.",
];

const GROUPES = [
  "برگزاری جلسه‌های آموزشی برای تیم‌های حرفه‌ای.",
  "طراحی کارگاه متناسب با نیاز فنی یک شرکت.",
  "آموزش کارکنان واحدهای تحقیق و توسعه، فرمولاسیون و کنترل کیفیت.",
  "برگزاری دوره برای گروه‌های دانشجویی یا گروه‌های حرفه‌ای.",
  "بررسی درخواست آموزش اختصاصی برای شرکت‌ها و سازمان‌ها.",
];

const ETAPES = [
  {
    titre: "انتخاب موضوع",
    texte: "محور کارگاه را از میان سیزده موضوع اعلام‌شده انتخاب کنید و سطح تجربه خود را در نظر بگیرید.",
  },
  {
    titre: "بررسی برنامه و شرایط",
    texte: "مدت، زمان‌بندی، ظرفیت، پیش‌نیاز و شهریه هر کارگاه پیش از باز شدن ثبت‌نام اعلام می‌شود.",
  },
  {
    titre: "ارسال درخواست",
    texte: "از صفحه تماس، موضوع، شهر و تعداد نفرات (در صورت درخواست گروهی) را برای ما بفرستید.",
  },
  {
    titre: "تأیید و ثبت‌نام",
    texte: "پس از دریافت شرایط کامل، ثبت‌نام نهایی و راهنمای حضور در کارگاه ارسال می‌شود.",
  },
];

const FAQ = [
  {
    q: "برای شرکت در کارگاه به تجربه قبلی نیاز دارم؟",
    a: "سطح هر کارگاه به موضوع آن بستگی دارد. کارگاه‌های پایه برای افراد تازه‌کار طراحی شده‌اند و کارگاه‌های تخصصی‌تر آشنایی مقدماتی با شیمی و محاسبات درصدی را پیش‌فرض می‌گیرند. پیش‌نیاز دقیق هر کارگاه همراه برنامه نهایی اعلام می‌شود.",
  },
  {
    q: "مدت و تقویم برگزاری کارگاه‌ها چه زمانی اعلام می‌شود؟",
    a: "موضوع کارگاه‌ها از پیش تعیین شده است، اما مدت دقیق، تقویم برگزاری و سازماندهی جلسات پس از تأیید برنامه نهایی اعلام می‌شود. برنامه کامل پیش از باز شدن ثبت‌نام در همین صفحه منتشر خواهد شد.",
  },
  {
    q: "کارگاه‌ها کجا برگزار می‌شوند؟",
    a: "دفتر مرکزی ما در تهران، در محله کوی نصر — که با نام گیشا نیز شناخته می‌شود — قرار دارد. نشانی دقیق و مسیر دسترسی برای هر کارگاه همراه برنامه همان کارگاه اعلام می‌شود.",
  },
  {
    q: "شهریه کارگاه‌ها چگونه تعیین می‌شود؟",
    a: "تعرفه‌ها با هدف دسترس‌پذیری تعیین می‌شوند؛ تلاش ما این است که هزینه شرکت تا حد امکان مقرون‌به‌صرفه و اقتصادی باشد، بدون آنکه کیفیت آموزشی، مواد اولیه یا زمان کار عملی کاهش یابد. مبلغ نهایی هر کارگاه همراه با برنامه آن اعلام می‌شود.",
  },
  {
    q: "آیا می‌توان کارگاه را برای یک گروه یا سازمان برگزار کرد؟",
    a: "بله. برای تیم‌ها، شرکت‌ها، آزمایشگاه‌ها، سازمان‌ها و گروه‌های دانشجویی امکان بررسی درخواست آموزش گروهی وجود دارد. موضوع، تعداد نفرات، شهر و بازه زمانی پیشنهادی را از صفحه تماس برای ما بفرستید.",
  },
  {
    q: "آیا می‌توانم در چند کارگاه شرکت کنم؟",
    a: "بله. هر کارگاه مستقل است و می‌توانید ترکیبی از آن‌ها را بر اساس هدف حرفه‌ای خود انتخاب کنید؛ مثلاً زنجیره‌ای از مبانی امولسیون تا پایداری و کنترل کیفیت. برای انتخاب ترتیب مناسب، می‌توانید پیش از ثبت‌نام با ما مشورت کنید.",
  },
];

/* -------------------------------------------------------------------------- */
/* Données structurées                                                        */
/* -------------------------------------------------------------------------- */

const ORGANISATION = { "@type": "Organization", name: "کاسمتیک‌پرو", url: SITE_URL };

const DONNEES_STRUCTUREES = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebPage",
      "@id": new URL(CHEMIN, SITE_URL).toString(),
      url: new URL(CHEMIN, SITE_URL).toString(),
      name: "کارگاه حضوری فرمولاسیون آرایشی و بهداشتی",
      description:
        "سیزده محور تخصصی در کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی در تهران؛ آموزش عملی آزمایشگاهی، شرایط ثبت‌نام، مخاطبان و آموزش گروهی.",
      inLanguage: "fa-IR",
      isPartOf: { "@type": "WebSite", name: "کاسمتیک‌پرو", url: SITE_URL },
      provider: ORGANISATION,
      primaryImageOfPage: {
        "@type": "ImageObject",
        url: new URL("/images/trainer/dr-aria-moradkhani-og.jpg", SITE_URL).toString(),
        width: 1200,
        height: 628,
      },
    },
    {
      "@type": "BreadcrumbList",
      itemListElement: [
        { "@type": "ListItem", position: 1, name: "خانه", item: new URL("/", SITE_URL).toString() },
        {
          "@type": "ListItem",
          position: 2,
          name: "کارگاه حضوری فرمولاسیون آرایشی و بهداشتی",
          item: new URL(CHEMIN, SITE_URL).toString(),
        },
      ],
    },
    {
      "@type": "Person",
      name: "دکتر آریا مرادخانی",
      jobTitle: "مدرس و مسئول آموزشی کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی",
      description:
        "داروساز و متخصص فرمولاسیون آرایشی و بهداشتی، دارای دکترای حرفه‌ای داروسازی (PharmD) از دانشگاه تهران.",
      image: new URL("/images/trainer/dr-aria-moradkhani.jpg", SITE_URL).toString(),
      alumniOf: { "@type": "CollegeOrUniversity", name: "دانشگاه تهران" },
      hasCredential: {
        "@type": "EducationalOccupationalCredential",
        credentialCategory: "degree",
        name: "دکترای حرفه‌ای داروسازی (PharmD)",
      },
      knowsAbout: [
        "فرمولاسیون آرایشی و بهداشتی",
        "امولسیون‌ها",
        "محصولات شوینده",
        "پایداری محصولات آرایشی",
        "کنترل کیفیت",
        "تحقیق و توسعه",
      ],
      worksFor: ORGANISATION,
    },
    {
      "@type": "ItemList",
      name: "موضوع‌های کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی",
      numberOfItems: ATELIERS.length,
      itemListElement: ATELIERS.map((atelier, index) => ({
        "@type": "ListItem",
        position: index + 1,
        item: {
          "@type": "Course",
          name: atelier.titre,
          description: atelier.resume,
          inLanguage: "fa-IR",
          courseMode: "onsite",
          provider: ORGANISATION,
          hasCourseInstance: {
            "@type": "CourseInstance",
            courseMode: "onsite",
            location: {
              "@type": "Place",
              name: "کاسمتیک‌پرو — دفتر مرکزی",
              address: {
                "@type": "PostalAddress",
                addressLocality: "تهران",
                addressRegion: "تهران",
                addressCountry: "IR",
              },
            },
          },
        },
      })),
    },
    {
      "@type": "FAQPage",
      mainEntity: FAQ.map((item) => ({
        "@type": "Question",
        name: item.q,
        acceptedAnswer: { "@type": "Answer", text: item.a },
      })),
    },
  ],
};

/* -------------------------------------------------------------------------- */
/* Page                                                                        */
/* -------------------------------------------------------------------------- */

export default function InPersonWorkshopsPage() {
  return (
    <main>
      <JsonLd data={DONNEES_STRUCTUREES} />

      {/* ---------------------------------------------------------------- */}
      {/* Héros                                                            */}
      {/* ---------------------------------------------------------------- */}
      <section className="hero hero--plain">
        <div className="container hero__inner">
          <div className="hero__titles">
            <p className="breadcrumbs" style={{ marginBlockEnd: 16, color: "var(--inverse-muted)" }}>
              <Link href="/" style={{ color: "var(--inverse-muted)" }}>
                خانه
              </Link>
              <span aria-hidden="true"> / </span>
              <span>کارگاه حضوری</span>
            </p>
            <p className="eyebrow">آموزش حضوری در آزمایشگاه</p>
            <h1>
              کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی
            </h1>
            <p className="hero__lede">
              سیزده کارگاه تخصصی برای کسانی که می‌خواهند فرمولاسیون را نه از روی متن، بلکه با ساخت نمونه،
              اندازه‌گیری و اصلاح فرمول یاد بگیرند. از کرم و امولسیون تا شامپو، ضدآفتاب، رنگ مو،
              محصولات بهداشتی بدن و کنترل کیفیت؛ هر کارگاه یک هدف روشن و یک خروجی قابل ارزیابی دارد.
            </p>
            <div className="hero-actions">
              <Link href="/contact" className="btn btn--gold btn--lg">
                درخواست برنامه و مشاوره ثبت‌نام
              </Link>
              <a href="#themes" className="btn--outline-light">
                مشاهده موضوع کارگاه‌ها
              </a>
            </div>
          </div>

          <aside className="ip-facts" aria-label="خلاصه اطلاعات کارگاه‌ها">
            <span
              className="feature-icon"
              style={{
                background: "rgba(242,239,228,.1)",
                borderColor: "var(--inverse-border)",
                color: "var(--saffron-300)",
              }}
              aria-hidden="true"
            >
              <Icon name="flask" size={22} />
            </span>
            <h2>کارگاه در یک نگاه</h2>
            <dl>
              <dt>مکان</dt>
              <dd>تهران، کوی نصر (گیشا)</dd>
              <dt>زمان‌بندی</dt>
              <dd>پس از تأیید برنامه نهایی</dd>
              <dt>سطح</dt>
              <dd>از مبانی تا تخصصی</dd>
              <dt>شهریه</dt>
              <dd>مقرون‌به‌صرفه و در حد امکان اقتصادی</dd>
            </dl>
            <p className="ip-facts__note">
              موضوع کارگاه‌ها از پیش تعیین شده است؛ مدت، تقویم و جزئیات اجرایی هر نوبت پیش از باز شدن
              ثبت‌نام اعلام می‌شود.
            </p>
          </aside>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Bande de chiffres                                                */}
      {/* ---------------------------------------------------------------- */}
      <section className="strip">
        <div className="container strip__grid">
          <div className="strip__cell">
            <strong>۱۳ کارگاه تخصصی</strong>
            <span>از امولسیون تا کنترل کیفیت</span>
          </div>
          <div className="strip__cell">
            <strong>آموزش عملی</strong>
            <span>ساخت نمونه، اندازه‌گیری و اصلاح فرمول</span>
          </div>
          <div className="strip__cell">
            <strong>تهران، کوی نصر (گیشا)</strong>
            <span>دفتر مرکزی برگزاری کارگاه‌ها</span>
          </div>
          <div className="strip__cell">
            <strong>گروه‌های محدود</strong>
            <span>ظرفیت هر نوبت پیش از ثبت‌نام اعلام می‌شود</span>
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Navigation interne                                              */}
      {/* ---------------------------------------------------------------- */}
      <nav className="ip-anchors" aria-label="فهرست بخش‌های صفحه">
        <div className="container">
          <ul>
            <li><a href="#pourquoi">چرا کارگاه حضوری</a></li>
            <li><a href="#themes">موضوع کارگاه‌ها</a></li>
            <li><a href="#programme">مدت و برنامه</a></li>
            <li><a href="#pratique">مکان و شهریه</a></li>
            <li><a href="#public">مخاطبان</a></li>
            <li><a href="#groupes">آموزش گروهی</a></li>
            <li><a href="#formateur">مدرس</a></li>
            <li><a href="#faq">پرسش‌ها</a></li>
          </ul>
        </div>
      </nav>

      {/* ---------------------------------------------------------------- */}
      {/* Pourquoi                                                        */}
      {/* ---------------------------------------------------------------- */}
      <section id="pourquoi" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">روش آموزش</p>
              <h2 style={{ margin: 0 }}>چرا کارگاه حضوری، مسیر کوتاه‌تری برای یادگیری است</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>
              فرمولاسیون مهارتی است که با خواندن به دست نمی‌آید؛ باید ساخت، اندازه‌گیری و اشتباه را در
              آزمایشگاه تجربه کرد. ساختار کارگاه‌ها بر همین اصل بنا شده است.
            </p>
          </div>

          <div className="ip-intro">
            <div className="prose">
              <p>
                در آموزش فرمولاسیون، فاصله میان «دانستن نام مواد اولیه» و «ساختن محصولی پایدار» با تمرین
                عملی پر می‌شود. بسیاری از تصمیم‌های مهم یک فرمول — انتخاب امولسیفایر، ترتیب افزودن مواد،
                دمای اختلاط، سرعت همگن‌سازی و انتخاب نگهدارنده — تنها زمانی درک می‌شوند که نتیجه آن‌ها را
                روی نمونه ببینید. کارگاه‌های حضوری برای همین لحظه طراحی شده‌اند.
              </p>
              <p>
                هر کارگاه با یک هدف فنی مشخص آغاز می‌شود، سپس مبانی علمی مرتبط با آن مرور می‌شود و در
                ادامه شرکت‌کنندگان زیر نظر مدرس فرمول را می‌سازند. در پایان، محصول ساخته‌شده با معیارهای
                مشخص ارزیابی می‌شود: پایداری ظاهری، pH، ویسکوزیته، حس پخش‌شدن و رفتار در گرما. این چرخه،
                همان روشی است که در واحدهای تحقیق و توسعه برای رسیدن به فرمول نهایی طی می‌شود.
              </p>
            </div>

            <div className="ip-why">
              {POURQUOI.map((item) => (
                <article key={item.titre} className="feature-card">
                  <span className="feature-icon" aria-hidden="true">
                    <Icon name={item.icone} size={20} />
                  </span>
                  <h3>{item.titre}</h3>
                  <p>{item.texte}</p>
                </article>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Thèmes — section principale                                      */}
      {/* ---------------------------------------------------------------- */}
      <section id="themes" className="section section--cream" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">برنامه آموزشی</p>
              <h2 style={{ margin: 0 }}>موضوع‌های کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>
              موضوع هر کارگاه از پیش تعیین شده و سرفصل آن مشخص است؛ بنابراین پیش از ثبت‌نام می‌دانید در
              هر جلسه چه مهارتی را تمرین می‌کنید.
            </p>
          </div>

          <div className="ip-themes-intro">
            <p>
              کارگاه‌های حضوری این مجموعه با نگاه به دو نیاز طراحی شده‌اند: نیاز کسانی که می‌خواهند
              وارد حوزه فرمولاسیون محصولات آرایشی و بهداشتی شوند و نیاز حرفه‌ای‌هایی که به دنبال
              تثبیت دانش عملی خود در ساخت محصولات مراقبت پوست، محصولات مو، شوینده‌ها و محصولات بهداشتی
              هستند. محور آموزش، انتقال دانش علمی به زبان کاربردی است: چرا یک ماده انتخاب می‌شود،
              چگونه با مواد دیگر سازگار است و چه اثری بر پایداری، ایمنی و حس مصرف محصول می‌گذارد.
            </p>
            <p>
              مسیر یادگیری از مبانی فرمولاسیون و ساخت امولسیون آغاز می‌شود و به سامانه‌های شوینده،
              محصولات مو و رنگ مو، ضدآفتاب‌ها، سرم‌ها و محصولات رنگی گسترش می‌یابد. در ادامه، دو
              کارگاه به موضوع‌هایی می‌پردازند که سرنوشت یک محصول را در بازار تعیین می‌کنند: پایداری و
              حفاظت میکروبی، و کنترل کیفیت. هر کارگاه مستقل است، اما شرکت‌کنندگان می‌توانند چند
              کارگاه را به‌صورت زنجیره‌ای و متناسب با هدف حرفه‌ای خود انتخاب کنند.
            </p>
          </div>

          <div className="ip-ateliers">
            {ATELIERS.map((atelier, index) => (
              <article className="ip-atelier" key={atelier.titre}>
                <div className="ip-atelier__head">
                  <span className="ip-atelier__n" aria-hidden="true">
                    {new Intl.NumberFormat("fa-IR").format(index + 1)}
                  </span>
                  <h3>{atelier.titre}</h3>
                </div>
                <p>{atelier.resume}</p>
                <ul>
                  <li>
                    <strong>هدف کارگاه:</strong> {atelier.objectif}
                  </li>
                  <li>
                    <strong>مبانی علمی:</strong> {atelier.science}
                  </li>
                  <li>
                    <strong>مهارت عملی:</strong> {atelier.pratique}
                  </li>
                </ul>
              </article>
            ))}
          </div>

          <div className="ip-note">
            <Icon name="check" size={18} />
            <p>
              هر سیزده محور بالا یک کارگاه مستقل است. برای انتخاب مسیر مناسب، می‌توانید پیش از
              ثبت‌نام با ما تماس بگیرید تا بر اساس سطح و هدف شما، ترتیب پیشنهادی کارگاه‌ها بررسی شود.
            </p>
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Durée et programme                                              */}
      {/* ---------------------------------------------------------------- */}
      <section id="programme" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container mode-two">
          <div className="prose">
            <p className="eyebrow">زمان‌بندی</p>
            <h2 style={{ marginBlockStart: 0 }}>مدت، تقویم و سازماندهی کارگاه‌ها</h2>
            <p>
              موضوع کارگاه‌ها از پیش تعیین شده است و سرفصل‌ها پیش از اعلام فراخوان نهایی می‌شوند. با این
              حال، مدت دقیق هر کارگاه، تقویم برگزاری و سازماندهی جلسات — از جمله نسبت زمان آموزش نظری به
              کار عملی، تعداد جلسات و ساعت شروع و پایان — پس از تأیید برنامه نهایی اعلام می‌شود.
            </p>
            <p>
              این ترتیب آگاهانه انتخاب شده است: پیش از اعلام زمان‌بندی، مواد اولیه، تجهیزات آزمایشگاهی و
              فضای کار برای تعداد شرکت‌کنندگان همان نوبت تأمین و کنترل می‌شود. نتیجه، برنامه‌ای است که
              در آن هر شرکت‌کننده جای کافی برای کار کردن دارد و زمان جلسه صرف جبران کمبود امکانات
              نمی‌شود.
            </p>
            <p>
              برنامه نهایی هر کارگاه — شامل مدت، تاریخ، ظرفیت، پیش‌نیاز و شهریه — پیش از باز شدن
              ثبت‌نام در همین صفحه منتشر می‌شود. اگر موضوعی مورد نظر شماست، می‌توانید از صفحه تماس،
              درخواست خود را ثبت کنید تا به‌محض تأیید برنامه، جزئیات آن نوبت برای شما ارسال شود.
            </p>
          </div>

          <aside className="panel panel--l ip-status" aria-label="وضعیت برنامه کارگاه‌ها">
            <span className="badge">در حال نهایی‌سازی</span>
            <h3>وضعیت برنامه</h3>
            <ul className="checklist">
              <li>موضوع‌ها و سرفصل کارگاه‌ها: تعیین‌شده</li>
              <li>مکان برگزاری: تهران، کوی نصر (گیشا)</li>
              <li>مدت و تقویم: پس از تأیید برنامه نهایی</li>
              <li>شهریه و ظرفیت: همراه برنامه هر نوبت</li>
              <li>ثبت‌نام: پس از انتشار برنامه نهایی</li>
            </ul>
            <LienContact />
          </aside>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Lieu, tarifs, modalités                                         */}
      {/* ---------------------------------------------------------------- */}
      <section id="pratique" className="section section--cream" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">شرایط شرکت</p>
              <h2 style={{ margin: 0 }}>مکان، شهریه و شرایط برگزاری</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>
              اطلاعات پایه‌ای که برای برنامه‌ریزی حضور در کارگاه لازم است؛ جزئیات هر نوبت همراه برنامه
              همان کارگاه اعلام می‌شود.
            </p>
          </div>

          <div className="ip-practical">
            <article className="feature-card ip-place">
              <span className="feature-icon" aria-hidden="true">
                <Icon name="users" size={20} />
              </span>
              <h3>محل برگزاری</h3>
              <p>
                دفتر مرکزی ما در <strong>تهران، محله کوی نصر</strong> — که با نام <strong>گیشا</strong> نیز
                شناخته می‌شود — قرار دارد. کارگاه‌های حضوری در همین محدوده و در فضایی مناسب کار
                آزمایشگاهی برگزار می‌شوند.
              </p>
              <p>
                نشانی دقیق، طبقه و مسیر دسترسی برای هر نوبت همراه با برنامه نهایی اعلام می‌شود تا
                برنامه‌ریزی سفر و حضور برای شرکت‌کنندگان ساده باشد.
              </p>
            </article>

            <article className="feature-card">
              <span className="feature-icon" aria-hidden="true">
                <Icon name="award" size={20} />
              </span>
              <h3>شهریه و دسترس‌پذیری</h3>
              <p>
                شهریه کارگاه‌ها با هدف دسترس‌پذیری تعیین می‌شود: تلاش ما این است که هزینه شرکت تا حد
                امکان <strong>مقرون‌به‌صرفه و اقتصادی</strong> بماند تا دانشجویان، فرمولیست‌های
                تازه‌کار و کارآفرینان نیز بتوانند در کارگاه شرکت کنند.
              </p>
              <p>
                این هدف بدون کاهش کیفیت آموزشی دنبال می‌شود؛ مواد اولیه، زمان کار عملی و حضور مدرس
                متناسب با محتوای کارگاه حفظ می‌شود. مبلغ نهایی هر کارگاه همراه برنامه همان نوبت اعلام
                خواهد شد.
              </p>
            </article>

            <article className="feature-card">
              <span className="feature-icon" aria-hidden="true">
                <Icon name="clock" size={20} />
              </span>
              <h3>مدت و سازماندهی</h3>
              <p>
                مدت دقیق، تقویم برگزاری و تقسیم زمان میان آموزش نظری و تمرین عملی، پس از تأیید برنامه
                نهایی اعلام می‌شود.
              </p>
              <p>
                ساختار هر کارگاه به‌گونه‌ای طراحی شده است که زمان کافی برای ساخت نمونه، اندازه‌گیری و
                پرسش‌وپاسخ باقی بماند.
              </p>
            </article>

            <article className="feature-card">
              <span className="feature-icon" aria-hidden="true">
                <Icon name="users" size={20} />
              </span>
              <h3>ظرفیت، سطح و پیش‌نیاز</h3>
              <p>
                برای حفظ کیفیت کار عملی، ظرفیت هر نوبت محدود و پیش از ثبت‌نام اعلام می‌شود. برخی
                کارگاه‌ها مقدماتی‌اند و برخی آشنایی قبلی با شیمی و محاسبات درصدی را پیش‌فرض می‌گیرند.
              </p>
              <p>
                پیش‌نیاز دقیق هر کارگاه در توضیحات همان کارگاه ذکر می‌شود تا انتخاب شما با سطح فعلی‌تان
                هم‌خوان باشد.
              </p>
            </article>

            <article className="feature-card">
              <span className="feature-icon" aria-hidden="true">
                <Icon name="flask" size={20} />
              </span>
              <h3>مواد اولیه و تجهیزات</h3>
              <p>
                ساختار کارگاه به‌گونه‌ای است که مواد اولیه، ابزار آزمایشگاهی و برگه فرمول در محل در
                اختیار شرکت‌کنندگان قرار گیرد؛ نیازی به همراه‌داشتن تجهیزات تخصصی نیست.
              </p>
            </article>

            <article className="feature-card">
              <span className="feature-icon" aria-hidden="true">
                <Icon name="file-text" size={20} />
              </span>
              <h3>پیش از ثبت‌نام چه بدانید</h3>
              <p>
                موضوع‌ها تعیین‌شده‌اند، اما برنامه اجرایی هر نوبت جداگانه منتشر می‌شود. پیش از پرداخت
                شهریه، مدت، تاریخ، نشانی، ظرفیت و پیش‌نیازها را از همین صفحه یا صفحه تماس دریافت کنید.
              </p>
            </article>
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Public concerné                                                 */}
      {/* ---------------------------------------------------------------- */}
      <section id="public" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">مخاطبان</p>
              <h2 style={{ margin: 0 }}>مخاطبان کارگاه‌های حضوری</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>
              از دانشجوی تازه‌کار تا فرمولیست باتجربه و کارآفرینی که می‌خواهد برند خود را بسازد؛
              کارگاه‌ها در دو سطح نیاز متفاوت طراحی شده‌اند.
            </p>
          </div>

          <div className="ip-public">
            <div className="prose">
              <p>
                مخاطبان کارگاه‌های حضوری، طیف گسترده‌ای از افراد با پیشینه‌های گوناگون‌اند. در یک سمت،
                داروسازان، کارشناسان صنایع آرایشی و بهداشتی و همکاران واحدهای تحقیق و توسعه قرار
                دارند که می‌خواهند دانش خود را از سطح نظری به اجرای دقیق آزمایشگاهی برسانند. در سمت
                دیگر، دانشجویان و علاقه‌مندانی هستند که مسیر حرفه‌ای خود را در این حوزه آغاز کرده‌اند و
                به یک نقطه شروع ساخت‌یافته نیاز دارند.
              </p>
              <p>
                آنچه این دو گروه را کنار هم می‌آورد، نیاز مشترک به مهارت عملی است: خواندن یک فرمول،
                تصمیم درباره مواد اولیه، ساختن نمونه و ارزیابی نتیجه. کارگاه‌ها به‌گونه‌ای طراحی شده‌اند
                که هر شرکت‌کننده با هر سطحی، خروجی مشخصی از جلسه بگیرد.
              </p>
            </div>

            <ul className="ip-profils">
              {PROFILS.map((profil) => (
                <li key={profil}>
                  <Icon name="check" size={16} />
                  <span>{profil}</span>
                </li>
              ))}
            </ul>
          </div>

          <div className="ip-highlight">
            <span className="ip-highlight__icon" aria-hidden="true">
              <Icon name="zap" size={22} />
            </span>
            <div>
              <h3>اگر می‌خواهید کسب‌وکار خود را راه بیندازید</h3>
              <p>
                یکی از مهم‌ترین گروه‌های مخاطب، افرادی هستند که قصد دارند برند آرایشی یا محصولات
                بهداشتی خود را راه‌اندازی کنند و محصول خود را بسازند. برای این گروه، کارگاه‌ها فراتر از
                آموزش تکنیک است: شرکت‌کننده یاد می‌گیرد یک فرمول را از ایده تا نمونه قابل ارائه پیش
                ببرد، هزینه مواد را ارزیابی کند و بداند کدام آزمون‌ها پیش از عرضه محصول ضروری‌اند.
              </p>
              <p>
                بنیان‌گذاران برندهای مستقل، صاحبان ایده و فعالان حوزه زیبایی که به دنبال تولید و
                عرضه محصول هستند، در این کارگاه‌ها چارچوب فنی لازم برای شروع را به دست می‌آورند.
              </p>
              <Link href="/contact" className="link-more">
                مشاوره درباره مسیر مناسب <span aria-hidden="true">←</span>
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Formations de groupe                                            */}
      {/* ---------------------------------------------------------------- */}
      <section id="groupes" className="section section--pine" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="ip-groupes">
            <div>
              <p className="eyebrow">آموزش سازمانی</p>
              <h2>آموزش گروهی و کارگاه‌های اختصاصی برای سازمان‌ها</h2>
              <p className="ip-groupes__lede">
                برای تیم‌ها، شرکت‌ها، آزمایشگاه‌ها، مؤسسه‌ها و سازمان‌ها امکان برگزاری دوره جمعی و
                طراحی کارگاه متناسب با نیاز فنی وجود دارد. اگر تیم شما به آموزش مشخصی در حوزه
                فرمولاسیون، توسعه محصول یا کنترل کیفیت نیاز دارد، می‌توانیم ساختار کارگاه را بر همان
                نیاز بنا کنیم.
              </p>
              <ul className="checklist ip-groupes__list">
                {GROUPES.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </div>

            <aside className="ip-groupes__cta">
              <h3>درخواست آموزش جمعی</h3>
              <p>
                برای بررسی امکان برگزاری، موضوع آموزشی، تعداد نفرات، شهر و بازه زمانی پیشنهادی خود را
                برای ما بفرستید. جزئیات برنامه — مدت، محتوا، مکان و شهریه — پس از بررسی درخواست اعلام
                می‌شود.
              </p>
              <Link href="/contact" className="btn btn--gold btn--lg btn--block">
                گفت‌وگو درباره یک دوره جمعی
              </Link>
              <p className="ip-groupes__hint">
                برای گروه‌های دانشجویی و انجمن‌های علمی نیز امکان بررسی درخواست وجود دارد.
              </p>
            </aside>
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Formateur                                                       */}
      {/* ---------------------------------------------------------------- */}
      <section id="formateur" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="ip-trainer">
            <TrainerPortrait />

            <div>
              <p className="eyebrow">مدرس و مسئول آموزشی</p>
              <h2 style={{ marginBlockStart: 0 }}>دکتر آریا مرادخانی</h2>
              <p className="ip-trainer__role">
                داروساز، متخصص فرمولاسیون آرایشی و بهداشتی و مسئول آموزشی کارگاه‌های حضوری
              </p>

              <div className="prose ip-trainer__bio">
                <p>
                  دکتر آریا مرادخانی دارای دکترای حرفه‌ای داروسازی (PharmD) از دانشگاه تهران است.
                  مسیر حرفه‌ای او از داروسازی آغاز شد و به فرمولاسیون محصولات آرایشی و بهداشتی رسید؛
                  حوزه‌ای که در آن دقت علمی داروساز با حساسیت حسی و تجربه ساخت محصول پیوند می‌خورد.
                </p>
                <p>
                  تمرکز اصلی او بر توسعه، طراحی و بهینه‌سازی فرمولاسیون‌های آرایشی و بهداشتی است؛ از
                  امولسیون‌ها و محصولات شوینده تا سرم‌ها، محصولات ضدآفتاب و سامانه‌های نگهدارنده. آنچه
                  در کارگاه‌ها منتقل می‌شود، حاصل همین تجربه است: چگونه یک فرمول از یک ایده به نمونه‌ای
                  پایدار و تکرارپذیر تبدیل می‌شود و در هر مرحله چه تصمیمی باید گرفته شود.
                </p>
                <p>
                  او علاوه بر فرمولاسیون، در آموزش تکنیک‌های ساخت، ارزیابی و کنترل کیفیت محصولات
                  آرایشی و بهداشتی نیز فعال است و کارگاه‌ها را با هدفی روشن طراحی می‌کند: شرکت‌کننده در
                  پایان هر جلسه باید بتواند فرمول را بخواند، درباره انتخاب مواد اولیه استدلال کند و
                  نمونه ساخته‌شده را با معیارهای مشخص ارزیابی کند.
                </p>
              </div>

              <ul className="ip-credentials">
                <li>
                  <Icon name="award" size={17} />
                  <span>دکترای حرفه‌ای داروسازی (PharmD)، دانشگاه تهران</span>
                </li>
                <li>
                  <Icon name="flask" size={17} />
                  <span>تخصص در فرمولاسیون محصولات آرایشی و بهداشتی</span>
                </li>
                <li>
                  <Icon name="infinity" size={17} />
                  <span>تجربه در توسعه، طراحی و بهینه‌سازی فرمولاسیون محصولات مراقبت پوست، مو و شوینده</span>
                </li>
                <li>
                  <Icon name="message-circle" size={17} />
                  <span>فعالیت در آموزش و تدریس تکنیک‌های فرمولاسیون و ارزیابی محصول</span>
                </li>
                <li>
                  <Icon name="users" size={17} />
                  <span>طراحی سرفصل و مسئولیت آموزشی کارگاه‌های حضوری</span>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* Parcours d'inscription                                          */}
      {/* ---------------------------------------------------------------- */}
      <section className="section section--cream">
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">مسیر ثبت‌نام</p>
              <h2 style={{ margin: 0 }}>از انتخاب موضوع تا حضور در کارگاه</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>
              چهار گام ساده؛ در هر مرحله می‌دانید چه اطلاعاتی دریافت می‌کنید و چه تصمیمی باید بگیرید.
            </p>
          </div>
          <ol className="steps">
            {ETAPES.map((etape, index) => (
              <li key={etape.titre}>
                <span>{new Intl.NumberFormat("fa-IR").format(index + 1)}</span>
                <div>
                  <strong>{etape.titre}</strong>
                  <p>{etape.texte}</p>
                </div>
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* FAQ                                                             */}
      {/* ---------------------------------------------------------------- */}
      <section id="faq" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container" style={{ maxWidth: 900 }}>
          <div className="section-head">
            <div>
              <p className="eyebrow">راهنما</p>
              <h2 style={{ margin: 0 }}>پرسش‌های متداول درباره کارگاه‌های حضوری</h2>
            </div>
          </div>
          <div className="faq-grid">
            {FAQ.map((item) => (
              <details key={item.q} className="faq-item">
                <summary>{item.q}</summary>
                <p>{item.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      {/* ---------------------------------------------------------------- */}
      {/* CTA final                                                       */}
      {/* ---------------------------------------------------------------- */}
      <section className="section section--tight">
        <div className="container">
          <div className="cta-band">
            <div>
              <p className="eyebrow" style={{ color: "var(--saffron-300)" }}>
                گام بعدی
              </p>
              <h2>آماده‌اید فرمولاسیون را در آزمایشگاه تمرین کنید؟</h2>
              <p>
                موضوع مورد نظر خود را انتخاب کنید و برای دریافت برنامه، شهریه و شرایط ثبت‌نام پیام
                بفرستید. اگر ترجیح می‌دهید از راه دور یاد بگیرید، دوره‌های ویدیویی و کلاس آنلاین نیز
                در دسترس است.
              </p>
            </div>
            <div className="cta-actions">
              <Link href="/contact" className="btn btn--gold">
                درخواست اطلاعات کارگاه
              </Link>
              <Link href="/video-cosmetic-formulation-courses" className="btn--outline-light">
                دوره‌های ویدیویی
              </Link>
            </div>
          </div>
        </div>
      </section>

      <style>{`
        .ip-facts {
          background: rgba(18, 41, 31, 0.72);
          border: 1px solid var(--inverse-border);
          border-radius: var(--radius-l);
          padding: 28px 30px 24px;
          -webkit-backdrop-filter: blur(4px);
          backdrop-filter: blur(4px);
        }
        .ip-facts h2 { color: var(--inverse-fg-strong); font-size: 1.12rem; margin: 14px 0 16px; }
        .ip-facts dl {
          display: grid;
          grid-template-columns: auto minmax(0, 1fr);
          gap: 10px 16px;
          margin: 0;
          font-size: 0.9rem;
        }
        .ip-facts dt { color: var(--accent-on-dark); font-weight: 800; }
        .ip-facts dd { margin: 0; color: var(--inverse-muted); line-height: 1.9; }
        .ip-facts__note {
          margin: 18px 0 0;
          padding-block-start: 16px;
          border-block-start: 1px solid var(--inverse-border);
          color: var(--inverse-muted);
          font-size: 0.86rem;
          line-height: 1.95;
        }

        .ip-anchors {
          background: var(--surface);
          border-block-end: 1px solid var(--border);
        }
        .ip-anchors ul {
          list-style: none;
          display: flex;
          gap: 4px;
          margin: 0;
          padding: 10px 0;
          overflow-x: auto;
          scrollbar-width: thin;
        }
        .ip-anchors a {
          display: inline-flex;
          align-items: center;
          min-block-size: 44px;
          padding: 8px 14px;
          border-radius: var(--radius-s);
          color: var(--text-muted);
          font-weight: 700;
          font-size: 0.9rem;
          white-space: nowrap;
        }
        .ip-anchors a:hover { background: var(--surface-2); color: var(--forest-700); }

        .ip-intro {
          display: grid;
          grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr);
          gap: clamp(28px, 4vw, 52px);
          align-items: start;
        }
        .ip-why {
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 18px;
        }
        .ip-why .feature-card h3 { font-size: 1rem; }

        .ip-themes-intro {
          max-inline-size: 78ch;
          margin-block-end: clamp(28px, 4vw, 40px);
        }
        .ip-themes-intro p {
          color: var(--text-muted);
          font-size: 1.02rem;
          line-height: 2.1;
          margin: 0 0 1.1em;
        }

        .ip-ateliers {
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 22px;
        }
        .ip-atelier {
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          padding: 26px 26px 24px;
          display: flex;
          flex-direction: column;
        }
        .ip-atelier__head {
          display: flex;
          gap: 14px;
          align-items: flex-start;
          margin-block-end: 12px;
        }
        .ip-atelier__n {
          flex: none;
          inline-size: 40px;
          block-size: 40px;
          border-radius: 10px;
          display: grid;
          place-items: center;
          background: var(--saffron-50);
          border: 1px solid var(--saffron-100);
          color: var(--saffron-700);
          font-weight: 800;
          font-size: 0.95rem;
        }
        .ip-atelier h3 { margin: 0; font-size: 1.06rem; line-height: 1.75; }
        .ip-atelier > p {
          margin: 0 0 16px;
          color: var(--text-muted);
          font-size: 0.92rem;
          line-height: 2;
        }
        .ip-atelier ul {
          list-style: none;
          margin-block: auto 0;
          margin-inline: 0;
          padding-block-start: 16px;
          display: grid;
          gap: 10px;
          border-block-start: 1px solid var(--border);
        }
        .ip-atelier li {
          font-size: 0.9rem;
          line-height: 1.95;
          color: var(--text-muted);
          padding-inline-start: 14px;
          position: relative;
        }
        .ip-atelier li::before {
          content: "";
          position: absolute;
          inset-inline-start: 0;
          inset-block-start: 0.75em;
          inline-size: 6px;
          block-size: 6px;
          border-radius: 50%;
          background: var(--saffron-300);
        }
        .ip-atelier li strong { color: var(--forest-700); font-weight: 800; }

        .ip-note {
          display: flex;
          gap: 12px;
          align-items: flex-start;
          margin-block-start: 28px;
          padding: 18px 20px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-inline-start: 3px solid var(--accent);
          border-radius: var(--radius-s);
          color: var(--text-muted);
        }
        .ip-note svg { flex: none; margin-block-start: 4px; color: var(--accent-text); }
        .ip-note p { margin: 0; font-size: 0.93rem; line-height: 2; }

        .mode-two {
          display: grid;
          grid-template-columns: minmax(0, 1fr) 380px;
          gap: clamp(30px, 5vw, 56px);
          align-items: start;
        }
        .ip-status { background: var(--surface-2); }
        .ip-status h3 { margin: 12px 0 14px; font-size: 1.1rem; }
        .ip-status .btn { margin-block-start: 18px; }

        .ip-practical {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 20px;
        }
        .ip-practical .feature-card p + p { margin-block-start: 10px; }
        .ip-place strong { color: var(--forest-700); }

        .ip-public {
          display: grid;
          grid-template-columns: minmax(0, 0.95fr) minmax(0, 1.05fr);
          gap: clamp(28px, 4vw, 52px);
          align-items: start;
        }
        .ip-profils {
          list-style: none;
          margin: 0;
          padding: 0;
          display: grid;
          gap: 10px;
        }
        .ip-profils li {
          display: flex;
          gap: 10px;
          align-items: flex-start;
          padding: 13px 16px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          font-size: 0.92rem;
          line-height: 1.95;
          color: var(--text-muted);
        }
        .ip-profils svg { flex: none; margin-block-start: 5px; color: var(--forest-500); }

        .ip-highlight {
          display: flex;
          gap: 20px;
          align-items: flex-start;
          margin-block-start: 32px;
          padding: clamp(24px, 3vw, 34px);
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          box-shadow: var(--shadow);
        }
        .ip-highlight__icon {
          flex: none;
          inline-size: 46px;
          block-size: 46px;
          border-radius: 12px;
          display: grid;
          place-items: center;
          background: var(--saffron-50);
          border: 1px solid var(--saffron-100);
          color: var(--saffron-700);
        }
        .ip-highlight h3 { margin: 0 0 10px; font-size: 1.1rem; }
        .ip-highlight p {
          margin: 0 0 10px;
          color: var(--text-muted);
          font-size: 0.95rem;
          line-height: 2.05;
        }
        .ip-highlight .link-more { margin-block-start: 6px; }

        .ip-groupes {
          display: grid;
          grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
          gap: clamp(30px, 5vw, 60px);
          align-items: start;
        }
        .ip-groupes__lede {
          font-size: 1.02rem;
          line-height: 2.1;
          max-inline-size: 62ch;
        }
        .ip-groupes__list { margin-block-start: 22px; }
        .ip-groupes__cta {
          background: rgba(18, 41, 31, 0.72);
          border: 1px solid var(--inverse-border);
          border-radius: var(--radius-l);
          padding: 28px 28px 24px;
        }
        .ip-groupes__cta h3 { color: var(--inverse-fg-strong); font-size: 1.1rem; margin: 0 0 12px; }
        .ip-groupes__cta p {
          color: var(--inverse-muted);
          font-size: 0.93rem;
          line-height: 2;
          margin: 0 0 18px;
        }
        .ip-groupes__hint { font-size: 0.85rem !important; margin-block-start: 16px !important; margin-block-end: 0 !important; }

        .ip-trainer {
          display: grid;
          grid-template-columns: minmax(0, 0.75fr) minmax(0, 1.25fr);
          gap: clamp(28px, 4.5vw, 56px);
          align-items: start;
        }
        .ip-portrait { margin: 0; }
        .ip-portrait__frame {
          position: relative;
          aspect-ratio: 4 / 5;
          border-radius: var(--radius-l);
          overflow: hidden;
          border: 1px solid var(--border-strong);
          box-shadow: var(--shadow-l);
          background: var(--forest-900);
        }
        .ip-portrait__frame img {
          inline-size: 100%;
          block-size: 100%;
          object-fit: cover;
          display: block;
        }
        .ip-portrait__fallback {
          position: absolute;
          inset: 0;
          display: grid;
          place-content: center;
          justify-items: center;
          gap: 14px;
          background:
            radial-gradient(24rem 18rem at 80% -10%, rgba(42, 107, 87, 0.55), transparent 65%),
            radial-gradient(18rem 14rem at 0% 120%, rgba(217, 154, 43, 0.18), transparent 60%),
            var(--forest-900);
          color: var(--inverse-text);
        }
        .ip-portrait__mono {
          font-size: clamp(2rem, 4vw, 2.8rem);
          font-weight: 800;
          color: var(--inverse-fg-strong);
          line-height: 1.2;
        }
        .ip-portrait__rule {
          inline-size: 46px;
          block-size: 2px;
          background: var(--accent-on-dark);
        }
        .ip-portrait__name {
          font-size: 0.95rem;
          color: var(--inverse-muted);
        }
        .ip-portrait__caption {
          margin-block-start: 12px;
          font-size: 0.85rem;
          color: var(--text-muted);
          line-height: 1.9;
          text-align: center;
        }
        .ip-trainer__role {
          color: var(--accent-text);
          font-weight: 700;
          font-size: 0.98rem;
          margin: 0 0 18px;
        }
        .ip-trainer__bio { max-inline-size: none; }
        .ip-trainer__bio p { color: var(--text-muted); }
        .ip-credentials {
          list-style: none;
          margin: 24px 0 0;
          padding: 22px 0 0;
          border-block-start: 1px solid var(--border);
          display: grid;
          gap: 12px;
        }
        .ip-credentials li {
          display: flex;
          gap: 10px;
          align-items: flex-start;
          font-size: 0.93rem;
          line-height: 1.9;
          color: var(--text-muted);
        }
        .ip-credentials svg { flex: none; margin-block-start: 4px; color: var(--forest-500); }

        @media (max-width: 1024px) {
          .ip-practical { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        }
        @media (max-width: 960px) {
          .ip-intro,
          .ip-public,
          .ip-groupes,
          .ip-trainer,
          .mode-two { grid-template-columns: 1fr; }
          .ip-portrait { max-inline-size: 340px; }
        }
        /* La 13e carte occupe toute la largeur : colonne de texte + colonne de
           points techniques, pour ne pas laisser une demi-case vide. */
        @media (min-width: 861px) {
          .ip-atelier:last-child {
            grid-column: 1 / -1;
            display: grid;
            grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr);
            column-gap: clamp(24px, 3vw, 44px);
            align-items: start;
          }
          .ip-atelier:last-child .ip-atelier__head { grid-column: 1; grid-row: 1; }
          .ip-atelier:last-child > p { grid-column: 1; grid-row: 2; margin-block-end: 0; }
          .ip-atelier:last-child ul {
            grid-column: 2;
            grid-row: 1 / span 2;
            margin: 0;
            border-block-start: 0;
            border-inline-start: 1px solid var(--border);
            padding-block-start: 0;
            padding-inline-start: clamp(20px, 2.5vw, 32px);
          }
        }
        @media (max-width: 860px) {
          .ip-ateliers { grid-template-columns: 1fr; }
        }
        @media (max-width: 640px) {
          .ip-why,
          .ip-practical { grid-template-columns: 1fr; }
          .ip-facts { padding: 24px 20px 20px; }
          .ip-highlight { flex-direction: column; gap: 14px; }
          .ip-atelier { padding: 22px 20px; }
          .ip-anchors a { font-size: 0.85rem; padding: 8px 11px; }
        }
      `}</style>
    </main>
  );
}

/** Bouton de contact réutilisé dans la colonne « statut ». */
function LienContact() {
  return (
    <Link href="/contact" className="btn btn--primary btn--block">
      ارسال درخواست و دریافت برنامه
    </Link>
  );
}
