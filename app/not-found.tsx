import type { Metadata } from "next";
import Link from "next/link";
import Icon from "@/components/Icon";

/**
 * Métadonnées de la page 404.
 *
 * Auparavant, `app/layout.tsx` déclarait `robots: { index: true, follow: true }`
 * pour tout le site : chaque réponse 404 contenait donc **deux** balises
 * robots contradictoires (`noindex` ajouté par Next pour `notFound()` et
 * `index, follow` hérité du layout). La directive globale a été retirée :
 * Next n'émet plus qu'une seule balise `noindex` (suivi autorisé par défaut),
 * et cette page porte enfin son propre titre et sa propre description.
 */
export const metadata: Metadata = {
  title: "صفحه پیدا نشد — کاسمتیک‌پرو",
  description:
    "نشانی درخواستی وجود ندارد یا جابه‌جا شده است؛ از فهرست دوره‌ها، کتاب‌ها و وبلاگ مسیر خود را ادامه دهید.",
};

export default function NotFound() {
  return (
    <main>
      <section className="error-404">
        <div style={{ maxWidth: 680, margin: "0 auto", padding: "90px 22px" }}>
          <span className="result-badge" aria-hidden="true" style={{ marginBottom: 22 }}>
            <Icon name="flask" size={30} />
          </span>
          <p className="code">خطای ۴۰۴ — ظرف آزمایشگاه خالی است</p>
          <h1 style={{ marginBlockEnd: 16 }}>این صفحه پیدا نشد</h1>
          <p style={{ marginBlockEnd: 34 }}>
            صفحه‌ای که به دنبال آن هستید حذف شده، جابه‌جا شده یا هرگز وجود نداشته است.
            از صفحه اصلی به دوره‌ها، کتاب‌ها و مقالات بروید.
          </p>
          <div className="hero-actions" style={{ justifyContent: "center" }}>
            <Link href="/" className="btn btn--gold">
              بازگشت به صفحه اصلی
            </Link>
            <Link href="/video-cosmetic-formulation-courses" className="btn--outline-light">
              مشاهده دوره‌ها
            </Link>
            <Link href="/blog" className="btn--outline-light">
              مقالات آزمایشگاه
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
}
