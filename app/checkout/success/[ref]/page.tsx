"use client";

/* صفحه موفقیت: دانلود خودکار پس از پرداخت */

import { use, useEffect, useState } from "react";
import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";

type OrderLine = {
  type: "book" | "course" | "formation";
  /** Stable product ID used by download and purchase APIs. */
  slug: string;
  /** Public English slug used by public links. */
  urlSlug: string;
  titre: string;
  sousTitre: string;
  prix: number;
  quantity: number;
  couleur?: string;
  couverture?: string | null;
};

type Order = {
  ref: string;
  email: string;
  lines: OrderLine[];
  total: number;
  statut: string;
  createdAt: string;
  paidAt?: string;
};

const nombre = (n: number) => new Intl.NumberFormat("fa-IR").format(n);
const toman = (n: number) => `${nombre(n)} تومان`;

export default function SuccessPage({ params }: { params: Promise<{ ref: string }> }) {
  // Next.js 15+ / 16 : `params` est une Promesse. L'ancien code lisait
  // `params.ref` directement → `undefined` → appel à /api/orders/undefined
  // → 404 → redirection systématique vers /account. La page de confirmation
  // ne s'affichait donc JAMAIS. `use()` déplie correctement la promesse.
  const { ref } = use(params);

  const [order, setOrder] = useState<Order | null>(null);
  const [chargement, setChargement] = useState(true);
  const [downloadStarted, setDownloadStarted] = useState(false);

  useEffect(() => {
    fetch(`/api/orders/${encodeURIComponent(ref)}`)
      .then((r) => (r.ok ? r.json() : null))
      .then((d) => {
        if (!d) {
          window.location.href = "/account";
          return;
        }
        setOrder(d);
        setChargement(false);
      })
      .catch(() => {
        window.location.href = "/account";
      });
  }, [ref]);

  // Télécharger automatiquement le premier livre
  useEffect(() => {
    if (order && !downloadStarted) {
      const books = order.lines.filter((l) => l.type === "book");
      if (books.length > 0) {
        // Déclencher le téléchargement du premier livre
        setTimeout(() => {
          const link = document.createElement("a");
          link.href = `/api/books/download/${books[0].slug}`;
          link.download = "";
          document.body.appendChild(link);
          link.click();
          document.body.removeChild(link);
          setDownloadStarted(true);
        }, 500);
      }
    }
  }, [order, downloadStarted]);

  if (chargement || !order) {
    return (
      <main>
        <section className="section">
          <div className="container center muted" role="status">
            در حال بارگذاری…
          </div>
        </section>
      </main>
    );
  }

  const books = order.lines.filter((l) => l.type === "book");
  const courses = order.lines.filter((l) => l.type === "course");
  const formations = order.lines.filter((l) => l.type === "formation");

  return (
    <main>
      <section className="section">
        <div className="container" style={{ maxWidth: 800 }}>
          {/* En-tête succès */}
          <div className="result-hero">
            <div className="result-badge" aria-hidden="true">
              <Icon name="check" size={30} />
            </div>
            <h1 style={{ marginBlockEnd: 8 }}>
              خرید شما با موفقیت ثبت شد
            </h1>
            <p>
              سفارش <strong dir="ltr">{order.ref}</strong> · {order.total > 0 ? toman(order.total) : "—"}
            </p>
          </div>

          {/* Téléchargement automatique */}
          {books.length > 0 && (
            <div
              className="alert alert--ok"
              style={{ marginBottom: 24, display: "flex", alignItems: "center", gap: 12 }}
            >
              <Icon name="download" size={24} />
              <div>
                <strong>دانلود خودکار شروع شد.</strong>
                <p style={{ margin: "4px 0 0", fontSize: "0.88rem" }}>
                  {books.length === 1
                    ? "فایل کتاب در حال دانلود است."
                    : `اولین کتاب در حال دانلود است. برای ${nombre(books.length - 1)} کتاب دیگر، از دکمه‌های زیر استفاده کنید.`}
                </p>
              </div>
            </div>
          )}

          {/* Livres achetés */}
          {books.length > 0 && (
            <div style={{ marginBottom: 34 }}>
              <h2 style={{ fontSize: "1.35rem", marginBottom: 16 }}>
                کتاب‌های خریداری‌شده ({nombre(books.length)})
              </h2>
              <div style={{ display: "grid", gap: 14 }}>
                {books.map((line) => (
                  <div key={line.slug} className="card row-card">
                    <div className="row-card__media">
                      <BookCover
                        titre={line.titre}
                        auteur=""
                        couleur={line.couleur || "pin"}
                        image={line.couverture}
                        ratio="bandeau"
                      />
                    </div>
                    <div className="card-body">
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4, lineHeight: 1.7 }}>
                        {line.titre}
                      </strong>
                      <span className="meta" style={{ display: "block", marginBottom: 12 }}>
                        {line.sousTitre}
                      </span>
                      <a href={`/api/books/download/${line.slug}`} className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start" }}>
                        <Icon name="download" size={16} />
                        دانلود {line.quantity > 1 ? `(${nombre(line.quantity)})` : ""}
                      </a>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Cours achetés */}
          {courses.length > 0 && (
            <div style={{ marginBottom: 34 }}>
              <h2 style={{ fontSize: "1.35rem", marginBottom: 16 }}>
                دوره‌های خریداری‌شده ({nombre(courses.length)})
              </h2>
              <div style={{ display: "grid", gap: 14 }}>
                {courses.map((line) => (
                  <div key={line.slug} className="card row-card">
                    <div className="row-card__media">
                      <div className="row-card__course">
                        <Icon name="flask" size={28} />
                      </div>
                    </div>
                    <div className="card-body">
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4, lineHeight: 1.7 }}>
                        {line.titre}
                      </strong>
                      <span className="meta" style={{ display: "block", marginBottom: 12 }}>
                        {line.sousTitre}
                      </span>
                      <Link href={`/video-cosmetic-formulation-courses/${line.urlSlug}`} className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start" }}>
                        شروع دوره ←
                      </Link>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Formations en ligne achetées */}
          {formations.length > 0 && (
            <div style={{ marginBottom: 34 }}>
              <h2 style={{ fontSize: "1.35rem", marginBottom: 16 }}>
                دوره‌های آنلاین خریداری‌شده ({nombre(formations.length)})
              </h2>
              <div style={{ display: "grid", gap: 14 }}>
                {formations.map((line) => (
                  <div key={line.slug} className="card row-card">
                    <div className="row-card__media">
                      <div className="row-card__course">
                        <Icon name="broadcast" size={28} />
                      </div>
                    </div>
                    <div className="card-body">
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4, lineHeight: 1.7 }}>
                        {line.titre}
                      </strong>
                      <span className="meta" style={{ display: "block", marginBottom: 12 }}>
                        {line.sousTitre}
                      </span>
                      <Link
                        href={`/online-cosmetic-formulation-courses/${line.slug}`}
                        className="btn btn--primary btn--sm"
                        style={{ alignSelf: "flex-start" }}
                      >
                        برنامهٔ دوره ←
                      </Link>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Actions */}
          <div style={{ display: "flex", gap: 12, flexWrap: "wrap", justifyContent: "center" }}>
            <Link href="/account" className="btn btn--primary">
              مشاهده حساب کاربری ←
            </Link>
            <Link href="/books" className="btn btn--light">
              ادامه خرید
            </Link>
          </div>

          <p className="muted center" style={{ marginTop: 24, fontSize: "0.85rem" }}>
            تمام خریدهای شما در بخش «کتابخانه من» حساب کاربری‌تان برای همیشه در دسترس هستند.
          </p>
        </div>
      </section>
    </main>
  );
}
