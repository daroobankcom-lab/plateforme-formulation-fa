import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";
import { lireLivresPublies, urlSlugLivre } from "@/lib/catalog";
import { toman, num } from "@/lib/store";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL, descriptionSeo, resumeComplet } from "@/lib/seo";

export const dynamic = "force-dynamic";

export const metadata = {
  ...alternates("/books"),
  title: "کتاب فرمولاسیون آرایشی و بهداشتی | کاسمتیک‌پرو",
  description: "مجموعه ۵۵ کتاب دیجیتال PDF درباره فرمولاسیون محصولات آرایشی، مراقبت پوست و مو، مواد اولیه، صابون‌سازی، ایمنی و آزمون پایداری.",
};

export default function BooksPage() {
  const livres = lireLivresPublies();

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    name: "کتاب‌های فرمولاسیون آرایشی و بهداشتی",
    url: new URL("/books", SITE_URL).toString(),
    inLanguage: "fa-IR",
    mainEntity: {
      "@type": "ItemList",
      numberOfItems: livres.length,
      itemListElement: livres.map((l, i) => ({
        "@type": "ListItem",
        position: i + 1,
        item: {
          "@type": "Book",
          name: l.titre,
          url: new URL(`/books/${urlSlugLivre(l)}`, SITE_URL).toString(),
          description: descriptionSeo(resumeComplet(l.resume, l.description)),
          inLanguage: "fa-IR",
        },
      })),
    },
  };

  return (
    <main>
      <JsonLd data={jsonLd} />
      <section className="page-hero">
        <div className="container page-hero__row">
          <div>
            <p className="eyebrow">فروشگاه کتاب</p>
            <h1 style={{ marginBottom: 10 }}>کتاب‌های فرمولاسیون آرایشی و بهداشتی</h1>
            <p className="lede">
              ۵۵ کتاب دیجیتال درباره فرمولاسیون محصولات پوست و مو، شوینده‌ها، صابون، مواد اولیه،
              نگهدارنده‌ها و کنترل کیفیت. در صفحه هر عنوان، موضوع، فهرست و مشخصات فایل PDF را بررسی کنید.
            </p>
          </div>
          <span className="pill">{num(livres.length)} عنوان منتشرشده</span>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <div className="grid grid--3 grid--loose">
            {livres.map((l) => (
              <Link key={l.slug} href={"/books/" + urlSlugLivre(l)} className="card" style={{ textDecoration: "none", color: "inherit" }}>
                <div style={{ background: "var(--espresso)", minHeight: 210, overflow: "hidden" }}>
                  <BookCover titre={l.titre} auteur={l.auteur} couleur={l.couleur} image={l.couverture} ratio="bandeau" />
                </div>
                <div className="card-body">
                  <h2 className="card-title">{l.titre}</h2>
                  <p className="card-sub">{l.sousTitre}</p>
                  <p className="card-text">{resumeComplet(l.resume, l.description)}</p>
                  <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", gap: 10 }}>
                    <span className="price">{toman(l.prix)}</span>
                    <span className="meta">
                      {num(l.pages)} صفحه · {l.format}
                    </span>
                  </div>
                </div>
              </Link>
            ))}
          </div>

          {livres.length === 0 && (
            <div className="empty-box">
              <p className="muted" style={{ margin: 0 }}>به‌زودی کتاب‌های جدید اضافه می‌شوند.</p>
            </div>
          )}

          <div className="panel panel--tint" style={{ marginTop: 44, display: "flex", flexWrap: "wrap", gap: 26, justifyContent: "space-around" }}>
            {[
              { i: "zap", t: "خرید فوری", d: "دانلود بلافاصله پس از خرید" },
              { i: "infinity", t: "دسترسی دائمی", d: "کتابخانه شخصی شما، برای همیشه" },
              { i: "lock", t: "دانلود امن", d: "فایل‌ها فقط برای خریدار قابل دریافت‌اند" },
            ].map((x) => (
              <div key={x.t} style={{ display: "flex", gap: 12, alignItems: "center", minWidth: 220 }}>
                <span className="feature-icon" style={{ margin: 0 }} aria-hidden="true">
                  <Icon name={x.i as "zap"} size={20} />
                </span>
                <div>
                  <strong style={{ display: "block", fontSize: "0.95rem" }}>{x.t}</strong>
                  <span className="meta">{x.d}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
