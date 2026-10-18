"use client";

/* صفحه شکست پرداخت */

import Link from "next/link";

export default function EchecPage() {
  return (
    <main>
      <section className="section">
        <div className="container" style={{ maxWidth: 600, textAlign: "center" }}>
          <div
            style={{
              background: "#fbecec",
              borderRadius: 16,
              padding: "36px 32px",
              marginBottom: 30,
            }}
          >
            <div
              style={{
                width: 72,
                height: 72,
                borderRadius: "50%",
                background: "var(--danger)",
                color: "var(--white)",
                display: "grid",
                placeItems: "center",
                margin: "0 auto 18px",
                fontSize: "2rem",
              }}
            >
              ✕
            </div>
            <h1 style={{ fontSize: "1.65rem", marginBottom: 8 }}>پرداخت انجام نشد</h1>
            <p className="muted" style={{ margin: 0 }}>
              مشکلی در پردازش پرداخت رخ داد. لطفاً دوباره تلاش کنید یا با پشتیبانی تماس بگیرید.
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
