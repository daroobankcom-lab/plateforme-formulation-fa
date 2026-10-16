import Link from "next/link";

export default function NotFound() {
  return (
    <main>
      <section
        style={{
          background: "#143024",
          color: "#E4EFE7",
          textAlign: "center",
          padding: "120px 22px",
        }}
      >
        <div style={{ maxWidth: 640, margin: "0 auto" }}>
          <p
            style={{
              fontSize: 14,
              fontWeight: 700,
              letterSpacing: 2,
              color: "#e8d5a8",
              margin: "0 0 16px",
            }}
          >
            خطا ۴۰۴
          </p>
          <h1 style={{ fontSize: 40, fontWeight: 800, margin: "0 0 16px", lineHeight: 1.3 }}>
            این صفحه پیدا نشد
          </h1>
          <p style={{ fontSize: 16, lineHeight: 1.9, color: "#9db0a8", margin: "0 0 32px" }}>
            صفحه‌ای که به دنبال آن هستید حذف شده، جابه‌جا شده یا هرگز وجود نداشته است.
            از صفحه اصلی به دوره‌ها، کتاب‌ها و مقالات بروید.
          </p>
          <div
            style={{
              display: "flex",
              gap: 12,
              justifyContent: "center",
              flexWrap: "wrap",
            }}
          >
            <Link
              href="/"
              style={{
                background: "#e8d5a8",
                color: "#143024",
                padding: "12px 28px",
                borderRadius: 999,
                fontWeight: 700,
                fontSize: 14,
              }}
            >
              بازگشت به صفحه اصلی
            </Link>
            <Link
              href="/courses"
              style={{
                border: "1px solid #9db0a8",
                color: "#E4EFE7",
                padding: "12px 28px",
                borderRadius: 999,
                fontWeight: 700,
                fontSize: 14,
              }}
            >
              مشاهده دوره‌ها
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
}
