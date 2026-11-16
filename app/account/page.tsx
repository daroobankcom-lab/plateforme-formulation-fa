"use client";

/* حساب کاربری: دوره‌های من + کتابخانه من + اطلاعات حساب — نسخه ۲
   (logique API inchangée : fetch /api/account, /api/auth/logout) */

import { useEffect, useState } from "react";
import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";

type Compte = {
  user: { name: string; email: string; telephone?: string } | null;
  books: {
    ref: string;
    date: string;
    titre: string;
    sousTitre: string;
    auteur: string;
    slug: string;
    urlSlug: string;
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
    urlSlug: string;
    niveau: string;
    seances: number;
    dureeHeures: number;
    couleur: string;
    montant: string;
  }[];
  /** Formations en ligne achetées (pages /online-cosmetic-formulation-courses). */
  formations: {
    ref: string;
    date: string;
    titre: string;
    sousTitre: string;
    slug: string;
    niveau: string;
    seances: number;
    dureeHeures: number;
    montant: string;
  }[];
};

const TEINTES: Record<string, string> = {
  pin: "var(--mint-l)",
  laiton: "var(--brass-l)",
  argile: "var(--blush-l)",
  prune: "var(--orchid-l)",
  sauge: "var(--mint)",
  encre: "var(--mist)",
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
          <div className="container center muted" role="status" aria-live="polite">
            در حال بارگذاری حساب کاربری…
          </div>
        </section>
      </main>
    );
  }

  // حساب‌های پیامکی: به‌جای ایمیل داخلی، شمارهٔ موبایل نمایش داده می‌شود.
  const identifiantAffiche = compte.user?.telephone || compte.user?.email;
  const initiale = (compte.user?.name || identifiantAffiche || "ک").trim().charAt(0).toUpperCase();

  return (
    <main>
      <section className="section section--tight">
        <div className="container">
          {/* سربرگ حساب */}
          <div className="account-head">
            <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
              <div className="avatar" aria-hidden="true">{initiale}</div>
              <div>
                <span className="eyebrow" style={{ margin: 0 }}>حساب کاربری</span>
                <h1 style={{ fontSize: "1.55rem", margin: "2px 0" }}>سلام، {compte.user?.name || "کاربر گرامی"}</h1>
                <p className="meta" style={{ margin: 0 }} dir="ltr">
                  {identifiantAffiche}
                </p>
              </div>
            </div>
            <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
              <Link href="/video-cosmetic-formulation-courses" className="btn btn--light btn--sm">
                مرور دوره‌ها
              </Link>
              <button type="button" onClick={deconnexion} className="btn btn--sm account-logout">
                خروج از حساب
              </button>
            </div>
          </div>

          {/* دوره‌های آنلاین من */}
          {compte.formations.length > 0 && (
            <div style={{ marginBottom: 38 }}>
              <h2 style={{ fontSize: "1.4rem", marginBottom: 4 }}>دوره‌های آنلاین من</h2>
              <p className="muted" style={{ marginBottom: 18 }}>
                دوره‌های آنلاین فرمولاسیون خریداری‌شده؛ برنامهٔ کامل هر دوره در صفحهٔ آن در دسترس است.
              </p>
              <div className="grid grid--2">
                {compte.formations.map((f) => (
                  <Link
                    key={f.ref}
                    href={"/online-cosmetic-formulation-courses/" + f.slug}
                    className="card row-card"
                    style={{ textDecoration: "none", color: "inherit" }}
                  >
                    <div className="row-card__media" style={{ background: TEINTES.pin, color: "var(--forest-700)" }}>
                      <Icon name="broadcast" size={30} />
                    </div>
                    <div className="card-body">
                      <span className="badge badge--pine" style={{ alignSelf: "flex-start", marginBottom: 8 }}>
                        {f.niveau}
                      </span>
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4, lineHeight: 1.7 }}>{f.titre}</strong>
                      <span className="meta" style={{ display: "block", marginBottom: 12 }}>
                        {f.sousTitre}
                      </span>
                      <span className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start" }}>
                        مشاهدهٔ دوره ←
                      </span>
                    </div>
                  </Link>
                ))}
              </div>
            </div>
          )}

          {/* دوره‌های من */}
          <div style={{ marginBottom: 38 }}>
            <h2 style={{ fontSize: "1.4rem", marginBottom: 4 }}>دوره‌های من</h2>
            <p className="muted" style={{ marginBottom: 18 }}>
              دوره‌های خریداری‌شده شما؛ برای همیشه در دسترس.
            </p>
            {compte.courses.length === 0 ? (
              <div className="empty-box">
                <p className="muted" style={{ margin: "0 0 14px" }}>
                  هنوز در دوره‌ای ثبت‌نام نکرده‌اید. از دوره مبانی شروع کنید!
                </p>
                <Link href="/video-cosmetic-formulation-courses" className="btn btn--primary btn--sm">
                  مشاهده دوره‌ها ←
                </Link>
              </div>
            ) : (
              <div className="grid grid--2">
                {compte.courses.map((c) => (
                  <Link
                    key={c.ref}
                    href={"/video-cosmetic-formulation-courses/" + c.urlSlug + "/learn"}
                    className="card row-card"
                    style={{ textDecoration: "none", color: "inherit" }}
                  >
                    <div className="row-card__media" style={{ background: TEINTES[c.couleur] || "var(--mint-l)", color: "var(--forest-700)" }}>
                      <Icon name="flask" size={30} />
                    </div>
                    <div className="card-body">
                      <span className="badge badge--pine" style={{ alignSelf: "flex-start", marginBottom: 8 }}>
                        {c.niveau}
                      </span>
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4, lineHeight: 1.7 }}>{c.titre}</strong>
                      <span className="meta" style={{ display: "block", marginBottom: 12 }}>
                        {c.sousTitre}
                      </span>
                      <span className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start" }}>
                        ورود به فضای دوره ←
                      </span>
                    </div>
                  </Link>
                ))}
              </div>
            )}
          </div>

          {/* کتابخانه من */}
          <div>
            <h2 style={{ fontSize: "1.4rem", marginBottom: 4 }}>کتابخانه من</h2>
            <p className="muted" style={{ marginBottom: 18 }}>
              کتاب‌های خریداری‌شده؛ دانلود نامحدود و دسترسی دائمی.
            </p>
            {compte.books.length === 0 ? (
              <div className="empty-box">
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
                  <div key={b.ref} className="card row-card">
                    <div className="row-card__media">
                      <BookCover titre={b.titre} auteur={b.auteur} couleur={b.couleur} image={b.couverture} ratio="bandeau" />
                    </div>
                    <div className="card-body">
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4, lineHeight: 1.7 }}>{b.titre}</strong>
                      <span className="meta" style={{ display: "block", marginBottom: 12 }}>
                        خرید {b.date} · {b.pages} صفحه · {b.format}
                      </span>
                      <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
                        {b.telechargeable ? (
                          <a href={"/api/books/download/" + b.slug} className="btn btn--primary btn--sm">
                            <Icon name="download" size={16} />
                            دانلود
                          </a>
                        ) : (
                          <span className="pill pill--wait">فایل در حال آماده‌سازی</span>
                        )}
                        <Link href={"/books/" + b.urlSlug} className="btn btn--ghost btn--sm">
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
