import Link from "next/link";
import { notFound } from "next/navigation";
import { cookies } from "next/headers";
import BookCover from "@/components/BookCover";
import Acheter from "@/components/Acheter";
import { lireLivre, lireLivresPublies } from "@/lib/catalog";
import { toman, num, dateFa } from "@/lib/store";
import { verifierJeton } from "@/lib/auth";
import { possede } from "@/lib/purchase";
import JsonLd from "@/components/JsonLd";
import { alternates } from "@/lib/seo";

export const dynamic = "force-dynamic";

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props) {
  const { slug } = await params;
  const livre = lireLivre(slug);
  return {
    title: (livre ? livre.titre + " — " : "") + "کتاب‌ها",
    description: livre?.resume,
    ...alternates(`/books/${slug}`),
  };
}

export default async function BookDetailPage({ params }: Props) {
  const { slug } = await params;
  const livre = lireLivre(slug);
  if (!livre || !livre.publie) notFound();

  const jar = await cookies();
  const email = verifierJeton(jar.get("auth_token")?.value);
  const dejaAchete = email ? possede(email, "book", livre.slug) : false;

  const autres = lireLivresPublies()
    .filter((l) => l.slug !== livre.slug)
    .slice(0, 2);

  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";
  const urlLivre = `${siteUrl}/books/${livre.slug}`;

  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "Book",
          name: livre.titre,
          description: livre.resume,
          url: urlLivre,
          inLanguage: "fa",
          bookFormat: "https://schema.org/EBook",
          numberOfPages: livre.pages,
          author: { "@type": "Organization", name: livre.auteur },
          publisher: { "@type": "Organization", name: "کاسمتیک‌پرو", url: siteUrl },
          offers: {
            "@type": "Offer",
            price: livre.prix,
            priceCurrency: "IRR",
            url: urlLivre,
            availability: "https://schema.org/InStock",
          },
        }}
      />
      <section className="section section--tight">
        <div className="container">
          <p style={{ fontSize: "0.88rem", color: "var(--mut)", marginBottom: 20 }}>
            <Link href="/books">کتاب‌ها</Link>
            <span aria-hidden="true"> / </span>
            <span>{livre.titre}</span>
          </p>

          <div style={{ display: "grid", gridTemplateColumns: "minmax(240px, 330px) 1fr", gap: 44, alignItems: "start" }} className="livre-fiche">
            <div
              style={{
                borderRadius: 12,
                overflow: "hidden",
                border: "1px solid var(--line)",
                boxShadow: "var(--shadow-l)",
                background: "#2b2118",
              }}
            >
              <BookCover titre={livre.titre} auteur={livre.auteur} couleur={livre.couleur} image={livre.couverture} />
            </div>

            <div>
              <span className="badge" style={{ marginBottom: 12 }}>
                کتاب دیجیتال · {livre.format}
              </span>
              <h1 style={{ fontSize: "2.1rem", lineHeight: 1.5 }}>{livre.titre}</h1>
              <p style={{ fontSize: "1.12rem", color: "var(--mut)", margin: "0 0 10px" }}>{livre.sousTitre}</p>
              <p className="meta" style={{ margin: "0 0 22px" }}>
                نویسنده: <strong style={{ color: "var(--pine-d)" }}>{livre.auteur}</strong> · {num(livre.pages)} صفحه
              </p>

              <p style={{ fontSize: "1.05rem", lineHeight: 2.1, maxWidth: 640 }}>{livre.resume}</p>

              {dejaAchete ? (
                <div
                  style={{
                    background: "var(--white)",
                    border: "1px solid var(--pine-l)",
                    borderRadius: 14,
                    padding: "20px 24px",
                    maxWidth: 520,
                    marginTop: 22,
                  }}
                >
                  <p style={{ margin: "0 0 12px", color: "var(--pine)", fontWeight: 800 }}>
                    ✓ این کتاب در کتابخانه شماست
                  </p>
                  <Link href="/account" className="btn btn--primary">
                    رفتن به کتابخانه من ←
                  </Link>
                </div>
              ) : (
                <div
                  style={{
                    background: "var(--white)",
                    border: "1px solid var(--line)",
                    borderRadius: 14,
                    padding: "22px 26px",
                    maxWidth: 520,
                    marginTop: 22,
                    boxShadow: "var(--shadow)",
                  }}
                >
                  <div style={{ display: "flex", alignItems: "baseline", justifyContent: "space-between", gap: 14, marginBottom: 14 }}>
                    <span className="price price--lg">{toman(livre.prix)}</span>
                    <span className="meta">خرید امن · دانلود فوری</span>
                  </div>
                  <Acheter type="book" slug={livre.slug} titre={livre.titre} />
                  <p className="meta" style={{ margin: "12px 0 0", lineHeight: 1.8 }}>
                    کتاب پس از خرید به «کتابخانه من» اضافه می‌شود و برای همیشه قابل دانلود است.
                  </p>
                </div>
              )}

              <div style={{ marginTop: 36, maxWidth: 680 }}>
                <h2 style={{ fontSize: "1.35rem" }}>درباره این کتاب</h2>
                {livre.description.split("\n\n").map((p, i) => (
                  <p key={i} style={{ lineHeight: 2.1, margin: "0 0 14px" }}>
                    {p}
                  </p>
                ))}
              </div>

              {livre.sommaire.length > 0 && (
                <div
                  style={{
                    marginTop: 24,
                    background: "var(--cream)",
                    border: "1px solid var(--line)",
                    borderRadius: 12,
                    padding: "22px 26px",
                    maxWidth: 680,
                  }}
                >
                  <h2 style={{ fontSize: "1.15rem", marginBottom: 12 }}>آنچه در کتاب می‌خوانید</h2>
                  <ul style={{ margin: 0, padding: 0, listStyle: "none" }}>
                    {livre.sommaire.map((s, i) => (
                      <li
                        key={i}
                        style={{
                          display: "flex",
                          gap: 10,
                          padding: "8px 0",
                          borderBottom: i < livre.sommaire.length - 1 ? "1px solid var(--line)" : "none",
                          fontSize: "0.96rem",
                          lineHeight: 1.9,
                        }}
                      >
                        <span style={{ color: "var(--brass-d)", fontWeight: 800 }}>✓</span>
                        <span>{s}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          </div>

          {autres.length > 0 && (
            <div style={{ marginTop: 56 }}>
              <h2 style={{ fontSize: "1.35rem", marginBottom: 18 }}>کتاب‌های دیگر</h2>
              <div className="grid grid--2">
                {autres.map((l) => (
                  <Link
                    key={l.slug}
                    href={"/books/" + l.slug}
                    className="card"
                    style={{ flexDirection: "row", textDecoration: "none", color: "inherit", alignItems: "stretch" }}
                  >
                    <div style={{ width: 120, flex: "none", background: "#2b2118", overflow: "hidden" }}>
                      <BookCover titre={l.titre} auteur={l.auteur} couleur={l.couleur} image={l.couverture} ratio="bandeau" />
                    </div>
                    <div className="card-body" style={{ justifyContent: "center" }}>
                      <strong style={{ fontFamily: "var(--serif)", fontSize: "1.05rem", display: "block", marginBottom: 6 }}>
                        {l.titre}
                      </strong>
                      <span className="price">{toman(l.prix)}</span>
                    </div>
                  </Link>
                ))}
              </div>
            </div>
          )}
        </div>
      </section>

      <style>{`@media (max-width: 880px){.livre-fiche{grid-template-columns:1fr !important}}`}</style>
    </main>
  );
}
