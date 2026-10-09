import Link from "next/link";

/* پابرگ سایت — RTL */

const COLS = [
  {
    titre: "آموزش",
    liens: [
      { href: "/courses", label: "همه دوره‌ها" },
      { href: "/courses/basics-cosmetic-formulation", label: "مبانی فرمولاسیون" },
      { href: "/courses/emulsions-creams-lotions", label: "امولسیون‌ها و کرم‌ها" },
      { href: "/books", label: "کتاب‌های دیجیتال" },
    ],
  },
  {
    titre: "منابع",
    liens: [
      { href: "/blog", label: "وبلاگ آموزشی" },
      { href: "/about", label: "درباره ما" },
      { href: "/faq", label: "پرسش‌های متداول" },
      { href: "/contact", label: "تماس با ما" },
    ],
  },
  {
    titre: "حساب کاربری",
    liens: [
      { href: "/account", label: "دوره‌ها و کتابخانه من" },
      { href: "/login", label: "ورود" },
      { href: "/register", label: "ثبت‌نام رایگان" },
    ],
  },
  {
    titre: "قوانین",
    liens: [
      { href: "/terms", label: "شرایط استفاده" },
      { href: "/privacy", label: "سیاست حریم خصوصی" },
      { href: "/admin/login", label: "ورود مدیران" },
    ],
  },
];

export default function Footer() {
  return (
    <footer style={{ background: "#12241e", color: "#d8e2dc", marginTop: 60 }}>
      <div className="container" style={{ padding: "56px 22px 30px" }}>
        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(auto-fit, minmax(190px, 1fr))",
            gap: 32,
          }}
        >
          <div>
            <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 14 }}>
              <span
                style={{
                  width: 40,
                  height: 40,
                  borderRadius: 10,
                  background: "var(--brass)",
                  color: "#fff",
                  display: "grid",
                  placeItems: "center",
                  fontWeight: 800,
                  fontSize: "1.15rem",
                }}
              >
                ک
              </span>
              <strong style={{ color: "#fff", fontSize: "1.12rem" }}>کاسمتیک‌پرو</strong>
            </div>
            <p style={{ fontSize: "0.9rem", lineHeight: 1.9, margin: 0, color: "#9db0a8" }}>
              آموزش حرفه‌ای فرمولاسیون آرایشی و بهداشتی؛ از مبانی تا فرمولاسیون پیشرفته،
              با تمرکز بر کاربرد واقعی در آزمایشگاه.
            </p>
          </div>

          {COLS.map((c) => (
            <div key={c.titre}>
              <h3 style={{ color: "#fff", fontSize: "0.98rem", marginBottom: 14 }}>{c.titre}</h3>
              <ul style={{ listStyle: "none", margin: 0, padding: 0 }}>
                {c.liens.map((l) => (
                  <li key={l.href + l.label} style={{ marginBottom: 9 }}>
                    <Link href={l.href} style={{ color: "#9db0a8", fontSize: "0.88rem" }}>
                      {l.label}
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>

        <div
          style={{
            marginTop: 40,
            paddingTop: 20,
            borderTop: "1px solid rgba(255,255,255,0.12)",
            display: "flex",
            flexWrap: "wrap",
            gap: 12,
            justifyContent: "space-between",
            fontSize: "0.82rem",
            color: "#7d9088",
          }}
        >
          <span>© {new Date().getFullYear()} کاسمتیک‌پرو — تمام حقوق محفوظ است.</span>
          <span>طراحی‌شده با ❤️ برای فرمولیست‌های فارسی‌زبان</span>
        </div>
      </div>
    </footer>
  );
}
