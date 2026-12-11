"use client";

/* سبد خرید: نمایش خطوط، total, bouton checkout */

import { useEffect, useState } from "react";
import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";

type CartLine = {
  type: "book" | "course" | "formation";
  slug: string;
  quantity: number;
  titre: string;
  sousTitre: string;
  prix: number;
  couleur: string;
  image?: string | null;
};

/* گزیدهٔ کاتالوگ برای «محصول دیگری در نظر دارید؟» (GET /api/catalogue/selection) */
type ItemCatalogue = {
  type: "course" | "formation" | "book" | "atelier";
  slug: string;
  titre: string;
  sousTitre: string;
  prix: number;
};
type Catalogue = { cours: ItemCatalogue[]; formations: ItemCatalogue[]; ateliers: ItemCatalogue[]; livres: ItemCatalogue[] };

const nombre = (n: number) => new Intl.NumberFormat("fa-IR").format(n);
const toman = (n: number) => `${nombre(n)} تومان`;

export default function CartPage() {
  const [lines, setLines] = useState<CartLine[]>([]);
  const [total, setTotal] = useState(0);
  const [count, setCount] = useState(0);
  const [chargement, setChargement] = useState(true);
  const [checkout, setCheckout] = useState(false);
  const [erreur, setErreur] = useState<string | null>(null);
  /* انتخاب محصول بیشتر داخل سبد (خواست مدیر ۲۰۲۶-۱۲) */
  const [catalogueOuvert, setCatalogueOuvert] = useState(false);
  const [catalogue, setCatalogue] = useState<Catalogue | null>(null);
  const [catalogueDemande, setCatalogueDemande] = useState(false);
  const [ajoutOk, setAjoutOk] = useState<string | null>(null);

  useEffect(() => {
    fetch("/api/cart")
      .then((r) => (r.ok ? r.json() : { lines: [], total: 0, count: 0 }))
      .then((d) => {
        setLines(d.lines || []);
        setTotal(d.total || 0);
        setCount(d.count || 0);
        setChargement(false);
      })
      .catch(() => setChargement(false));

    // گیت پروفایل (خواست مدیر) : کاربرِ واردشده‌ای که پروفایلش ناقص است،
    // پیش از رسیدن به پرداخت به تکمیل پروفایل می‌رود و خودکار برمی‌گردد.
    // مهمان همین‌جا می‌ماند (ورود در لحظهٔ «تکمیل خرید» خواسته می‌شود).
    fetch("/api/auth/me", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : null))
      .then((d) => {
        // ادمین خرید نمی‌کند — گیت پروفایل خرید فقط برای دانشجوهاست.
        if (d && d.user && d.user.profilComplet === false && d.user.role !== "admin") {
          window.location.replace("/account?next=/cart");
        }
      })
      .catch(() => undefined);
  }, []);

  async function retirer(type: string, slug: string) {
    const res = await fetch("/api/cart", {
      method: "DELETE",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ type, slug }),
    });
    const d = await res.json();
    setLines(d.lines || []);
    setTotal(d.total || 0);
    setCount(d.count || 0);
  }

  async function vider() {
    const res = await fetch("/api/cart", { method: "DELETE" });
    const d = await res.json();
    setLines(d.lines || []);
    setTotal(d.total || 0);
    setCount(d.count || 0);
  }

  /* باز/بستن «محصول دیگری در نظر دارید؟» — کاتالوگ بار اول lazy بار می‌شود. */
  function basculerCatalogue() {
    setCatalogueOuvert((v) => !v);
    if (!catalogueDemande) {
      setCatalogueDemande(true);
      fetch("/api/catalogue/selection", { cache: "no-store" })
        .then((r) => (r.ok ? r.json() : null))
        .then((d) => {
          if (d) setCatalogue(d as Catalogue);
        })
        .catch(() => undefined);
    }
  }

  /* افزودن یکی از اقلام پیشنهادی داخل سبد (قیمت سمت سرور حل می‌شود). */
  async function ajouterDuCatalogue(item: ItemCatalogue) {
    const cle = `${item.type}:${item.slug}`;
    try {
      const res = await fetch("/api/cart", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type: item.type, slug: item.slug }),
      });
      const d = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(d.error || "خطا در افزودن به سبد.");
      setLines(d.lines || []);
      setTotal(d.total || 0);
      setCount(d.count || 0);
      setErreur(null);
      setAjoutOk(cle);
      setTimeout(() => setAjoutOk((v) => (v === cle ? null : v)), 2200);
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
    }
  }

  /* یک گروه از کاتالوگ (دوره‌های ویدیویی/آنلاین/کتاب/کارگاه حضوری). */
  function groupeCatalogue(titre: string, items: ItemCatalogue[] | undefined, lien: string) {
    if (!items || !items.length) return null;
    return (
      <div style={{ marginBottom: 20 }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", gap: 10, marginBottom: 8, flexWrap: "wrap" }}>
          <strong style={{ fontSize: "1rem" }}>{titre}</strong>
          <Link href={lien} style={{ fontSize: "0.8rem", fontWeight: 700 }}>
            مشاهدهٔ همه ←
          </Link>
        </div>
        <div style={{ display: "grid", gap: 8 }}>
          {items.map((it, idx) => {
            // کارگاه حضوری slug ندارد — کلید با نمایهٔ ردیف کامل می‌شود (کلید تکراری = خطای رندر).
            const cle = `${it.type}:${it.slug || idx}`;
            return (
              <div
                key={cle}
                style={{
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                  gap: 12,
                  padding: "10px 12px",
                  border: "1px solid #e3e7e4",
                  borderRadius: 10,
                  flexWrap: "wrap",
                  background: it.type === "atelier" ? "rgba(44,110,99,0.05)" : undefined,
                }}
              >
                <div style={{ flex: "1 1 220px", minWidth: 0 }}>
                  <strong style={{ display: "block", fontSize: "0.92rem", lineHeight: 1.7 }}>{it.titre}</strong>
                  {it.sousTitre && (
                    <span className="meta" style={{ display: "block", fontSize: "0.75rem" }}>
                      {it.sousTitre}
                    </span>
                  )}
                </div>
                {it.type === "atelier" ? (
                  <Link href={lien} className="btn btn--sm btn--light">
                    جزئیات و ثبت‌نام ←
                  </Link>
                ) : ajoutOk === cle ? (
                  <span className="btn btn--sm" style={{ pointerEvents: "none", background: "rgba(26,127,55,0.12)", color: "#1a7f37", fontWeight: 700 }}>
                    ✓ افزوده شد
                  </span>
                ) : (
                  <button type="button" className="btn btn--sm btn--primary" onClick={() => ajouterDuCatalogue(it)}>
                    افزودن · {it.prix > 0 ? toman(it.prix) : "بدون قیمت"}
                  </button>
                )}
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  async function passerCommande() {
    setCheckout(true);
    setErreur(null);
    try {
      const res = await fetch("/api/checkout", { method: "POST" });
      const d = await res.json();
      if (res.status === 401) {
        window.location.href = "/login?next=/cart";
        return;
      }
      if (res.status === 409 && d.redirection) {
        // تکمیل پروفایل پیش از خرید — سبد دست‌نخورده می‌ماند.
        window.location.href = d.redirection;
        return;
      }
      if (!res.ok) throw new Error(d.error || "خطا در پردازش سفارش.");
      if (d.redirect) window.location.href = d.redirect;
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
      setCheckout(false);
    }
  }

  if (chargement) {
    return (
      <main>
        <section className="section">
          <div className="container center muted" role="status">
            در حال بارگذاری سبد خرید…
          </div>
        </section>
      </main>
    );
  }

  return (
    <main>
      <section className="section">
        <div className="container">
          <h1 style={{ marginBottom: 4 }}>سبد خرید</h1>
          <p className="muted" style={{ marginBottom: 26 }}>
            {count === 0 ? "سبد خرید شما خالی است." : `${nombre(count)} محصول در سبد خرید شما`}
          </p>

          {lines.length === 0 ? (
            <div className="empty-box" style={{ padding: "48px 22px" }}>
              <p className="muted" style={{ margin: "0 0 18px" }}>
                هنوز محصولی به سبد اضافه نکرده‌اید. فروشگاه را مرور کنید.
              </p>
              <div style={{ display: "flex", gap: 10, justifyContent: "center", flexWrap: "wrap" }}>
                <Link href="/books" className="btn btn--primary">
                  فروشگاه کتاب ←
                </Link>
                <Link href="/video-cosmetic-formulation-courses" className="btn btn--light">
                  دوره‌های آموزشی ←
                </Link>
              </div>
            </div>
          ) : (
            <div className="cart-grid">
              {/* Lignes du panier */}
              <div className="cart-lines">
                {lines.map((line) => (
                  <div key={`${line.type}-${line.slug}`} className="card row-card">
                    <div className="row-card__media">
                      {line.type === "book" ? (
                        <BookCover titre={line.titre} auteur="" couleur={line.couleur} image={line.image} ratio="bandeau" />
                      ) : (
                        <div className="row-card__course">
                          <Icon name={line.type === "formation" ? "broadcast" : "flask"} size={30} />
                        </div>
                      )}
                    </div>
                    <div className="card-body">
                      <span className="badge" style={{ alignSelf: "flex-start", marginBottom: 6 }}>
                        {line.type === "book" ? "کتاب دیجیتال" : line.type === "formation" ? "دورهٔ آنلاین" : "دوره آموزشی"}
                      </span>
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4, lineHeight: 1.7 }}>{line.titre}</strong>
                      <span className="meta" style={{ display: "block", marginBottom: 10 }}>{line.sousTitre}</span>
                      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", gap: 12, flexWrap: "wrap" }}>
                        <span className="price">{line.prix > 0 ? toman(line.prix) : "—"}</span>
                        <button
                          type="button"
                          onClick={() => retirer(line.type, line.slug)}
                          className="btn btn--danger btn--sm"
                        >
                          حذف
                        </button>
                      </div>
                    </div>
                  </div>
                ))}
                <button
                  type="button"
                  onClick={vider}
                  className="cart-clear"
                >
                  پاک‌کردن سبد خرید
                </button>

                {/* انتخاب محصول بیشتر، بدون ترک صفحهٔ سبد (خواست مدیر ۲۰۲۶-۱۲) */}
                <button
                  type="button"
                  onClick={basculerCatalogue}
                  className="btn btn--light btn--block"
                  style={{ marginTop: 16, fontWeight: 700 }}
                >
                  {catalogueOuvert ? "بستن فهرست انتخاب" : "＋ محصول دیگری برای خرید در نظر دارید؟"}
                </button>
                {catalogueOuvert && (
                  <div className="card" style={{ padding: "18px 20px", marginTop: 14 }}>
                    {!catalogue ? (
                      <p className="muted" style={{ margin: 0 }}>
                        در حال بارگذاری کاتالوگ…
                      </p>
                    ) : (
                      <>
                        {groupeCatalogue("دوره‌های ویدیویی", catalogue.cours, "/video-cosmetic-formulation-courses")}
                        {groupeCatalogue("دوره‌های آنلاین", catalogue.formations, "/online-cosmetic-formulation-courses")}
                        {groupeCatalogue("کتاب‌ها", catalogue.livres, "/books")}
                        {groupeCatalogue("کارگاه‌های حضوری", catalogue.ateliers, "/in-person-cosmetic-formulation-workshops#themes")}
                      </>
                    )}
                  </div>
                )}
              </div>

              {/* Résumé */}
              <aside className="sum-card">
                <h2 style={{ fontSize: "1.2rem", marginBottom: 18 }}>خلاصه سفارش</h2>
                <div className="sum-row">
                  <span className="muted">تعداد محصولات</span>
                  <strong>{nombre(count)}</strong>
                </div>
                <div className="sum-row sum-total">
                  <span className="muted">جمع کل</span>
                  <strong className="price">{total > 0 ? toman(total) : "—"}</strong>
                </div>
                <hr className="hairline" style={{ margin: "18px 0" }} />
                <button
                  type="button"
                  onClick={passerCommande}
                  disabled={checkout}
                  className="btn btn--primary btn--block"
                >
                  {checkout ? "در حال پردازش…" : "تکمیل خرید ←"}
                </button>
                {erreur && (
                  <p role="alert" style={{ color: "var(--danger)", fontSize: "0.85rem", margin: "12px 0 0", fontWeight: 700 }}>
                    {erreur}
                  </p>
                )}
                <p className="muted" style={{ fontSize: "0.78rem", margin: "14px 0 0", lineHeight: 1.8 }}>
                  با تکمیل خرید، به صفحه پرداخت هدایت می‌شوید. پس از تأیید، فایل‌ها به‌صورت خودکار دانلود می‌شوند.
                </p>
              </aside>
            </div>
          )}
        </div>
      </section>
    </main>
  );
}
