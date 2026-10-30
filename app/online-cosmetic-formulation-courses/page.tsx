import type { Metadata } from "next";
import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import Icon from "@/components/Icon";
import TrainerProfile from "@/components/TrainerProfile";
import { alternates, SITE_URL } from "@/lib/seo";
import {
  BASE_FORMATIONS_EN_LIGNE,
  FORMATIONS_EN_LIGNE,
  cheminFormation,
  famillesDeFormation,
  totalHeures,
} from "@/lib/formations-en-ligne";

/**
 * Page programme des formations **100 % en ligne** de formulation cosmétique
 * et d'hygiène.
 *
 * URL publique : `/online-cosmetic-formulation-courses` (anglais, descriptive,
 * lisible). L'ancienne adresse `/distance-learning` est redirigée en 308 dans
 * `next.config.ts`.
 *
 * Organisation de la page (ordre demandé) :
 *   1. héros + chiffres clés ;
 *   2. « programme : thèmes et contenus » avec l'illustration créée pour la page ;
 *   3. les vingt formations, chacune reliée à sa page dédiée ;
 *   4. durée, déroulement et conditions de participation ;
 *   5. demande d'informations (placée plus bas, comme demandé) ;
 *   6. le formateur ;
 *   7. renvoi vers les ateliers présentiels et les cours vidéo.
 */

const CHEMIN = BASE_FORMATIONS_EN_LIGNE;

export const metadata: Metadata = {
  ...alternates(CHEMIN),
  title: "دوره‌های آنلاین فرمولاسیون آرایشی و بهداشتی | کاسمتیک‌پرو",
  description:
    "بیست دورهٔ آنلاین فرمولاسیون آرایشی و بهداشتی: کرم و امولسیون، ضدآفتاب، سرم، شامپو، ضدپیری، لایه‌بردار، نگه‌دارنده، پایداری و کنترل کیفیت؛ با برنامهٔ کامل هر دوره.",
  openGraph: {
    type: "website",
    locale: "fa_IR",
    url: CHEMIN,
    siteName: "کاسمتیک‌پرو",
    title: "دوره‌های آنلاین فرمولاسیون آرایشی و بهداشتی | کاسمتیک‌پرو",
    description:
      "بیست دورهٔ تخصصی و کاملاً آنلاین در فرمولاسیون محصولات آرایشی و بهداشتی؛ هر دوره یک صفحهٔ مستقل با اهداف، مواد اولیه، مراحل ساخت و کنترل کیفیت.",
    images: [
      {
        url: "/images/formations-en-ligne/dr-aria-moradkhani-og.jpg",
        width: 1200,
        height: 630,
        alt: "دکتر آریا مرادخانی، مدرس دوره‌های آنلاین فرمولاسیون آرایشی و بهداشتی",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "دوره‌های آنلاین فرمولاسیون آرایشی و بهداشتی",
    description: "بیست دورهٔ تخصصی، کاملاً آنلاین؛ از امولسیون و ضدآفتاب تا پایداری و کنترل کیفیت.",
    images: ["/images/formations-en-ligne/dr-aria-moradkhani-og.jpg"],
  },
};

const fa = (n: number) => n.toLocaleString("fa-IR");

const JSON_LD = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebPage",
      name: "دوره‌های آنلاین فرمولاسیون آرایشی و بهداشتی",
      description:
        "بیست دورهٔ آنلاین فرمولاسیون آرایشی و بهداشتی با برنامهٔ آموزشی کامل و صفحهٔ مستقل برای هر دوره.",
      url: new URL(CHEMIN, SITE_URL).toString(),
      inLanguage: "fa-IR",
      provider: { "@type": "Organization", name: "کاسمتیک‌پرو", url: SITE_URL },
    },
    {
      "@type": "ItemList",
      name: "دوره‌های آنلاین فرمولاسیون آرایشی و بهداشتی",
      numberOfItems: FORMATIONS_EN_LIGNE.length,
      itemListElement: FORMATIONS_EN_LIGNE.map((formation, index) => ({
        "@type": "ListItem",
        position: index + 1,
        name: formation.titre,
        url: new URL(cheminFormation(formation.slug), SITE_URL).toString(),
      })),
    },
  ],
};

/** Déroulement, organisation et conditions de participation. */
const MODALITES = [
  {
    icone: "broadcast" as const,
    titre: "کلاس زنده، پرسش و پاسخ",
    texte:
      "جلسه‌ها آنلاین و زنده برگزار می‌شوند؛ پرسش در همان لحظه مطرح و پاسخ داده می‌شود. برای شرکت‌کنندگانی که در ساعت جلسه حضور ندارند، بازپخش تا پایان دوره در دسترس است.",
  },
  {
    icone: "file-text" as const,
    titre: "جزوه، محاسبه و تمرین",
    texte:
      "هر دوره جزوهٔ فنی خودش را دارد: جدول مواد، نمونه فرمول، فرمول‌های محاسبه و برگهٔ ارزیابی. تمرین هر جلسه کوتاه است و در جلسهٔ بعد بررسی می‌شود.",
  },
  {
    icone: "users" as const,
    titre: "گروه کوچک و بازخورد فردی",
    texte:
      "ظرفیت هر نوبت محدود است تا پرسش‌ها و تمرین‌ها واقعاً بررسی شوند. تمرین‌های فرمولاسیون به‌صورت فردی خوانده و اصلاح می‌شوند.",
  },
  {
    icone: "shield-check" as const,
    titre: "شرایط و پیش‌نیاز",
    texte:
      "دوره‌های مقدماتی پیش‌نیاز ندارند؛ برای دوره‌های متوسط و پیشرفته، آشنایی مقدماتی با شیمی و اجزای فرمول لازم است. زبان دوره فارسی است و شرکت در آن به رایانه و اینترنت پایدار نیاز دارد.",
  },
];

const APERCU = [
  { label: "تعداد دوره", valeur: `${fa(FORMATIONS_EN_LIGNE.length)} دوره` },
  { label: "خانوادهٔ تخصصی", valeur: `${fa(famillesDeFormation().length)} خانواده` },
  { label: "مجموع ساعت آموزش", valeur: `حدود ${fa(totalHeures())} ساعت` },
  { label: "شیوهٔ برگزاری", valeur: "کاملاً آنلاین، زنده" },
  { label: "زبان", valeur: "فارسی" },
  { label: "سطح", valeur: "مقدماتی تا پیشرفته" },
];

const DEMARCHE = [
  "هر دوره یک پرسش فرمولی روشن دارد و همهٔ بخش‌های آن حول همان پرسش چیده شده است.",
  "مسیر هر دوره از دانش پایه شروع می‌شود، به مواد اولیه و اصول گالنیکی می‌رسد و با مراحل ساخت و کنترل کیفیت بسته می‌شود.",
  "هیچ دوره‌ای به «فهرست مواد» محدود نمی‌شود؛ در هر بخش دلیل انتخاب، محدودیت‌ها و خطاهای رایج بررسی می‌شود.",
  "محتوای دوره‌ها با منابع به‌روز و رویه‌های آزمون هم‌راستا نگه داشته می‌شود و در صورت نیاز بازنگری می‌گردد.",
];

const ETAPES_DEMANDE = [
  {
    titre: "موضوع و سطح را بفرستید",
    texte:
      "نام دوره یا موضوع مورد نظر، سطح فعلی خود و هدفی که دنبال می‌کنید را در پیام بنویسید؛ اگر بین چند دوره تردید دارید، همین را هم بگویید.",
  },
  {
    titre: "برنامه و زمان‌بندی را دریافت می‌کنید",
    texte:
      "برنامهٔ دوره، پیش‌نیازها، زمان‌بندی نوبت بعدی و شرایط ثبت‌نام برای شما فرستاده می‌شود تا با اطلاعات کامل تصمیم بگیرید.",
  },
  {
    titre: "ثبت‌نام و آماده‌سازی",
    texte:
      "پس از نهایی‌شدن ثبت‌نام، فهرست پیش‌نیازهای هر جلسه، جزوهٔ دوره و راهنمای ورود به کلاس در اختیار شما قرار می‌گیرد.",
  },
];

export default function OnlineFormationCoursesPage() {
  const familles = famillesDeFormation();

  // Les vingt formations sont présentées par famille thématique : c'est la
  // lecture la plus claire pour un programme de cette taille, et l'ordre des
  // familles suit la progression du plus fondamental au plus transverse.
  const groupes = familles.map((famille) => ({
    famille,
    formations: FORMATIONS_EN_LIGNE.filter((formation) => formation.famille === famille),
  }));

  // Numérotation continue ۰۱ → ۲۰, quel que soit le regroupement.
  const numero = new Map(FORMATIONS_EN_LIGNE.map((formation, index) => [formation.slug, index + 1]));

  return (
    <main>
      <JsonLd data={JSON_LD} />

      {/* ------------------------------------------------------------------ */}
      {/* 1. Héros                                                           */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--pine ol-hero">
        <div className="container ol-hero__grid">
          <div>
            <p className="eyebrow">آموزش آنلاین فرمولاسیون</p>
            <h1>دوره‌های آنلاین فرمولاسیون آرایشی و بهداشتی</h1>
            <p className="lede ol-hero__lede">
              بیست دورهٔ تخصصی و کاملاً آنلاین؛ از فرمولاسیون کرم و امولسیون و ضدآفتاب تا سرم،
              شامپو، لایه‌بردار، نگه‌دارنده، پایداری و کنترل کیفیت. هر دوره صفحهٔ مستقل خود را دارد و
              برنامهٔ کامل آن — اهداف، مواد اولیه، مراحل ساخت، دشواری‌ها و آزمون‌ها — در همان صفحه
              آمده است.
            </p>
            <div className="hero-actions">
              <a href="#formations" className="btn btn--gold btn--lg">
                دیدن {fa(FORMATIONS_EN_LIGNE.length)} دورهٔ آنلاین
              </a>
              <Link href="/contact" className="btn--outline-light">
                درخواست اطلاعات و برنامه
              </Link>
            </div>
            <p className="ol-hero__note">
              همهٔ دوره‌ها به‌صورت زنده و آنلاین برگزار می‌شوند و مدرس آن‌ها دکتر آریا مرادخانی است.
            </p>
          </div>

          <aside className="ol-hero__card" aria-label="دوره‌های آنلاین در یک نگاه">
            <div className="ol-hero__card-head">
              <i aria-hidden="true" />
              <span>برنامهٔ آموزشی در یک نگاه</span>
            </div>
            <dl className="ol-hero__facts">
              {APERCU.slice(0, 4).map((item) => (
                <div key={item.label}>
                  <dt>{item.label}</dt>
                  <dd>{item.valeur}</dd>
                </div>
              ))}
            </dl>
            <div className="ol-hero__card-foot">
              <Icon name="clock" size={16} />
              <span>مدت هر دوره بین ۱۲ تا ۱۸ ساعت، در ۴ تا ۷ جلسه</span>
            </div>
          </aside>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 2. Programme : thèmes et contenus (+ illustration créée)           */}
      {/* ------------------------------------------------------------------ */}
      <section id="programme" className="section section--cream ol-programme" style={{ scrollMarginTop: 90 }}>
        <div className="container ol-programme__grid">
          <div>
            <p className="eyebrow">برنامهٔ دوره‌ها</p>
            <h2>برنامهٔ دوره‌های آنلاین: موضوع‌ها و محتوا</h2>
            <p className="ol-programme__lede">
              برنامه از یک منطق ساده پیروی می‌کند: هر دوره یک واحد کامل و مستقل است که می‌توان آن را
              به‌تنهایی گذراند، اما در کنار هم یک مسیر منظم از مبانی تا کنترل کیفیت می‌سازند. به همین
              دلیل می‌توانید از موضوعی شروع کنید که الان به آن نیاز دارید، بدون آنکه ناچار باشید کل
              برنامه را از ابتدا بگذرانید.
            </p>
            <p>
              محتوای هر دوره در یک الگوی یکسان نوشته شده است: معرفی و جایگاه موضوع، اهداف آموزشی،
              دانش پایهٔ لازم، مواد اولیه و نقش هر یک، اصول علمی و گالنیکی، مراحل طراحی و ساخت،
              پارامترهای کلیدی، دشواری‌های فنی و راه‌حل‌ها، و در پایان پایداری و کنترل کیفیت. این
              یکسان‌بودن ساختار عمدی است؛ وقتی از دوره‌ای به دورهٔ دیگر می‌روید، می‌دانید هر بخش را
              کجا پیدا کنید.
            </p>

            <ul className="ol-demarche">
              {DEMARCHE.map((item) => (
                <li key={item}>
                  <Icon name="check" size={16} />
                  <span>{item}</span>
                </li>
              ))}
            </ul>

            <div className="ol-programme__chips" aria-label="خانواده‌های موضوعی">
              <span className="ol-programme__chips-title">خانواده‌های موضوعی:</span>
              {familles.map((famille) => (
                <span key={famille} className="ol-chip">
                  {famille}
                </span>
              ))}
            </div>
          </div>

          <figure className="ol-figure">
            <div className="ol-figure__frame">
              {/* Illustration vectorielle créée pour cette page (aucune image tierce). */}
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src="/images/formations-en-ligne/programme-formulation-en-ligne.svg"
                alt="تصویر برنامهٔ دوره‌های آنلاین: بشر حاوی کرم، بطری قطره‌چکان، کارت فرمول، پنجرهٔ جلسهٔ زنده و منحنی پایداری"
                width={1200}
                height={760}
                loading="lazy"
                decoding="async"
              />
            </div>
            <figcaption>
              از فرمول روی کاغذ تا جلسهٔ زنده: هر دوره یک زنجیرهٔ کامل است — مادهٔ اولیه، ساخت،
              اندازه‌گیری و تصمیم.
            </figcaption>
          </figure>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 3. Les vingt formations                                            */}
      {/* ------------------------------------------------------------------ */}
      <section id="formations" className="section" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">موضوع‌های دوره‌ها</p>
              <h2 style={{ margin: 0 }}>بیست دورهٔ آنلاین فرمولاسیون و بهداشت</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>
              هر کارت، یک دورهٔ مستقل با صفحهٔ کامل است. سطح، مدت و محورهای اصلی در همان کارت آمده و
              با یک کلیک به برنامهٔ تفصیلی می‌رسید.
            </p>
          </div>

          <div className="ol-family-index" aria-label="خانواده‌های موضوعی و تعداد دوره‌ها">
            {groupes.map((groupe) => (
              <a key={groupe.famille} href={`#famille-${groupe.formations[0].slug}`} className="ol-family-index__item">
                <span>{groupe.famille}</span>
                <span className="ol-family-index__n">{fa(groupe.formations.length)}</span>
              </a>
            ))}
          </div>

          {groupes.map((groupe, groupeIndex) => (
            <div
              key={groupe.famille}
              className="ol-group"
              id={`famille-${groupe.formations[0].slug}`}
              style={{ scrollMarginTop: 96 }}
            >
              <div className="ol-group__head">
                <span className="ol-group__num" aria-hidden="true">
                  {fa(groupeIndex + 1)}
                </span>
                <h3>{groupe.famille}</h3>
                <span className="ol-group__count">{fa(groupe.formations.length)} دوره</span>
              </div>

              <div className="ol-grid">
                {groupe.formations.map((formation) => (
                  <article key={formation.slug} className="ol-card">
                    <div className="ol-card__top">
                      <span className="ol-card__index" aria-hidden="true">
                        {fa(numero.get(formation.slug) ?? 0).padStart(2, "۰")}
                      </span>
                      <div className="ol-card__tags">
                        <span className="ol-tag">{formation.niveau}</span>
                      </div>
                    </div>

                    <h4 className="ol-card__title">
                      <Link href={cheminFormation(formation.slug)}>{formation.titre}</Link>
                    </h4>
                    <p className="ol-card__resume">{formation.resume}</p>

                    <ul className="ol-card__axes">
                      {formation.axes.map((axe) => (
                        <li key={axe}>
                          <Icon name="check" size={15} />
                          <span>{axe}</span>
                        </li>
                      ))}
                    </ul>

                    <div className="ol-card__foot">
                      <span className="ol-card__meta">
                        <Icon name="clock" size={15} />
                        {fa(formation.dureeHeures)} ساعت
                        <span aria-hidden="true">·</span>
                        {fa(formation.seances)} جلسه
                      </span>
                      <Link href={cheminFormation(formation.slug)} className="ol-card__link">
                        برنامهٔ کامل دوره
                        <span aria-hidden="true">←</span>
                      </Link>
                    </div>
                  </article>
                ))}
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 4. Durée, déroulement et conditions                                */}
      {/* ------------------------------------------------------------------ */}
      <section id="modalites" className="section section--cream" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">مدت، شیوه و شرایط</p>
              <h2 style={{ margin: 0 }}>دوره‌ها چگونه برگزار می‌شوند؟</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>
              چهار نکته که پیش از ثبت‌نام باید بدانید: ساختار جلسه‌ها، شیوهٔ اجرا، تمرین و بازخورد، و
              شرایط شرکت.
            </p>
          </div>

          <div className="ol-modalites">
            {MODALITES.map((item) => (
              <div key={item.titre} className="ol-modalite">
                <span className="ol-modalite__icon" aria-hidden="true">
                  <Icon name={item.icone} size={20} />
                </span>
                <h3>{item.titre}</h3>
                <p>{item.texte}</p>
              </div>
            ))}
          </div>

          <div className="ol-apercu">
            <h3 className="ol-apercu__title">در یک نگاه</h3>
            <dl className="ol-apercu__list">
              {APERCU.map((item) => (
                <div key={item.label}>
                  <dt>{item.label}</dt>
                  <dd>{item.valeur}</dd>
                </div>
              ))}
              <div>
                <dt>مدت هر دوره</dt>
                <dd>۱۲ تا ۱۸ ساعت آموزشی</dd>
              </div>
              <div>
                <dt>تعداد جلسه‌ها</dt>
                <dd>۴ تا ۷ جلسه</dd>
              </div>
            </dl>
            <p className="ol-apercu__note">
              زمان‌بندی نوبت‌های برگزاری، شرایط ثبت‌نام و شهریهٔ هر دوره پیش از شروع نوبت اعلام
              می‌شود. برای دریافت برنامهٔ به‌روز، موضوع مورد نظر خود را برای ما بفرستید.
            </p>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 5. Demande d'informations (volontairement plus bas)                 */}
      {/* ------------------------------------------------------------------ */}
      <section id="informations" className="section section--pine" style={{ scrollMarginTop: 90 }}>
        <div className="container ol-demande">
          <div>
            <p className="eyebrow">درخواست اطلاعات</p>
            <h2>درخواست اطلاعات دربارهٔ برنامه</h2>
            <p className="ol-demande__lede">
              اگر بین چند دوره تردید دارید یا می‌خواهید بدانید کدام دوره با سطح فعلی شما تناسب دارد،
              موضوع و هدف خود را بنویسید. پاسخ با جزئیات فنی و برنامهٔ همان دوره فرستاده می‌شود.
            </p>

            <ol className="ol-etapes">
              {ETAPES_DEMANDE.map((etape, index) => (
                <li key={etape.titre}>
                  <span className="ol-etapes__num" aria-hidden="true">
                    {fa(index + 1)}
                  </span>
                  <div>
                    <strong>{etape.titre}</strong>
                    <p>{etape.texte}</p>
                  </div>
                </li>
              ))}
            </ol>
          </div>

          <aside className="ol-demande__card">
            <h3>چه اطلاعاتی بنویسیم؟</h3>
            <ul className="checklist ol-demande__list">
              <li>دوره یا موضوع مورد نظر (یا فهرست کوتاهی از گزینه‌ها)</li>
              <li>سطح فعلی: دانشجو، کارشناس، فرمولاتور یا صاحب برند</li>
              <li>هدف: ساخت محصول، بهبود فرمول موجود یا کنترل کیفیت</li>
              <li>در صورت وجود، محدودیت زمانی یا بازهٔ مورد نظر</li>
            </ul>
            <Link href="/contact" className="btn btn--gold btn--lg btn--block">
              ارسال درخواست اطلاعات
            </Link>
            <p className="ol-demande__hint">
              برای درخواست گروهی یا سازمانی، تعداد نفرات و نیاز آموزشی تیم را هم اضافه کنید.
            </p>
          </aside>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 6. Formateur                                                       */}
      {/* ------------------------------------------------------------------ */}
      <TrainerProfile />

      {/* ------------------------------------------------------------------ */}
      {/* 7. Passerelles                                                     */}
      {/* ------------------------------------------------------------------ */}
      <section className="section">
        <div className="container ol-band">
          <div className="ol-band__text">
            <p className="eyebrow">مسیرهای دیگر</p>
            <h2 style={{ margin: 0 }}>اگر آموزش عملی حضوری یا دورهٔ ویدیویی می‌خواهید</h2>
            <p>
              دوره‌های این صفحه کاملاً آنلاین‌اند. برای تمرین آزمایشگاهی و کار با دستگاه‌ها، کارگاه‌های
              حضوری در تهران برگزار می‌شود؛ و اگر ترجیح می‌دهید با سرعت خودتان پیش بروید، دوره‌های
              ویدیویی آماده در دسترس‌اند.
            </p>
          </div>
          <div className="ol-band__actions">
            <Link href="/in-person-cosmetic-formulation-workshops" className="btn btn--primary">
              کارگاه‌های حضوری تهران
            </Link>
            <Link href="/video-cosmetic-formulation-courses" className="btn btn--ghost">
              دوره‌های ویدیویی
            </Link>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* Styles                                                             */}
      {/* ------------------------------------------------------------------ */}
      <style>{`
        .ol-hero { position: relative; overflow: hidden; }
        .ol-hero__grid {
          display: grid;
          grid-template-columns: minmax(0, 1.2fr) minmax(0, 0.8fr);
          gap: clamp(28px, 5vw, 64px);
          align-items: center;
        }
        .ol-hero h1 { color: var(--inverse-fg-strong); max-inline-size: 22ch; }
        .ol-hero__lede { color: var(--inverse-muted); max-inline-size: 62ch; }
        .ol-hero__note {
          margin-block-start: 18px;
          font-size: 0.9rem;
          color: var(--inverse-muted);
        }
        .ol-hero__card {
          background: rgba(10, 30, 24, 0.62);
          border: 1px solid var(--inverse-border);
          border-radius: var(--radius-l);
          padding: 22px 22px 18px;
          backdrop-filter: blur(2px);
        }
        .ol-hero__card-head {
          display: flex;
          align-items: center;
          gap: 9px;
          font-size: 0.82rem;
          color: var(--inverse-muted);
          padding-block-end: 14px;
          border-block-end: 1px solid var(--inverse-border);
        }
        .ol-hero__card-head i {
          inline-size: 8px;
          block-size: 8px;
          border-radius: 50%;
          background: var(--accent-on-dark, #e3b164);
          box-shadow: 0 0 0 4px rgba(227, 177, 100, 0.16);
        }
        .ol-hero__facts {
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 16px 18px;
          margin: 18px 0 16px;
        }
        .ol-hero__facts dt {
          font-size: 0.78rem;
          color: var(--inverse-muted);
          margin-block-end: 4px;
        }
        .ol-hero__facts dd {
          margin: 0;
          font-size: 1rem;
          font-weight: 700;
          color: var(--inverse-fg-strong, #fff);
        }
        .ol-hero__card-foot {
          display: flex;
          align-items: center;
          gap: 8px;
          padding-block-start: 14px;
          border-block-start: 1px solid var(--inverse-border);
          font-size: 0.82rem;
          color: var(--inverse-muted);
        }

        .ol-programme__grid {
          display: grid;
          grid-template-columns: minmax(0, 1.05fr) minmax(0, 0.95fr);
          gap: clamp(30px, 5vw, 60px);
          align-items: start;
        }
        .ol-programme__lede {
          font-size: 1.05rem;
          line-height: 2.15;
          max-inline-size: 64ch;
        }
        .ol-demarche {
          list-style: none;
          margin: 26px 0 0;
          padding: 0;
          display: grid;
          gap: 12px;
        }
        .ol-demarche li {
          display: flex;
          gap: 10px;
          font-size: 0.95rem;
          line-height: 1.95;
          color: var(--text-muted);
        }
        .ol-demarche svg { flex: none; margin-block-start: 6px; color: var(--accent); }
        .ol-programme__chips {
          display: flex;
          flex-wrap: wrap;
          gap: 8px;
          align-items: center;
          margin-block-start: 26px;
          padding-block-start: 20px;
          border-block-start: 1px solid var(--border);
        }
        .ol-programme__chips-title {
          font-size: 0.82rem;
          color: var(--text-muted);
          margin-inline-end: 4px;
        }
        .ol-chip {
          display: inline-flex;
          align-items: center;
          padding: 5px 11px;
          border-radius: 999px;
          background: var(--porcelain-0);
          border: 1px solid var(--border);
          font-size: 0.78rem;
          color: var(--forest-700);
        }

        .ol-figure { margin: 0; }
        .ol-figure__frame {
          border-radius: var(--radius-l);
          overflow: hidden;
          border: 1px solid var(--border-strong);
          box-shadow: var(--shadow-l);
          background: var(--forest-950);
        }
        .ol-figure__frame img {
          display: block;
          inline-size: 100%;
          block-size: auto;
        }
        .ol-figure figcaption {
          margin-block-start: 12px;
          font-size: 0.84rem;
          line-height: 1.9;
          color: var(--text-muted);
        }

        .ol-family-index {
          display: flex;
          flex-wrap: wrap;
          gap: 8px;
          margin-block-start: 30px;
        }
        .ol-family-index__item {
          display: inline-flex;
          align-items: center;
          gap: 8px;
          padding: 7px 13px;
          border-radius: 999px;
          border: 1px solid var(--border);
          background: var(--porcelain-100);
          color: var(--forest-800);
          font-size: 0.82rem;
          text-decoration: none;
          transition: border-color 150ms ease, background 150ms ease;
        }
        .ol-family-index__item:hover {
          border-color: var(--border-strong);
          background: var(--porcelain-0);
        }
        .ol-family-index__n {
          display: inline-flex;
          align-items: center;
          justify-content: center;
          min-inline-size: 20px;
          block-size: 20px;
          border-radius: 999px;
          background: var(--forest-800);
          color: var(--saffron-200);
          font-size: 0.72rem;
          font-weight: 700;
        }

        .ol-group { margin-block-start: clamp(30px, 4vw, 46px); }
        .ol-group__head {
          display: flex;
          align-items: baseline;
          gap: 10px;
          flex-wrap: wrap;
          padding-block-end: 12px;
          border-block-end: 1px solid var(--border);
        }
        .ol-group__num {
          font-size: 0.8rem;
          font-weight: 700;
          color: var(--accent-text);
          letter-spacing: 0.08em;
        }
        .ol-group__head h3 {
          margin: 0;
          font-size: 1.14rem;
          color: var(--forest-900);
        }
        .ol-group__count {
          font-size: 0.78rem;
          color: var(--text-muted);
          margin-inline-start: auto;
        }

        .ol-grid {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: clamp(16px, 2vw, 24px);
          margin-block-start: 18px;
        }
        .ol-card {
          display: flex;
          flex-direction: column;
          gap: 12px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          padding: 22px 22px 18px;
          transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
        }
        .ol-card:hover {
          transform: translateY(-3px);
          border-color: var(--border-strong);
          box-shadow: var(--shadow);
        }
        .ol-card__top {
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 12px;
        }
        .ol-card__index {
          font-size: 0.78rem;
          font-weight: 700;
          letter-spacing: 0.08em;
          color: var(--accent-text);
          font-variant-numeric: tabular-nums;
        }
        .ol-card__tags { display: flex; flex-wrap: wrap; gap: 6px; }
        .ol-tag {
          display: inline-flex;
          align-items: center;
          padding: 3px 9px;
          border-radius: 999px;
          border: 1px solid var(--border);
          background: var(--porcelain-100);
          font-size: 0.72rem;
          color: var(--text-muted);
          white-space: nowrap;
        }
        .ol-card__title {
          margin: 0;
          font-size: 1.04rem;
          line-height: 1.75;
          font-weight: 700;
        }
        .ol-card__title a { color: var(--forest-900); text-decoration: none; }
        .ol-card__title a:hover { color: var(--primary); text-decoration: underline; text-decoration-color: var(--accent); text-underline-offset: 4px; }
        .ol-card__resume {
          margin: 0;
          font-size: 0.9rem;
          line-height: 1.95;
          color: var(--text-muted);
        }
        .ol-card__axes {
          list-style: none;
          margin: 2px 0 0;
          padding: 14px 0 0;
          border-block-start: 1px solid var(--border);
          display: grid;
          gap: 8px;
        }
        .ol-card__axes li {
          display: flex;
          gap: 8px;
          font-size: 0.85rem;
          line-height: 1.8;
          color: var(--text-muted);
        }
        .ol-card__axes svg { flex: none; margin-block-start: 5px; color: var(--accent); }
        .ol-card__foot {
          margin-block-start: auto;
          padding-block-start: 14px;
          border-block-start: 1px solid var(--border);
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 10px;
          flex-wrap: wrap;
        }
        .ol-card__meta {
          display: inline-flex;
          align-items: center;
          gap: 6px;
          font-size: 0.78rem;
          color: var(--text-muted);
        }
        .ol-card__link {
          display: inline-flex;
          align-items: center;
          gap: 6px;
          font-size: 0.84rem;
          font-weight: 700;
          color: var(--forest-700);
          text-decoration: none;
        }
        .ol-card__link:hover { color: var(--accent-text); }

        .ol-modalites {
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 18px;
          margin-block-start: 30px;
        }
        .ol-modalite {
          background: var(--porcelain-0);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          padding: 22px 22px 18px;
        }
        .ol-modalite__icon {
          display: inline-flex;
          align-items: center;
          justify-content: center;
          inline-size: 38px;
          block-size: 38px;
          border-radius: 11px;
          background: var(--forest-800);
          color: var(--saffron-300);
          margin-block-end: 12px;
        }
        .ol-modalite h3 { margin: 0 0 8px; font-size: 1rem; }
        .ol-modalite p {
          margin: 0;
          font-size: 0.9rem;
          line-height: 1.95;
          color: var(--text-muted);
        }
        .ol-apercu {
          margin-block-start: 22px;
          background: var(--forest-900);
          border-radius: var(--radius-l);
          padding: clamp(22px, 3vw, 32px);
        }
        .ol-apercu__title {
          margin: 0 0 16px;
          font-size: 0.9rem;
          color: var(--saffron-300);
          letter-spacing: 0.02em;
        }
        .ol-apercu__list {
          display: grid;
          grid-template-columns: repeat(4, minmax(0, 1fr));
          gap: 18px 22px;
          margin: 0;
        }
        .ol-apercu__list dt {
          font-size: 0.76rem;
          color: var(--inverse-muted);
          margin-block-end: 4px;
        }
        .ol-apercu__list dd {
          margin: 0;
          font-size: 0.95rem;
          font-weight: 700;
          color: var(--inverse-fg-strong);
        }
        .ol-apercu__note {
          margin: 20px 0 0;
          padding-block-start: 16px;
          border-block-start: 1px solid var(--inverse-border);
          font-size: 0.84rem;
          line-height: 1.95;
          color: var(--inverse-muted);
        }

        .ol-demande {
          display: grid;
          grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
          gap: clamp(28px, 4.5vw, 56px);
          align-items: start;
        }
        .ol-demande__lede { max-inline-size: 60ch; }
        .ol-etapes {
          list-style: none;
          margin: 26px 0 0;
          padding: 0;
          display: grid;
          gap: 18px;
          counter-reset: etape;
        }
        .ol-etapes li { display: flex; gap: 14px; align-items: flex-start; }
        .ol-etapes__num {
          flex: none;
          display: inline-flex;
          align-items: center;
          justify-content: center;
          inline-size: 30px;
          block-size: 30px;
          border-radius: 50%;
          border: 1px solid var(--inverse-border);
          color: var(--saffron-300);
          font-size: 0.85rem;
          font-weight: 700;
        }
        .ol-etapes strong { color: var(--inverse-fg-strong); font-size: 0.95rem; }
        .ol-etapes p {
          margin: 4px 0 0;
          font-size: 0.88rem;
          line-height: 1.95;
          color: var(--inverse-muted);
        }
        .ol-demande__card {
          background: rgba(10, 30, 24, 0.6);
          border: 1px solid var(--inverse-border);
          border-radius: var(--radius-l);
          padding: 26px 26px 22px;
        }
        .ol-demande__card h3 { margin: 0 0 14px; font-size: 1rem; color: var(--inverse-fg-strong); }
        .ol-demande__list { margin: 0 0 20px; }
        .ol-demande__list li { color: var(--inverse-muted); font-size: 0.88rem; }
        .ol-demande__hint {
          margin: 14px 0 0;
          font-size: 0.8rem;
          color: var(--inverse-muted);
          line-height: 1.9;
        }

        .ol-trainer {
          display: grid;
          grid-template-columns: minmax(0, 0.75fr) minmax(0, 1.25fr);
          gap: clamp(28px, 4.5vw, 56px);
          align-items: start;
        }
        .ol-trainer__role {
          color: var(--accent-text);
          font-weight: 700;
          font-size: 0.97rem;
          margin: 0 0 18px;
          line-height: 1.9;
        }
        .ol-trainer__bio { max-inline-size: none; }
        .ol-trainer__bio p { color: var(--text-muted); }
        .ol-credentials {
          list-style: none;
          margin: 24px 0 0;
          padding: 22px 0 0;
          border-block-start: 1px solid var(--border);
          display: grid;
          gap: 12px;
        }
        .ol-credentials li {
          display: flex;
          gap: 10px;
          align-items: flex-start;
          font-size: 0.92rem;
          line-height: 1.9;
          color: var(--text-muted);
        }
        .ol-credentials svg { flex: none; margin-block-start: 4px; color: var(--forest-500); }

        .ol-band {
          display: flex;
          flex-wrap: wrap;
          align-items: center;
          justify-content: space-between;
          gap: 24px;
          background: var(--porcelain-100);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          padding: clamp(24px, 3.5vw, 38px);
        }
        .ol-band__text { flex: 1 1 460px; }
        .ol-band__text p {
          margin: 10px 0 0;
          font-size: 0.93rem;
          line-height: 1.95;
          color: var(--text-muted);
          max-inline-size: 62ch;
        }
        .ol-band__actions { display: flex; flex-wrap: wrap; gap: 10px; }

        @media (max-width: 1100px) {
          .ol-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
          .ol-apercu__list { grid-template-columns: repeat(3, minmax(0, 1fr)); }
        }
        @media (max-width: 960px) {
          .ol-hero__grid,
          .ol-programme__grid,
          .ol-demande,
          .ol-trainer { grid-template-columns: 1fr; }
          .ol-hero__card { max-inline-size: 520px; }
          .ol-modalites { grid-template-columns: 1fr; }
          .ol-apercu__list { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        }
        @media (max-width: 700px) {
          .ol-grid { grid-template-columns: 1fr; }
          .ol-hero__facts { grid-template-columns: 1fr 1fr; }
        }
        @media (max-width: 520px) {
          .ol-apercu__list { grid-template-columns: 1fr; }
          .ol-card { padding: 20px 18px 16px; }
          .ol-band { padding: 22px 18px; }
        }
      `}</style>
    </main>
  );
}
