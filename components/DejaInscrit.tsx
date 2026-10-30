"use client";

/* نوار «ثبت‌نام کرده‌اید» روی صفحهٔ دوره — اگر کاربر واردشده این دوره را خرابیده
   باشد، خرید تکراری پیشنهاد نمی‌شود و درِ فضای آموزشی باز می‌شود.
   Vérification côté client via /api/account ; la vraie garde reste serveur. */

import { useEffect, useState } from "react";
import Link from "next/link";

export default function DejaInscrit({ slug, urlSlug }: { slug: string; urlSlug: string }) {
  const [inscrit, setInscrit] = useState(false);

  useEffect(() => {
    let annule = false;
    fetch("/api/account", { cache: "no-store" })
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (annule || !data?.user) return;
        const cours: { slug: string }[] = data.courses || [];
        if (cours.some((c) => c.slug === slug)) setInscrit(true);
      })
      .catch(() => {});
    return () => {
      annule = true;
    };
  }, [slug]);

  if (!inscrit) return null;

  return (
    <div className="espace-cta" role="status">
      <p style={{ margin: "0 0 10px", fontWeight: 700 }}>✓ شما در این دوره ثبت‌نام کرده‌اید</p>
      <Link className="btn btn--primary btn--block" href={`/video-cosmetic-formulation-courses/${urlSlug}/learn`}>
        ورود به فضای آموزشی ←
      </Link>
    </div>
  );
}
