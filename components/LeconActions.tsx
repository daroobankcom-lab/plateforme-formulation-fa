"use client";

/* دکمهٔ «این درس انجام شد» — وضعیت فقط سمت سرور و فقط برای خریدار ثبت می‌شود
   (/api/progress). Après clic : enchaînement automatique sur la leçon suivante. */

import { useState } from "react";

export default function LeconActions(props: {
  /** Stable internal course ID used by the progress API. */
  cours: string;
  /** Public English course slug used only to build browser URLs. */
  urlSlug: string;
  id: number;
  fait: boolean;
  suivant: number | null;
  peutNoter: boolean;
}) {
  const [busy, setBusy] = useState(false);
  const [erreur, setErreur] = useState<string | null>(null);

  async function envoyer(prochain: boolean) {
    setBusy(true);
    setErreur(null);
    try {
      const res = await fetch("/api/progress", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cours: props.cours, lecon: props.id, fait: true }),
      });
      if (res.status === 401) {
        window.location.href =
          "/login?next=" + encodeURIComponent(`/video-cosmetic-formulation-courses/${props.urlSlug}/learn/${props.id}`);
        return;
      }
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data?.error || "ثبت نشد؛ دوباره تلاش کنید.");
      window.location.href =
        prochain && props.suivant ? `/video-cosmetic-formulation-courses/${props.urlSlug}/learn/${props.suivant}` : `/video-cosmetic-formulation-courses/${props.urlSlug}/learn`;
    } catch (e) {
      setErreur(e instanceof Error ? e.message : "خطایی رخ داد.");
      setBusy(false);
    }
  }

  async function annuler() {
    setBusy(true);
    setErreur(null);
    try {
      const res = await fetch("/api/progress", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cours: props.cours, lecon: props.id, fait: false }),
      });
      if (res.ok) window.location.reload();
      else throw new Error("ثبت نشد.");
    } catch (e) {
      setErreur(e instanceof Error ? e.message : "خطایی رخ داد.");
      setBusy(false);
    }
  }

  if (!props.peutNoter) return null;

  return (
    <div className="lecon__actions">
      {props.fait ? (
        <>
          <span className="lecon__ok">✓ این درس انجام شده است</span>
          <button type="button" className="btn btn--light btn--sm" disabled={busy} onClick={annuler}>
            لغو علامت
          </button>
          {props.suivant ? (
            <button
              type="button"
              className="btn btn--primary btn--sm"
              disabled={busy}
              onClick={() => (window.location.href = `/video-cosmetic-formulation-courses/${props.urlSlug}/learn/${props.suivant}`)}
            >
              درس بعدی ←
            </button>
          ) : null}
        </>
      ) : (
        <button
          type="button"
          className="btn btn--primary"
          disabled={busy}
          onClick={() => envoyer(Boolean(props.suivant))}
        >
          {busy ? "در حال ثبت…" : props.suivant ? "این درس انجام شد — درس بعدی ←" : "این درس انجام شد — بازگشت به فضای دوره"}
        </button>
      )}
      {erreur && (
        <p role="alert" style={{ color: "var(--danger)", fontWeight: 700, margin: 0 }}>
          {erreur}
        </p>
      )}
    </div>
  );
}
