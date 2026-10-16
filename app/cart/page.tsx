"use client";

/* سبد خرید: نمایش خطوط، total, bouton checkout */

import { useEffect, useState } from "react";
import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";

type CartLine = {
  type: "book" | "course";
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
          <h1>سبد خرید</h1>
          <p className="muted" style={{ marginBottom: 30 }}>
            {count === 0 ? "سبد خرید شما خالی است." : `${nombre(count)} محصول در سبد خرید شما`}
          </p>

          {lines.length === 0 ? (
            <div
              style={{
                background: "var(--white)",
                border: "1px dashed var(--line)",
                borderRadius: 14,
                padding: "40px 20px",
                textAlign: "center",
              }}
            >
              <p className="muted" style={{ margin: "0 0 18px" }}>
                هنوز محصولی به سبد اضافه نکرده‌اید. فروشگاه را مرور کنید.
              </p>
              <div style={{ display: "flex", gap: 10, justifyContent: "center", flexWrap: "wrap" }}>
                <Link href="/books" className="btn btn--primary">
                  فروشگاه کتاب ←
                </Link>
                <Link href="/courses" className="btn btn--light">
                  دوره‌های آموزشی ←
                </Link>
              </div>
            </div>
          ) : (
            <div style={{ display: "grid", gridTemplateColumns: "1fr 340px", gap: 30, alignItems: "start" }}>
              {/* Lignes du panier */}
              <div style={{ display: "grid", gap: 14 }}>
                {lines.map((line) => (
                  <div key={`${line.type}-${line.slug}`} className="card" style={{ flexDirection: "row", alignItems: "stretch" }}>
                    <div style={{ width: 120, flex: "none", overflow: "hidden" }}>
                      {line.type === "book" ? (
                        <BookCover titre={line.titre} auteur="" couleur={line.couleur} image={line.image} ratio="bandeau" />
                      ) : (
                        <div style={{ height: "100%", background: "var(--pine-l)", display: "grid", placeItems: "center", color: "var(--pine-d)" }}>
                          <Icon name="flask" size={32} />
                        </div>
                      )}
                    </div>
                    <div className="card-body" style={{ justifyContent: "center" }}>
                      <span className="badge" style={{ alignSelf: "flex-start", marginBottom: 6 }}>
                        {line.type === "book" ? "کتاب دیجیتال" : "دوره آموزشی"}
                      </span>
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4 }}>{line.titre}</strong>
                      <span className="meta" style={{ display: "block", marginBottom: 10 }}>{line.sousTitre}</span>
                      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", gap: 12 }}>
                        <span className="price">{toman(line.prix)}</span>
                        <button
                          type="button"
                          onClick={() => retirer(line.type, line.slug)}
                          style={{
                            background: "transparent",
                            border: "1px solid var(--line)",
                            borderRadius: 6,
                            padding: "6px 12px",
                            fontSize: "0.82rem",
                            color: "var(--danger)",
                            cursor: "pointer",
                          }}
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
                  style={{
                    background: "transparent",
                    border: "none",
                    color: "var(--mut)",
                    fontSize: "0.85rem",
                    cursor: "pointer",
                    padding: "10px 0",
                    textAlign: "start",
                  }}
                >
                  پاک‌کردن سبد خرید
                </button>
              </div>

              {/* Résumé */}
              <div
                style={{
                  background: "var(--white)",
                  border: "1px solid var(--line)",
                  borderRadius: 14,
                  padding: 24,
                  position: "sticky",
                  top: 100,
                }}
              >
                <h2 style={{ fontSize: "1.2rem", marginBottom: 18 }}>خلاصه سفارش</h2>
                <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 10, fontSize: "0.9rem" }}>
                  <span className="muted">تعداد محصولات</span>
                  <strong>{nombre(count)}</strong>
                </div>
                <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 18, fontSize: "0.9rem" }}>
                  <span className="muted">جمع کل</span>
                  <strong className="price">{toman(total)}</strong>
                </div>
                <hr style={{ border: "none", borderTop: "1px solid var(--line)", margin: "18px 0" }} />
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
              </div>
            </div>
          )}
        </div>
      </section>
    </main>
  );
}
