import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";
import { lireLivresPublies } from "@/lib/catalog";
import { toman, num } from "@/lib/store";

export const dynamic = "force-dynamic";

export const metadata = {
  title: "فروشگاه کتاب دیجیتال — کاسمتیک‌پرو",
  description: "کتاب‌های دیجیتال فرمولاسیون آرایشی: خرید فوری، دانلود نامحدود، دسترسی دائمی.",
};

export default function BooksPage() {
  const livres = lireLivresPublies();

  return (
    <main>
      <section className="section section--tight">
        <div className="container">
          <p className="eyebrow">فروشگاه کتاب</p>
          <h1 style={{ fontSize: "2.25rem" }}>کتاب‌های دیجیتال</h1>
          <p className="lede">
            کتاب‌هایی که در آزمایشگاه نوشته شده‌اند: روش کار، پروتکل‌ها و فایل‌های آماده چاپ.
            بلافاصله پس از خرید، در «کتابخانه من» قابل دانلود می‌شوند.
          </p>
        </div>
      </section>

      <section className="section" style={{ paddingTop: 20 }}>
        <div className="container">
          <div className="grid grid--3">
            {livres.map((l) => (
              <Link key={l.slug} href={"/books/" + l.slug} className="card" style={{ textDecoration: "none", color: "inherit" }}>
                <div style={{ background: "#2b2118", height: 210, overflow: "hidden" }}>
                  <BookCover titre={l.titre} auteur={l.auteur} couleur={l.couleur} image={l.couverture} ratio="bandeau" />
                </div>
                <div className="card-body">
                  <h2 className="card-title">{l.titre}</h2>
                  <p className="card-sub">{l.sousTitre}</p>
                  <p className="card-text">{l.resume}</p>
                  <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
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
            <p className="muted">به‌زودی کتاب‌های جدید اضافه می‌شوند.</p>
          )}

          <div
            style={{
              marginTop: 44,
              background: "var(--cream)",
              border: "1px solid var(--line)",
              borderRadius: 16,
              padding: "28px 32px",
              display: "flex",
              flexWrap: "wrap",
              gap: 22,
              justifyContent: "space-around",
            }}
          >
            {[
              { i: "zap" as const, t: "خرید فوری", d: "دانلود بلافاصله پس از خرید" },
              { i: "infinity" as const, t: "دسترسی دائمی", d: "کتابخانه شخصی شما، برای همیشه" },
              { i: "lock" as const, t: "دانلود امن", d: "فایل‌ها فقط برای خریدار قابل دریافت‌اند" },
            ].map((x) => (
              <div key={x.t} style={{ display: "flex", gap: 12, alignItems: "center", minWidth: 220 }}>
                <span style={{ color: "var(--pine)", display: "inline-flex" }}><Icon name={x.i} size={26} /></span>
                <div>
                  <strong style={{ display: "block", fontSize: "0.98rem" }}>{x.t}</strong>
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
