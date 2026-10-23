import Link from "next/link";
import { notFound } from "next/navigation";
import { cookies } from "next/headers";
import BookCover from "@/components/BookCover";
import AjouterPanier from "@/components/AjouterPanier";
import Icon from "@/components/Icon";
import { lireLivre, lireLivresPublies, urlSlugLivre } from "@/lib/catalog";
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
    ...alternates(`/books/${livre ? urlSlugLivre(livre) : slug}`),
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
      const chemin = path.join(livresDir, "chapitres", fichier);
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
  const slugPublic = urlSlugLivre(livre);

  const jar = await cookies();
  const email = verifierJeton(jar.get("auth_token")?.value);
  const dejaAchete = email ? possede(email, "book", livre.slug) : false;

  const autres = lireLivresPublies()
    .filter((l) => l.slug !== livre.slug)
    .slice(0, 4);

  const apercu = lireApercu(livre.slug);
  const resume = resumeComplet(livre.resume, livre.description);
  const urlLivre = new URL(`/books/${slugPublic}`, SITE_URL).toString();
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
    <main>
      <JsonLd data={jsonLd} />
      <section className="section section--tight">
        <div className="container">
          {/* Fil d'Ariane */}
          <p className="breadcrumbs">
            <Link href="/books">کتاب‌ها</Link>
            <span aria-hidden="true"> / </span>
            <span>{livre.titre}</span>
          </p>

          {/* En-tête : couverture + colonne d'achat, puis informations */}
          <div className="fiche-grid" style={{ marginBottom: 48 }}>
            <div>
              <div className="livre-couverture">
                <BookCover titre={livre.titre} auteur={livre.auteur} couleur={livre.couleur} image={livre.couverture} />
              </div>

              <div className="spec-grid" style={{ marginTop: 20 }}>
                <div className="spec">
                  <span className="meta">فرمت</span>
                  <strong>PDF قابل چاپ</strong>
                </div>
                <div className="spec">
                  <span className="meta">تعداد صفحات</span>
                  <strong>{num(livre.pages)} صفحه</strong>
                </div>
                <div className="spec">
                  <span className="meta">دسترسی</span>
                  <strong>دائمی و نامحدود</strong>
                </div>
              </div>
            </div>

            <div>
              {/* Prix et achat */}
              {!dejaAchete ? (
                <div className="panel price-box" style={{ boxShadow: "var(--shadow)", marginBottom: 20 }}>
                  <div style={{ display: "flex", alignItems: "baseline", justifyContent: "space-between", gap: 14, marginBlockEnd: 16 }}>
                    <span className="price price--lg">{toman(livre.prix)}</span>
                    <span className="meta">دانلود فوری PDF</span>
                  </div>
                  <AjouterPanier type="book" slug={livre.slug} titre={livre.titre} />
                  <p className="meta" style={{ margin: "14px 0 0", lineHeight: 1.9, fontSize: "0.85rem" }}>
                    پس از خرید، فایل PDF کامل کتاب به «کتابخانه من» اضافه می‌شود و برای همیشه قابل دانلود است.
                  </p>
                </div>
              ) : (
                <div className="panel price-box" style={{ borderColor: "var(--ok-border)", background: "var(--ok-tint)", marginBottom: 20 }}>
                  <p style={{ margin: "0 0 14px", color: "var(--forest-700)", fontWeight: 800, fontSize: "1.02rem", display: "flex", alignItems: "center", gap: 8 }}>
                    <Icon name="check" size={18} />
                    این کتاب در کتابخانه شماست
                  </p>
                  <Link href="/account" className="btn btn--primary btn--block">
                    رفتن به کتابخانه من ←
                  </Link>
                </div>
              )}

              <span className="badge" style={{ marginBlockEnd: 14, fontSize: "0.8rem" }}>
                کتاب دیجیتال · {livre.format} · {num(livre.pages)} صفحه
              </span>
              <h1 style={{ fontSize: "clamp(1.8rem, 1.2rem + 2.6vw, 2.45rem)", lineHeight: 1.5, marginBlockEnd: 12 }}>{livre.titre}</h1>
              <p style={{ fontSize: "1.16rem", color: "var(--text-muted)", margin: "0 0 14px", lineHeight: 1.9 }}>{livre.sousTitre}</p>
              <p className="meta" style={{ margin: "0 0 26px", fontSize: "0.95rem" }}>
                نویسنده: <strong style={{ color: "var(--forest-700)" }}>{livre.auteur}</strong>
              </p>

              {/* Résumé */}
              <div className="panel panel--tint" style={{ marginBlockEnd: 30 }}>
                <h2 style={{ fontSize: "1.2rem", marginBlockEnd: 12 }}>خلاصه کتاب</h2>
                <p style={{ fontSize: "1.02rem", lineHeight: 2.2, margin: 0, color: "var(--text)" }}>{resume}</p>
              </div>

              {/* Description détaillée */}
              <div className="prose" style={{ maxWidth: "none" }}>
                <h2 style={{ fontSize: "1.3rem", marginBlockEnd: 16 }}>درباره این کتاب</h2>
                {livre.description.split("\n\n").map((p, i) => (
                  <p key={i}>{p}</p>
                ))}
              </div>
            </div>
          </div>

          {/* Sommaire */}
          {livre.sommaire.length > 0 && (
            <div className="panel panel--l" style={{ marginBlockEnd: 44 }}>
              <h2 style={{ fontSize: "1.4rem", marginBlockEnd: 20 }}>فهرست مطالب</h2>
              <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(280px, 1fr))", gap: "0 36px" }}>
                {livre.sommaire.map((s, i) => (
                  <div key={i} className="toc-row">
                    <span>{num(i + 1)}</span>
                    <p>{s}</p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Aperçu du livre */}
          {apercu && (
            <div className="panel panel--l" style={{ marginBlockEnd: 44, background: "var(--surface-2)" }}>
              <h2 style={{ fontSize: "1.4rem", marginBlockEnd: 8 }}>پیش‌نمایش کتاب</h2>
              <p className="meta" style={{ marginBlockEnd: 20, fontSize: "0.9rem" }}>
                بخشی از محتوای کتاب را قبل از خرید مطالعه کنید (حدود ۱۰ صفحه)
              </p>
              <div className="livre-apercu">
                {apercu.split("\n").map((ligne, i) => {
                  if (ligne.startsWith("# ")) {
                    return <h3 key={i}>{ligne.replace(/^#\s+/, "")}</h3>;
                  }
                  if (ligne.startsWith("## ")) {
                    return <h4 key={i}>{ligne.replace(/^##\s+/, "")}</h4>;
                  }
                  if (ligne.startsWith("---")) {
                    return <hr key={i} className="hairline" style={{ margin: "24px 0" }} />;
                  }
                  if (ligne.trim()) {
                    return <p key={i}>{ligne}</p>;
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
              <h2 style={{ fontSize: "1.4rem", marginBlockEnd: 20 }}>کتاب‌های پیشنهادی دیگر</h2>
              <div className="grid grid--2">
                {autres.map((l) => (
                  <Link key={l.slug} href={"/books/" + urlSlugLivre(l)} className="card row-card" style={{ textDecoration: "none", color: "inherit" }}>
                    <div className="row-card__media" style={{ inlineSize: 140 }}>
                      <BookCover titre={l.titre} auteur={l.auteur} couleur={l.couleur} image={l.couverture} ratio="bandeau" />
                    </div>
                    <div className="card-body" style={{ justifyContent: "center" }}>
                      <strong style={{ fontSize: "1.08rem", display: "block", marginBlockEnd: 6, lineHeight: 1.7 }}>{l.titre}</strong>
                      <p className="meta" style={{ margin: "0 0 10px", fontSize: "0.87rem" }}>{l.sousTitre}</p>
                      <span className="price">{toman(l.prix)}</span>
                    </div>
                  </Link>
                ))}
              </div>
            </div>
          )}
        </div>
      </section>
    </main>
  );
}
