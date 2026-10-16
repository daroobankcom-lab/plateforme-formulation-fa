import Link from "next/link";
import { lireArticles } from "@/lib/catalog";
import { dateFa } from "@/lib/store";
import { alternates } from "@/lib/seo";

export const dynamic = "force-dynamic";

export const metadata = {
  ...alternates("/blog"),
  title: "وبلاگ آموزشی — فرمولاسیون آرایشی",
  description: "مقالات آموزشی فرمولاسیون آرایشی: امولسیون‌ها، نگهدارنده‌ها، مواد اولیه و تجربه‌های آزمایشگاهی.",
};

export default function BlogPage() {
  const articles = lireArticles();

  return (
    <main>
      <section className="section section--tight">
        <div className="container">
          <p className="eyebrow">وبلاگ آموزشی</p>
          <h1 style={{ fontSize: "2.25rem" }}>مقالات و تجربه‌های آزمایشگاهی</h1>
          <p className="lede">
            نوشته‌هایی کوتاه و مفید از دل کار واقعی؛ برای فرمولیست‌هایی که می‌خواهند عمیق‌تر یاد بگیرند.
          </p>
        </div>
      </section>

      <section className="section" style={{ paddingTop: 20 }}>
        <div className="container">
          <div className="grid grid--3">
            {articles.map((a) => (
              <Link key={a.slug} href={"/blog/" + a.slug} className="card" style={{ textDecoration: "none", color: "inherit" }}>
                <div
                  style={{
                    height: 120,
                    background: "linear-gradient(135deg, var(--pine-l), var(--cream))",
                    display: "grid",
                    placeItems: "center",
                  }}
                >
                  <span style={{ fontSize: "2.1rem" }}>📝</span>
                </div>
                <div className="card-body">
                  <div style={{ display: "flex", gap: 8, marginBottom: 10, flexWrap: "wrap" }}>
                    <span className="badge badge--pine">{a.categorie}</span>
                    <span className="badge badge--line">{dateFa(a.date)}</span>
                  </div>
                  <h2 className="card-title">{a.titre}</h2>
                  <p className="card-text">{a.extrait}</p>
                  <span style={{ color: "var(--pine)", fontWeight: 800, fontSize: "0.9rem" }}>ادامه مطلب ←</span>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
