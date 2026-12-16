import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { cookies } from "next/headers";
import BookCover from "@/components/BookCover";
import { verifierJeton } from "@/lib/auth";
import { achatsDe } from "@/lib/purchase";
import { lireLivre, titreAffichage, urlSlugLivre } from "@/lib/catalog";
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
  const achats = email ? await achatsDe(email) : [];
  const achat = achats.find((a) => a.type === "book" && a.slug === livre.slug);
  if (!achat) redirect("/books/" + urlSlugLivre(livre));

  return (
    <main>
      <section className="section">
        <div className="container" style={{ maxWidth: 760 }}>
          <div className="panel panel--l" style={{ boxShadow: "var(--shadow-l)" }}>
            <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 10 }}>
              <span
                aria-hidden="true"
                style={{
                  inlineSize: 44,
                  blockSize: 44,
                  borderRadius: 12,
                  background: "var(--forest-50)",
                  color: "var(--forest-600)",
                  display: "grid",
                  placeItems: "center",
                  flex: "none",
                }}
              >
                <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round"><path d="M20 6 9 17l-5-5" /></svg>
              </span>
              <p className="eyebrow" style={{ margin: 0 }}>
                خرید با موفقیت ثبت شد
              </p>
            </div>

            <h1 style={{ fontSize: "1.8rem", marginBottom: 8 }}>از خرید شما سپاسگزاریم</h1>
            <p style={{ color: "var(--text-muted)", fontSize: "1.05rem", lineHeight: 2, margin: "0 0 26px" }}>
              کتاب <strong>«{titreAffichage(livre)}»</strong> به کتابخانه شما اضافه شد. همین حالا می‌توانید آن را
              دانلود کنید و هر زمان از حساب کاربری‌تان دوباره دریافت نمایید.
            </p>

            <div className="conf-line">
              <div className="conf-line__media">
                <BookCover titre={titreAffichage(livre)} auteur={livre.auteur} couleur={livre.couleur} image={livre.couverture} ratio="bandeau" />
              </div>
              <div className="prose" style={{ maxWidth: "none", fontSize: "0.95rem", lineHeight: 2 }}>
                <div>
                  شماره سفارش: <strong dir="ltr" style={{ fontFamily: "var(--mono)" }}>{achat.ref}</strong>
                </div>
                <div>
                  مبلغ: <strong>{toman(achat.montant)}</strong> · {dateFa(achat.createdAt)}
                </div>
                <div className="muted">
                  {num(livre.pages)} صفحه · فرمت {livre.format}
                </div>
              </div>
            </div>

            <div className="cta-actions">
              <a href={"/api/books/download/" + livre.slug} className="btn btn--primary btn--lg">
                <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" /><polyline points="7 10 12 15 17 10" /><line x1="12" x2="12" y1="15" y2="3" /></svg>
                دانلود کتاب
              </a>
              <Link href="/account" className="btn btn--ghost btn--lg">
                کتابخانه من
              </Link>
              <Link href="/books" className="link-more" style={{ alignSelf: "center" }}>
                ادامه خرید
              </Link>
            </div>
          </div>
        </div>
      </section>
    </main>
  );
}

