import Link from "next/link";
import { lireCours } from "@/lib/catalog";
import { toman, num } from "@/lib/store";

export const dynamic = "force-dynamic";

export const metadata = {
  title: "دوره‌ها — آموزش فرمولاسیون آرایشی و بهداشتی",
  description: "کاتالوگ کامل دوره‌های تخصصی فرمولاسیون؛ از مبانی تا پایداری پیشرفته.",
};

const TEINTES: Record<string, string> = {
  pin: "#E4EFE7",
  laiton: "#F6EBD6",
  argile: "#F8E7DD",
  prune: "#EFE2EE",
  sauge: "#E7F0E8",
  encre: "#E6EAEA",
};

export default function CoursesPage() {
  const cours = lireCours();

  return (
    <main>
      <section className="section section--tight">
        <div className="container">
          <p className="eyebrow">کاتالوگ آموزشی</p>
          <h1 style={{ fontSize: "2.25rem" }}>دوره‌های فرمولاسیون</h1>
          <p className="lede">
            هر دوره با هدف مشخصی طراحی شده: در پایان، محصول واقعی بسازید و فرمول آن را مستند کنید.
            {num(cours.length)} دوره فعال در سه سطح آموزشی.
          </p>
        </div>
      </section>

      <section className="section" style={{ paddingTop: 20 }}>
        <div className="container">
          <div className="grid grid--3">
            {cours.map((c) => (
              <Link key={c.slug} href={"/courses/" + c.slug} className="card" style={{ textDecoration: "none", color: "inherit" }}>
                <div
                  style={{
                    height: 160,
                    background: TEINTES[c.couleur] || "#E4EFE7",
                    display: "grid",
                    placeItems: "center",
                  }}
                >
                  <span style={{ fontSize: "2.6rem" }}>⚗️</span>
                </div>
                <div className="card-body">
                  <div style={{ display: "flex", gap: 8, marginBottom: 12, flexWrap: "wrap" }}>
                    <span className="badge">{c.niveau}</span>
                    <span className="badge badge--line">
                      {num(c.seances)} جلسه · {num(c.dureeHeures)} ساعت
                    </span>
                  </div>
                  <h2 className="card-title">{c.titre}</h2>
                  <p className="card-sub">{c.sousTitre}</p>
                  <p className="card-text">{c.resume}</p>
                  <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                    <span className="price">{toman(c.prix)}</span>
                    <span className="btn btn--ghost btn--sm">مشاهده دوره ←</span>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
