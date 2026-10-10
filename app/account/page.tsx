"use client";

/* حساب کاربری: دوره‌های من + کتابخانه من + اطلاعات حساب */

import { useEffect, useState } from "react";
import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";

type Compte = {
  user: { name: string; email: string } | null;
  books: {
    ref: string;
    date: string;
    titre: string;
    sousTitre: string;
    auteur: string;
    slug: string;
    pages: number;
    format: string;
    couleur: string;
    couverture: string | null;
    telechargeable: boolean;
  }[];
  courses: {
    ref: string;
    date: string;
    titre: string;
    sousTitre: string;
    slug: string;
    niveau: string;
    seances: number;
    dureeHeures: number;
    couleur: string;
    montant: string;
  }[];
};

const TEINTES: Record<string, string> = {
  pin: "#E4EFE7",
  laiton: "#F6EBD6",
  argile: "#F8E7DD",
  prune: "#EFE2EE",
  sauge: "#E7F0E8",
  encre: "#E6EAEA",
};

export default function AccountPage() {
  const [compte, setCompte] = useState<Compte | null>(null);
  const [chargement, setChargement] = useState(true);

  useEffect(() => {
    fetch("/api/account")
      .then((r) => (r.ok ? r.json() : null))
      .then((d) => {
        if (!d || !d.user) {
          window.location.href = "/login?next=/account";
          return;
        }
        setCompte(d);
        setChargement(false);
      })
      .catch(() => {
        window.location.href = "/login?next=/account";
      });
  }, []);

  async function deconnexion() {
    try {
      await fetch("/api/auth/logout", { method: "POST" });
    } catch {}
    window.location.href = "/";
  }

  if (chargement || !compte) {
    return (
      <main>
        <section className="section">
          <div className="container center muted">در حال بارگذاری حساب کاربری…</div>
        </section>
      </main>
    );
  }

  const initiale = (compte.user?.name || compte.user?.email || "ک").trim().charAt(0).toUpperCase();

  return (
    <main>
      <section className="section section--tight">
        <div className="container">
          {/* سربرگ حساب */}
          <div
            style={{
              background: "var(--white)",
              border: "1px solid var(--line)",
              borderRadius: 16,
              padding: "26px 30px",
              display: "flex",
              justifyContent: "space-between",
              alignItems: "center",
              flexWrap: "wrap",
              gap: 16,
              marginBottom: 34,
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
              <div
                style={{
                  width: 62,
                  height: 62,
                  borderRadius: "50%",
                  background: "var(--pine)",
                  color: "#fff",
                  display: "grid",
                  placeItems: "center",
                  fontSize: "1.6rem",
                  fontWeight: 800,
                }}
              >
                {initiale}
              </div>
              <div>
                <span className="eyebrow" style={{ margin: 0 }}>
                  حساب کاربری
                </span>
                <h1 style={{ fontSize: "1.55rem", margin: "2px 0" }}>سلام، {compte.user?.name || "کاربر گرامی"}</h1>
                <p className="meta" style={{ margin: 0 }} dir="ltr">
                  {compte.user?.email}
                </p>
              </div>
            </div>
            <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
              <Link href="/courses" className="btn btn--light btn--sm">
                مرور دوره‌ها
              </Link>
              <button type="button" onClick={deconnexion} className="btn btn--sm" style={{ background: "#fbecec", color: "var(--danger)" }}>
                خروج از حساب
              </button>
            </div>
          </div>

          {/* دوره‌های من */}
          <div style={{ marginBottom: 38 }}>
            <h2 style={{ fontSize: "1.45rem", marginBottom: 6 }}>دوره‌های من</h2>
            <p className="muted" style={{ marginBottom: 18 }}>
              دوره‌های خریداری‌شده شما؛ برای همیشه در دسترس.
            </p>
            {compte.courses.length === 0 ? (
              <div
                style={{
                  background: "var(--white)",
                  border: "1px dashed var(--line)",
                  borderRadius: 14,
                  padding: "28px",
                  textAlign: "center",
                }}
              >
                <p className="muted" style={{ margin: "0 0 14px" }}>
                  هنوز در دوره‌ای ثبت‌نام نکرده‌اید. از دوره مبانی شروع کنید!
                </p>
                <Link href="/courses" className="btn btn--primary btn--sm">
                  مشاهده دوره‌ها ←
                </Link>
              </div>
            ) : (
              <div className="grid grid--2">
                {compte.courses.map((c) => (
                  <div key={c.ref} className="card" style={{ flexDirection: "row", alignItems: "stretch" }}>
                    <div style={{ width: 110, flex: "none", background: TEINTES[c.couleur] || "#E4EFE7", display: "grid", placeItems: "center", color: "var(--pine-d)" }}>
                      <Icon name="flask" size={30} />
                    </div>
                    <div className="card-body" style={{ justifyContent: "center" }}>
                      <span className="badge" style={{ alignSelf: "flex-start", marginBottom: 8 }}>
                        {c.niveau}
                      </span>
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4 }}>{c.titre}</strong>
                      <span className="meta" style={{ display: "block", marginBottom: 12 }}>
                        {c.sousTitre}
                      </span>
                      <Link href={"/courses/" + c.slug} className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start" }}>
                        ادامه یادگیری ←
                      </Link>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>

          {/* کتابخانه من */}
          <div>
            <h2 style={{ fontSize: "1.45rem", marginBottom: 6 }}>کتابخانه من</h2>
            <p className="muted" style={{ marginBottom: 18 }}>
              کتاب‌های خریداری‌شده؛ دانلود نامحدود و دسترسی دائمی.
            </p>
            {compte.books.length === 0 ? (
              <div
                style={{
                  background: "var(--white)",
                  border: "1px dashed var(--line)",
                  borderRadius: 14,
                  padding: "28px",
                  textAlign: "center",
                }}
              >
                <p className="muted" style={{ margin: "0 0 14px" }}>
                  کتابخانه شما خالی است. کتاب‌های فروشگاه را ببینید.
                </p>
                <Link href="/books" className="btn btn--primary btn--sm">
                  فروشگاه کتاب ←
                </Link>
              </div>
            ) : (
              <div className="grid grid--2">
                {compte.books.map((b) => (
                  <div key={b.ref} className="card" style={{ flexDirection: "row", alignItems: "stretch" }}>
                    <div style={{ width: 110, flex: "none", background: "#2b2118", overflow: "hidden" }}>
                      <BookCover titre={b.titre} auteur={b.auteur} couleur={b.couleur} image={b.couverture} ratio="bandeau" />
                    </div>
                    <div className="card-body" style={{ justifyContent: "center" }}>
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4 }}>{b.titre}</strong>
                      <span className="meta" style={{ display: "block", marginBottom: 12 }}>
                        خرید {b.date} · {b.pages} صفحه · {b.format}
                      </span>
                      <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
                        {b.telechargeable ? (
                          <a href={"/api/books/download/" + b.slug} className="btn btn--primary btn--sm">
                            ⬇ دانلود
                          </a>
                        ) : (
                          <span className="pill pill--wait">فایل در حال آماده‌سازی</span>
                        )}
                        <Link href={"/books/" + b.slug} className="btn btn--ghost btn--sm">
                          مشاهده
                        </Link>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </section>
    </main>
  );
}
