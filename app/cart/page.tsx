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

const nombre = (n: number) => new Intl.NumberFormat("fa-IR").format(n);
const toman = (n: number) => `${nombre(n)} تومان`;

export default function CartPage() {
  const [lines, setLines] = useState<CartLine[]>([]);
  const [total, setTotal] = useState(0);
  const [count, setCount] = useState(0);
  const [chargement, setChargement] = useState(true);
  const [checkout, setCheckout] = useState(false);
  const [erreur, setErreur] = useState<string | null>(null);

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
                        <span className="price">{toman(line.prix)}</span>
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
                  <strong className="price">{toman(total)}</strong>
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
