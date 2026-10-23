"use client";

/* صفحه شکست پرداخت */

import Link from "next/link";

export default function EchecPage() {
  return (
    <main>
      <section className="section">
        <div className="container" style={{ maxWidth: 600, textAlign: "center" }}>
          <div className="result-hero" style={{ background: "radial-gradient(36rem 16rem at 50% -30%, rgba(160,48,36,.45), transparent 70%), var(--forest-900)" }}>
            <div className="result-badge result-badge--fail" aria-hidden="true">
              <svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round"><path d="M18 6 6 18" /><path d="m6 6 12 12" /></svg>
            </div>
            <h1>پرداخت انجام نشد</h1>
            <p>
              مشکلی در پردازش پرداخت رخ داد. دوباره تلاش کنید یا با پشتیبانی تماس بگیرید — مبلغی از حساب شما کسر نشده است.
            </p>
          </div>

          <div style={{ display: "flex", gap: 12, justifyContent: "center", flexWrap: "wrap" }}>
            <Link href="/cart" className="btn btn--primary">
              بازگشت به سبد خرید ←
            </Link>
            <Link href="/contact" className="btn btn--light">
              تماس با پشتیبانی
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
}
