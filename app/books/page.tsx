import Link from "next/link";
import Icon from "@/components/Icon";
import JsonLd from "@/components/JsonLd";
import BooksCatalog from "@/components/BooksCatalog";
import { carteLivre, categorieDeLivre, lireLivresPublies, titreAffichage, urlSlugLivre } from "@/lib/catalog";
import type { CategorieLivreId } from "@/lib/catalog";
import { toman, num } from "@/lib/store";
import { alternates, SITE_URL, titreSeo, descriptionSeo, resumeComplet } from "@/lib/seo";
import { CATEGORIES_LIVRES } from "@/lib/catalog";

/**
 * Page d'accueil de la librairie.
 *
 * Problème traité : 55 cartes affichées d'un bloc → charge visuelle, aucune
 * orientation, difficile de comparer. La page propose désormais :
 *   • un cadrage éditorial court (H1 + chapô + repères) ;
 *   • huit catégories cliquables avec leur nombre de titres ;
 *   • un catalogue filtrable (recherche, niveau, tri) paginé par 12 ;
 *   • un index alphabétique complet, rendu côté serveur, pour que les 55 URL
 *     restent crawlables malgré la pagination côté client ;
 *   • une FAQ balisée (FAQPage) et un maillage vers les cours et ateliers.
 */

export const dynamic = "force-dynamic";

const TITRE = titreSeo("کتاب فرمولاسیون آرایشی و بهداشتی | خرید PDF | زیبولوژی");
const DESCRIPTION = descriptionSeo(
  "۵۹ کتاب تخصصی دربارهٔ فرمولاسیون آرایشی و بهداشتی: امولسیون، مراقبت پوست و مو، صابون و شوینده، مواد اولیه، پایداری و کنترل کیفیت؛ خرید و دانلود فوری PDF.",
);

export const metadata = {
  ...alternates("/books"),
  title: TITRE,
  description: DESCRIPTION,
  openGraph: {
    type: "website",
    locale: "fa_IR",
    url: "/books",
    siteName: "زیبولوژی",
    title: TITRE,
    description: DESCRIPTION,
    images: [{ url: "/images/hero-lab.jpg", width: 1200, height: 630, alt: "کتاب‌های فرمولاسیون آرایشی و بهداشتی" }],
  },
  twitter: {
    card: "summary_large_image",
    title: TITRE,
    description: DESCRIPTION,
    images: ["/images/hero-lab.jpg"],
  },
};

const FAQ = [
  {
    q: "کتاب‌ها چاپی هستند یا PDF؟",
    a: "همهٔ عنوان‌های این صفحه کتاب دیجیتال PDF با کیفیت چاپ هستند. فایل پس از خرید در «کتابخانه من» قرار می‌گیرد و می‌توانید آن را دانلود و در صورت نیاز چاپ کنید.",
  },
  {
    q: "پس از خرید، چگونه به کتاب دسترسی پیدا می‌کنم؟",
    a: "بلافاصله پس از تکمیل خرید، فایل PDF به حساب کاربری شما اضافه می‌شود. دسترسی دائمی است و هر زمان می‌توانید از بخش «کتابخانه من» فایل را دریافت کنید.",
  },
  {
    q: "برای خواندن این کتاب‌ها باید فرمولاتور باشم؟",
    a: "نه. هر کتاب سطح خود را در صفحهٔ معرفی مشخص می‌کند؛ برخی از مبانی شروع می‌شوند و برای تازه‌کارها و دانشجویان نوشته شده‌اند و برخی دیگر برای فرمولاتورها و کارشناسان تحقیق و توسعهٔ باتجربه‌تر مناسب‌اند.",
  },
  {
    q: "آیا کتاب‌ها با دوره‌های آموزشی سایت مرتبط هستند؟",
    a: "بله. در صفحهٔ هر کتاب، دوره‌های ویدیویی مرتبط با همان موضوع و همچنین کارگاه حضوری متناظر پیشنهاد می‌شود تا بتوانید مسیر یادگیری خود را کامل کنید.",
  },
  {
    q: "آیا خرید گروهی یا سازمانی امکان‌پذیر است؟",
    a: "برای خریدهای گروهی، درخواست خود را از صفحهٔ تماس ارسال کنید؛ موضوع، تعداد نفرات و عنوان‌های موردنظر را بنویسید تا شرایط بررسی شود.",
  },
];

const IDS_CATEGORIES = new Set(CATEGORIES_LIVRES.map((c) => c.id));

export default async function BooksPage({
  searchParams,
}: {
  searchParams: Promise<{ cat?: string }>;
}) {
  const { cat } = await searchParams;
  const categorieInitiale =
    cat && IDS_CATEGORIES.has(cat as CategorieLivreId) ? (cat as CategorieLivreId) : undefined;

  const livres = lireLivresPublies();
  const cartes = livres.map(carteLivre);

  const jsonLd = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "CollectionPage",
        url: new URL("/books", SITE_URL).toString(),
        name: "کتاب‌های فرمولاسیون آرایشی و بهداشتی",
        description: DESCRIPTION,
        inLanguage: "fa-IR",
        provider: { "@type": "Organization", name: "زیبولوژی", url: SITE_URL },
        mainEntity: {
          "@type": "ItemList",
          numberOfItems: livres.length,
          itemListElement: livres.map((l, i) => ({
            "@type": "ListItem",
            position: i + 1,
            item: {
              "@type": "Book",
              name: titreAffichage(l),
              url: new URL(`/books/${urlSlugLivre(l)}`, SITE_URL).toString(),
              description: descriptionSeo(resumeComplet(l.resume, l.description)),
              inLanguage: "fa-IR",
              bookFormat: "https://schema.org/EBook",
              numberOfPages: l.pages,
            },
          })),
        },
      },
      {
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: "خانه", item: new URL("/", SITE_URL).toString() },
          { "@type": "ListItem", position: 2, name: "کتاب‌ها", item: new URL("/books", SITE_URL).toString() },
        ],
      },
      {
        "@type": "FAQPage",
        mainEntity: FAQ.map((f) => ({
          "@type": "Question",
          name: f.q,
          acceptedAnswer: { "@type": "Answer", text: f.a },
        })),
      },
    ],
  };

  return (
    <main>
      <JsonLd data={jsonLd} />

      {/* ------------------------------------------------------------------ */}
      {/* En-tête éditorial                                                   */}
      {/* ------------------------------------------------------------------ */}
      <section className="page-hero">
        <div className="container page-hero__row">
          <div>
            <nav className="books-breadcrumb" aria-label="مسیر صفحه">
              <Link href="/">خانه</Link>
              <span aria-hidden="true"> / </span>
              <span>کتاب‌ها</span>
            </nav>
            <p className="eyebrow">کتابخانهٔ تخصصی</p>
            <h1 style={{ marginBottom: 12 }}>کتاب‌های فرمولاسیون آرایشی و بهداشتی</h1>
            <p className="lede">
              {num(livres.length)} کتاب دیجیتال برای کسانی که می‌خواهند فرمولاسیون محصولات آرایشی،
              مراقبت پوست و مو و محصولات بهداشتی را از مبانی تا اجرای آزمایشگاهی یاد بگیرند. هر کتاب
              سطح، مخاطب و فهرست مطالب مشخص خود را دارد؛ دسته‌بندی زیر کمک می‌کند سریع‌تر عنوان مناسب
              را پیدا کنید.
            </p>
          </div>
          <div className="books-hero-stats">
            <div>
              <strong>{num(livres.length)}</strong>
              <span>عنوان PDF</span>
            </div>
            <div>
              <strong>{num(CATEGORIES_LIVRES.length)}</strong>
              <span>دستهٔ موضوعی</span>
            </div>
            <div>
              <strong>دائمی</strong>
              <span>دسترسی به فایل</span>
            </div>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* Catalogue                                                           */}
      {/* ------------------------------------------------------------------ */}
      <section className="section" id="catalogue" style={{ scrollMarginTop: 90 }}>
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">کتابخانه</p>
              <h2 style={{ margin: 0 }}>کتاب مناسب موضوع خود را پیدا کنید</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>
              ابتدا دسته را انتخاب کنید یا موضوع را جست‌وجو کنید. صفحهٔ هر کتاب شامل خلاصه، فهرست
              کامل مطالب، سطح پیشنهادی و بخشی از متن برای مطالعهٔ پیش از خرید است.
            </p>
          </div>

          <BooksCatalog livres={cartes} categorieInitiale={categorieInitiale} />
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* Réassurance                                                         */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--tight">
        <div className="container">
          <div className="books-trust">
            {[
              { i: "zap" as const, t: "دانلود فوری", d: "فایل پس از خرید، در همان لحظه در کتابخانهٔ شما" },
              { i: "infinity" as const, t: "دسترسی دائمی", d: "هر زمان، بدون محدودیت دانلود" },
              { i: "lock" as const, t: "پرداخت و دانلود امن", d: "فایل‌ها فقط برای خریدار قابل دریافت‌اند" },
              { i: "file-text" as const, t: "PDF قابل چاپ", d: "کیفیت مناسب مطالعهٔ دیجیتال و چاپ" },
            ].map((x) => (
              <div key={x.t} className="books-trust__item">
                <span className="feature-icon" aria-hidden="true">
                  <Icon name={x.i} size={20} />
                </span>
                <div>
                  <strong>{x.t}</strong>
                  <span className="meta">{x.d}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* Guide de choix                                                      */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--cream">
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">راهنمای انتخاب</p>
              <h2 style={{ margin: 0 }}>چطور کتاب مناسب را انتخاب کنیم؟</h2>
            </div>
            <p className="lede" style={{ margin: 0 }}>
              سه پرسش کوتاه، انتخاب را ساده می‌کند؛ اگر همچنان تردید داشتید، از صفحهٔ تماس بپرسید.
            </p>
          </div>
          <div className="grid grid--3 grid--loose">
            {[
              {
                n: "۱",
                t: "از مسئلهٔ خود شروع کنید",
                d: "اگر مسئلهٔ عملی دارید (مثلاً جدا شدن فاز کرم یا کف کم شامپو)، کتابی را انتخاب کنید که همان موضوع را مستقیم بررسی می‌کند.",
              },
              {
                n: "۲",
                t: "سطح را با تجربهٔ خود مقایسه کنید",
                d: "در هر کارت، سطح کتاب مشخص شده است. اگر تازه شروع کرده‌اید، از عنوان‌های مقدماتی و مبانی فرمولاسیون آغاز کنید.",
              },
              {
                n: "۳",
                t: "فهرست مطالب را ببینید",
                d: "در صفحهٔ هر کتاب، فهرست کامل و بخشی از متن قابل مطالعه است تا پیش از خرید بدانید چه چیزی دریافت می‌کنید.",
              },
            ].map((item) => (
              <article key={item.n} className="feature-card">
                <span className="books-guide-n" aria-hidden="true">
                  {item.n}
                </span>
                <h3>{item.t}</h3>
                <p>{item.d}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* FAQ                                                                 */}
      {/* ------------------------------------------------------------------ */}
      <section className="section">
        <div className="container" style={{ maxWidth: 900 }}>
          <div className="section-head">
            <div>
              <p className="eyebrow">پرسش‌های متداول</p>
              <h2 style={{ margin: 0 }}>پیش از خرید کتاب</h2>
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

      {/* ------------------------------------------------------------------ */}
      {/* Index complet (crawlable)                                           */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--tight" aria-labelledby="index-titre">
        <div className="container">
          <div className="books-index">
            <div>
              <h2 id="index-titre" style={{ fontSize: "1.25rem", marginBlockEnd: 8 }}>
                فهرست کامل کتاب‌ها
              </h2>
              <p className="meta" style={{ margin: 0 }}>
                {num(livres.length)} عنوان، به ترتیب الفبا — مناسب برای مرور سریع و مقایسهٔ عنوان‌ها.
              </p>
            </div>
            <ul>
              {livres.map((l) => (
                <li key={l.slug}>
                  <Link href={`/books/${urlSlugLivre(l)}`}>{titreAffichage(l)}</Link>
                  <span className="meta">{categorieDeLivre(l).titre}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* CTA                                                                 */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--tight">
        <div className="container">
          <div className="cta-band">
            <div>
              <p className="eyebrow" style={{ color: "var(--saffron-300)" }}>
                مکمل مطالعه
              </p>
              <h2>کتاب را با دوره و کارگاه کامل کنید</h2>
              <p>
                برای هر موضوع، دورهٔ ویدیویی و کارگاه حضوری متناظر وجود دارد. اگر مطمئن نیستید از کجا
                شروع کنید، مسیر پیشنهادی را از ما بپرسید.
              </p>
            </div>
            <div className="cta-actions">
              <Link href="/video-cosmetic-formulation-courses" className="btn btn--gold">
                ۳۱ دورهٔ ویدیویی
              </Link>
              <Link href="/in-person-cosmetic-formulation-workshops" className="btn--outline-light">
                کارگاه‌های حضوری
              </Link>
            </div>
          </div>
        </div>
      </section>

      <style>{`
        .books-breadcrumb {
          display: flex;
          gap: 6px;
          align-items: center;
          font-size: 0.85rem;
          color: var(--text-muted);
          margin-block-end: 14px;
        }
        .books-breadcrumb a { color: var(--text-muted); }
        .books-breadcrumb a:hover { color: var(--link); }

        .books-hero-stats {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 1px;
          background: var(--border);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          overflow: hidden;
          min-inline-size: 300px;
        }
        .books-hero-stats > div {
          background: var(--surface);
          padding: 16px 18px;
          display: grid;
          gap: 2px;
        }
        .books-hero-stats strong {
          font-size: 1.2rem;
          font-weight: 800;
          color: var(--forest-700);
          font-variant-numeric: tabular-nums;
          line-height: 1.4;
        }
        .books-hero-stats span { font-size: 0.76rem; color: var(--text-muted); }

        .books-trust {
          display: grid;
          grid-template-columns: repeat(4, minmax(0, 1fr));
          gap: 18px;
          padding: 22px 26px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
        }
        .books-trust__item { display: flex; gap: 12px; align-items: center; }
        .books-trust__item .feature-icon { margin: 0; inline-size: 40px; block-size: 40px; }
        .books-trust__item strong { display: block; font-size: 0.92rem; }
        .books-trust__item .meta { font-size: 0.78rem; line-height: 1.7; }

        .books-guide-n {
          display: inline-grid;
          place-items: center;
          inline-size: 38px;
          block-size: 38px;
          border-radius: 10px;
          background: var(--forest-900);
          color: var(--saffron-300);
          font-weight: 800;
          margin-block-end: 14px;
        }

        .books-index {
          display: grid;
          grid-template-columns: minmax(0, 0.7fr) minmax(0, 1.3fr);
          gap: clamp(20px, 4vw, 48px);
          align-items: start;
          padding: clamp(22px, 3vw, 32px);
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
        }
        .books-index ul {
          list-style: none;
          margin: 0;
          padding: 0;
          columns: 2;
          column-gap: 28px;
        }
        .books-index li {
          break-inside: avoid;
          padding-block: 6px;
          border-block-end: 1px solid var(--border);
          display: flex;
          flex-direction: column;
          gap: 1px;
        }
        .books-index a {
          font-size: 0.88rem;
          font-weight: 700;
          color: var(--text);
          line-height: 1.8;
        }
        .books-index a:hover { color: var(--link); }
        .books-index .meta { font-size: 0.72rem; }

        @media (max-width: 960px) {
          .books-trust { grid-template-columns: repeat(2, minmax(0, 1fr)); }
          .books-index { grid-template-columns: 1fr; }
          .books-hero-stats { min-inline-size: 0; }
        }
        @media (max-width: 640px) {
          .books-trust { grid-template-columns: 1fr; }
          .books-index ul { columns: 1; }
          .page-hero__row { align-items: stretch; }
        }
      `}</style>
    </main>
  );
}
