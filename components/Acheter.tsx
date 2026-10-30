"use client";

/* دکمه خرید مشترک (کتاب یا دوره) — سمت سرور ثبت می‌شود، مرورگر فقط درخواست می‌دهد.
   اگر کاربر وارد نشده باشد، به صفحه ورود هدایت می‌شود و پس از ورود برمی‌گردد. */

import { useState } from "react";

export default function Acheter(props: {
  type: "book" | "course";
  /** Stable internal identifier sent to the purchase API. */
  slug: string;
  /** Public English slug used in browser-facing routes. */
  urlSlug: string;
  titre: string;
  libelle?: string;
}) {
  const [enCours, setEnCours] = useState(false);
  const [erreur, setErreur] = useState<string | null>(null);
  const [ok, setOk] = useState(false);

  async function acheter() {
    setEnCours(true);
    setErreur(null);
    try {
      const res = await fetch("/api/purchase", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type: props.type, slug: props.slug }),
      });
      if (res.status === 401) {
        window.location.href = "/login?next=" + encodeURIComponent(window.location.pathname);
        return;
      }
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data.error || "خرید در حال حاضر ممکن نیست.");
      setOk(true);
      window.location.href =
        props.type === "book"
          ? "/books/confirmation/" + props.urlSlug
          : "/video-cosmetic-formulation-courses/" + props.urlSlug + "/learn";
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
      setEnCours(false);
    }
  }

  if (ok) {
    return (
      <div className="alert alert--ok" style={{ margin: 0 }}>
        ✓ خرید ثبت شد! در حال انتقال…
      </div>
    );
  }

  return (
    <div>
      <button type="button" className="btn btn--primary btn--block" disabled={enCours} onClick={acheter}>
        {enCours ? "در حال ثبت خرید…" : props.libelle || (props.type === "book" ? "خرید کتاب" : "ثبت‌نام در دوره")}
      </button>
      {erreur && (
        <p role="alert" style={{ color: "var(--danger)", fontSize: "0.88rem", margin: "10px 0 0", fontWeight: 700 }}>
          {erreur}
        </p>
      )}
    </div>
  );
}
