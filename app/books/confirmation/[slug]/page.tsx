import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { cookies } from "next/headers";
import BookCover from "@/components/BookCover";
import { verifierJeton } from "@/lib/auth";
import { achatsDe } from "@/lib/purchase";
import { lireLivre } from "@/lib/catalog";
import { toman, num, dateFa } from "@/lib/store";

export const dynamic = "force-dynamic";

export const metadata = { title: "خرید موفق — کتاب‌ها", robots: { index: false } };

type Props = { params: Promise<{ slug: string }> };

export default async function ConfirmationPage({ params }: Props) {
  const { slug } = await params;
  const livre = lireLivre(slug);
  if (!livre || !livre.publie) notFound();

  const jar = await cookies();
  const email = verifierJeton(jar.get("auth_token")?.value);
  const achat = email ? achatsDe(email).find((a) => a.type === "book" && a.slug === slug) : undefined;
  if (!achat) redirect("/books/" + slug);

  return (
    <main className="detail-page">
      <section className="section">
        <div className="container" style={{ maxWidth: 760 }}>
          <div
            style={{
              background: "var(--white)",
              border: "1px solid var(--line)",
              borderRadius: 18,
              padding: "38px 42px",
              boxShadow: "var(--shadow)",
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 10 }}>
              <span
                aria-hidden="true"
                style={{
                  width: 44,
                  height: 44,
                  borderRadius: "50%",
                  background: "var(--pine-l)",
                  color: "var(--pine)",
                  display: "grid",
                  placeItems: "center",
                  fontSize: "1.3rem",
                  fontWeight: 800,
                }}
              >
                ✓
              </span>
              <p className="eyebrow" style={{ margin: 0 }}>
                خرید با موفقیت ثبت شد
              </p>
            </div>

            <h1 style={{ fontSize: "1.9rem", marginBottom: 8 }}>از خرید شما سپاسگزاریم!</h1>
            <p style={{ color: "var(--mut)", fontSize: "1.05rem", lineHeight: 2, margin: "0 0 26px" }}>
              کتاب <strong>«{livre.titre}»</strong> به کتابخانه شما اضافه شد. همین حالا می‌توانید آن را
              دانلود کنید و هر زمان از حساب کاربری‌تان دوباره دریافت نمایید.
            </p>

            <div
              style={{
                display: "flex",
                gap: 20,
                alignItems: "center",
                background: "var(--cream)",
                border: "1px solid var(--line)",
                borderRadius: 12,
                padding: 18,
                marginBottom: 26,
                flexWrap: "wrap",
              }}
            >
              <div style={{ width: 110, flex: "none", borderRadius: 8, overflow: "hidden" }}>
                <BookCover titre={livre.titre} auteur={livre.auteur} couleur={livre.couleur} image={livre.couverture} ratio="bandeau" />
              </div>
              <div style={{ fontSize: "0.95rem", lineHeight: 2 }}>
                <div>
                  شماره سفارش: <strong style={{ fontFamily: "monospace" }}>{achat.ref}</strong>
                </div>
                <div>
                  مبلغ: <strong>{toman(achat.montant)}</strong> · {dateFa(achat.createdAt)}
                </div>
                <div className="muted">
                  {num(livre.pages)} صفحه · فرمت {livre.format}
                </div>
              </div>
            </div>

            <div style={{ display: "flex", flexWrap: "wrap", gap: 12 }}>
              <a href={"/api/books/download/" + livre.slug} className="btn btn--primary">
                ⬇ دانلود کتاب
              </a>
              <Link href="/account" className="btn btn--ghost">
                کتابخانه من
              </Link>
              <Link href="/books" style={{ alignSelf: "center", fontSize: "0.92rem", textDecoration: "underline" }}>
                ادامه خرید
              </Link>
            </div>
          </div>
        </div>
      </section>
    </main>
  );
}
