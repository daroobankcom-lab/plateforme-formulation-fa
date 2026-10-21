import Link from "next/link";
import { notFound } from "next/navigation";
import { cookies } from "next/headers";
import BookCover from "@/components/BookCover";
import AjouterPanier from "@/components/AjouterPanier";
import { lireLivre, lireLivresPublies } from "@/lib/catalog";
import { toman, num } from "@/lib/store";
import { verifierJeton } from "@/lib/auth";
import { possede } from "@/lib/purchase";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL, titreSeoMarque, descriptionSeo, resumeComplet, offreCatalogue } from "@/lib/seo";
import fs from "fs";
import path from "path";

export const dynamic = "force-dynamic";

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props) {
  const { slug } = await params;
  const livre = lireLivre(slug);
  // Les 8 résumés coupés à la génération (« … ») sont remplacés par la
  // description éditoriale complète : plus aucune meta description tronquée.
  const source = livre && /…$/.test((livre.resume ?? "").trim()) ? livre.description : livre?.resume;
  return {
    title: titreSeoMarque(livre?.titre, "کاسمتیک‌پرو"),
    description: descriptionSeo(source),
    ...alternates(`/books/${slug}`),
  };
}

// Lire l'aperçu du livre (premiers chapitres)
function lireApercu(slug: string): string | null {
  const livresDir = path.join(process.cwd(), "content", "livres", slug);
  const chapitresDir = path.join(livresDir, "chapitres");
  
  if (!fs.existsSync(chapitresDir)) return null;
  
  try {
    const fichiers = fs.readdirSync(chapitresDir)
      .filter(f => f.endsWith(".md"))
      .sort()
      .slice(0, 3); // Premiers 3 chapitres pour l'aperçu
    
    let contenu = "";
    for (const fichier of fichiers) {
      const chemin = path.join(chapitresDir, fichier);
      const texte = fs.readFileSync(chemin, "utf8").replace(/^\uFEFF/, "");
      contenu += texte + "\n\n---\n\n";
    }
    
    return contenu.substring(0, 8000); // Limiter à ~10 pages
  } catch {
    return null;
  }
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
    .slice(0, 4);

  const apercu = lireApercu(slug);
  const resume = resumeComplet(livre.resume, livre.description);
  const urlLivre = new URL(`/books/${livre.slug}`, SITE_URL).toString();
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "Book",
    name: livre.titre,
    description: resume,
    url: urlLivre,
    inLanguage: "fa-IR",
    bookFormat: "https://schema.org/EBook",
    numberOfPages: livre.pages,
    author: { "@type": "Organization", name: livre.auteur },
    publisher: { "@type": "Organization", name: "کاسمتیک‌پرو", url: SITE_URL },
    offers: offreCatalogue(livre.prix, urlLivre),
  };

  return (
    <main className="detail-page">
      <JsonLd data={jsonLd} />
      <section className="section section--tight">
        <div className="container">
          {/* Fil d'Ariane */}
          <p style={{ fontSize: "0.88rem", color: "var(--mut)", marginBottom: 20 }}>
            <Link href="/books">کتاب‌ها</Link>
            <span aria-hidden="true"> / </span>
            <span>{livre.titre}</span>
          </p>

          {/* En-tête avec couverture et infos principales */}
          <div style={{ display: "grid", gridTemplateColumns: "minmax(280px, 380px) 1fr", gap: 48, alignItems: "start", marginBottom: 48 }} className="livre-fiche">
            {/* Couverture */}
            <div>
              <div
                style={{
                  borderRadius: 16,
                  overflow: "hidden",
                  border: "1px solid var(--line)",
                  boxShadow: "var(--shadow-l)",
                  background: "var(--espresso)",
                  marginBottom: 20,
                }}
              >
                <BookCover titre={livre.titre} auteur={livre.auteur} couleur={livre.couleur} image={livre.couverture} />
              </div>
              
              {/* Prix et achat */}
              {!dejaAchete && (
                <div
                  style={{
                    background: "var(--white)",
                    border: "1px solid var(--line)",
                    borderRadius: 14,
                    padding: "24px",
                    boxShadow: "var(--shadow)",
                  }}
                >
                  <div style={{ display: "flex", alignItems: "baseline", justifyContent: "space-between", gap: 14, marginBottom: 16 }}>
                    <span className="price price--lg">{toman(livre.prix)}</span>
                    <span className="meta">دانلود فوری PDF</span>
                  </div>
                  <AjouterPanier type="book" slug={livre.slug} titre={livre.titre} />
                  <p className="meta" style={{ margin: "14px 0 0", lineHeight: 1.9, fontSize: "0.85rem" }}>
                    پس از خرید، فایل PDF کامل کتاب به «کتابخانه من» اضافه می‌شود و برای همیشه قابل دانلود است.
                  </p>
                </div>
              )}

              {dejaAchete && (
                <div
                  style={{
                    background: "var(--white)",
                    border: "2px solid var(--pine-l)",
                    borderRadius: 14,
                    padding: "24px",
                  }}
                >
                  <p style={{ margin: "0 0 14px", color: "var(--pine)", fontWeight: 800, fontSize: "1.05rem" }}>
                    ✓ این کتاب در کتابخانه شماست
                  </p>
                  <Link href="/account" className="btn btn--primary btn--block">
                    رفتن به کتابخانه من ←
                  </Link>
                </div>
              )}
            </div>

            {/* Informations principales */}
            <div>
              <span className="badge" style={{ marginBottom: 14, fontSize: "0.82rem" }}>
                کتاب دیجیتال · {livre.format} · {num(livre.pages)} صفحه
              </span>
              <h1 style={{ fontSize: "2.4rem", lineHeight: 1.4, marginBottom: 12 }}>{livre.titre}</h1>
              <p style={{ fontSize: "1.2rem", color: "var(--mut)", margin: "0 0 14px", lineHeight: 1.8 }}>{livre.sousTitre}</p>
              <p className="meta" style={{ margin: "0 0 28px", fontSize: "0.95rem" }}>
                نویسنده: <strong style={{ color: "var(--pine-d)" }}>{livre.auteur}</strong>
              </p>

              {/* Résumé */}
              <div style={{ background: "var(--cream)", border: "1px solid var(--line)", borderRadius: 12, padding: "24px 28px", marginBottom: 32 }}>
                <h2 style={{ fontSize: "1.25rem", marginBottom: 14 }}>خلاصه کتاب</h2>
                <p style={{ fontSize: "1.05rem", lineHeight: 2.2, margin: 0, color: "var(--ink)" }}>{resume}</p>
              </div>

              {/* Description détaillée */}
              <div style={{ marginBottom: 36 }}>
                <h2 style={{ fontSize: "1.35rem", marginBottom: 18 }}>درباره این کتاب</h2>
                {livre.description.split("\n\n").map((p, i) => (
                  <p key={i} style={{ lineHeight: 2.2, margin: "0 0 16px", fontSize: "1.02rem" }}>
                    {p}
                  </p>
                ))}
              </div>

              {/* Caractéristiques */}
              <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: 16, marginBottom: 36 }}>
                <div style={{ background: "var(--white)", border: "1px solid var(--line)", borderRadius: 10, padding: "18px" }}>
                  <span className="meta" style={{ display: "block", marginBottom: 6, fontSize: "0.82rem" }}>فرمت</span>
                  <strong style={{ fontSize: "1.05rem" }}>PDF قابل چاپ</strong>
                </div>
                <div style={{ background: "var(--white)", border: "1px solid var(--line)", borderRadius: 10, padding: "18px" }}>
                  <span className="meta" style={{ display: "block", marginBottom: 6, fontSize: "0.82rem" }}>تعداد صفحات</span>
                  <strong style={{ fontSize: "1.05rem" }}>{num(livre.pages)} صفحه</strong>
                </div>
                <div style={{ background: "var(--white)", border: "1px solid var(--line)", borderRadius: 10, padding: "18px" }}>
                  <span className="meta" style={{ display: "block", marginBottom: 6, fontSize: "0.82rem" }}>دسترسی</span>
                  <strong style={{ fontSize: "1.05rem" }}>دائمی و نامحدود</strong>
                </div>
              </div>
            </div>
          </div>

          {/* Sommaire */}
          {livre.sommaire.length > 0 && (
            <div
              style={{
                background: "var(--white)",
                border: "1px solid var(--line)",
                borderRadius: 16,
                padding: "32px 36px",
                marginBottom: 48,
              }}
            >
              <h2 style={{ fontSize: "1.45rem", marginBottom: 20 }}>فهرست مطالب</h2>
              <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(280px, 1fr))", gap: "12px 32px" }}>
                {livre.sommaire.map((s, i) => (
                  <div
                    key={i}
                    style={{
                      display: "flex",
                      gap: 12,
                      padding: "12px 0",
                      borderBottom: "1px solid var(--line)",
                      fontSize: "0.98rem",
                      lineHeight: 1.9,
                    }}
                  >
                    <span style={{ color: "var(--brass-d)", fontWeight: 800, minWidth: 24 }}>{num(i + 1)}.</span>
                    <span>{s}</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Aperçu du livre */}
          {apercu && (
            <div
              style={{
                background: "var(--cream)",
                border: "1px solid var(--line)",
                borderRadius: 16,
                padding: "32px 36px",
                marginBottom: 48,
              }}
            >
              <h2 style={{ fontSize: "1.45rem", marginBottom: 20 }}>پیش‌نمایش کتاب</h2>
              <p className="meta" style={{ marginBottom: 20, fontSize: "0.9rem" }}>
                بخشی از محتوای کتاب را قبل از خرید مطالعه کنید (حدود ۱۰ صفحه)
              </p>
              <div
                style={{
                  background: "var(--white)",
                  border: "1px solid var(--line)",
                  borderRadius: 12,
                  padding: "28px 32px",
                  maxHeight: 600,
                  overflowY: "auto",
                  lineHeight: 2.2,
                  fontSize: "0.98rem",
                }}
              >
                {apercu.split("\n").map((ligne, i) => {
                  if (ligne.startsWith("# ")) {
                    return <h3 key={i} style={{ fontSize: "1.3rem", margin: "24px 0 12px", color: "var(--pine-d)" }}>{ligne.replace(/^#\s+/, "")}</h3>;
                  }
                  if (ligne.startsWith("## ")) {
                    return <h4 key={i} style={{ fontSize: "1.15rem", margin: "20px 0 10px", color: "var(--ink)" }}>{ligne.replace(/^##\s+/, "")}</h4>;
                  }
                  if (ligne.startsWith("---")) {
                    return <hr key={i} style={{ border: "none", borderTop: "1px solid var(--line)", margin: "24px 0" }} />;
                  }
                  if (ligne.trim()) {
                    return <p key={i} style={{ margin: "0 0 14px" }}>{ligne}</p>;
                  }
                  return null;
                })}
              </div>
              <p className="meta center" style={{ marginTop: 20, fontSize: "0.88rem" }}>
                برای مطالعه کامل کتاب، آن را خریداری کنید.
              </p>
            </div>
          )}

          {/* Autres livres */}
          {autres.length > 0 && (
            <div>
              <h2 style={{ fontSize: "1.45rem", marginBottom: 24 }}>کتاب‌های پیشنهادی دیگر</h2>
              <div className="grid grid--2">
                {autres.map((l) => (
                  <Link
                    key={l.slug}
                    href={"/books/" + l.slug}
                    className="card"
                    style={{ flexDirection: "row", textDecoration: "none", color: "inherit", alignItems: "stretch" }}
                  >
                    <div style={{ width: 140, flex: "none", background: "var(--espresso)", overflow: "hidden" }}>
                      <BookCover titre={l.titre} auteur={l.auteur} couleur={l.couleur} image={l.couverture} ratio="bandeau" />
                    </div>
                    <div className="card-body" style={{ justifyContent: "center" }}>
                      <strong style={{ fontFamily: "var(--serif)", fontSize: "1.1rem", display: "block", marginBottom: 8 }}>
                        {l.titre}
                      </strong>
                      <p className="meta" style={{ margin: "0 0 12px", fontSize: "0.88rem" }}>{l.sousTitre}</p>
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
