"use client";

/* دکمهٔ خرید قدیمی دوره‌ها؛ اکنون از همان سبد و checkout امن استفاده می‌کند. */

import { useState } from "react";

export default function Acheter(props: {
  type: "book" | "course";
  /** Stable internal identifier used by the cart and purchase records. */
  slug: string;
  /** Public English slug retained for compatibility with callers. */
  urlSlug: string;
  titre: string;
  libelle?: string;
}) {
  const [enCours, setEnCours] = useState(false);
  const [erreur, setErreur] = useState<string | null>(null);

  async function acheter() {
    setEnCours(true);
    setErreur(null);
    try {
      // First persist the selected product in the same cart used by the book shop.
      const ajout = await fetch("/api/cart", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type: props.type, slug: props.slug }),
      });
      const ajoutData = await ajout.json().catch(() => ({}));
      if (!ajout.ok) throw new Error(ajoutData.error || "افزودن محصول به سبد خرید ناموفق بود.");

      const res = await fetch("/api/checkout", { method: "POST" });
      const data = await res.json().catch(() => ({}));

      if (res.status === 401) {
        window.location.href = "/login?next=" + encodeURIComponent("/cart");
        return;
      }
      if (res.status === 409 && data.redirection) {
        window.location.href = data.redirection;
        return;
      }
      if (!res.ok) throw new Error(data.error || "پرداخت در حال حاضر ممکن نیست.");
      if (typeof data.redirect !== "string" || !data.redirect) {
        throw new Error("نشانی ادامهٔ پرداخت از سرور دریافت نشد.");
      }

      window.location.href = data.redirect;
    } catch (e: unknown) {
      setErreur(e instanceof Error ? e.message : "خطایی رخ داد.");
      setEnCours(false);
    }
  }

  return (
    <div>
      <button type="button" className="btn btn--primary btn--block" disabled={enCours} onClick={acheter}>
        {enCours ? "در حال انتقال به پرداخت امن…" : props.libelle || (props.type === "book" ? "خرید کتاب" : "ثبت‌نام و پرداخت")}
      </button>
      {erreur && (
        <p role="alert" style={{ color: "var(--danger)", fontSize: "0.88rem", margin: "10px 0 0", fontWeight: 700 }}>
          {erreur}
        </p>
      )}
    </div>
  );
}
