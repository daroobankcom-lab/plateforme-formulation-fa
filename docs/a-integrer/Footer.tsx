import Link from "next/link";

/* پابرگ سایت — RTL
 *
 * VERSION OPTIMISÉE POUR LE RÉFÉRENCEMENT (prête à intégrer)
 *
 * Trois modifications par rapport à la version actuelle :
 *
 *   1. Le bloc de marque devient un LIEN VERS L'ACCUEIL. Il ne l'était pas :
 *      la page d'accueil n'était donc présente dans aucun pied de page.
 *
 *   2. Deux colonnes ajoutées — « دوره‌های پرطرفدار » et « کتاب‌های مرجع ».
 *      Pourquoi : l'audit a montré que les fiches cours et livres ne
 *      recevaient aucun lien depuis le pied de page, alors que ce sont les
 *      pages à intention commerciale. Huit liens placés ici profitent à
 *      l'ensemble du site, puisque le pied de page figure sur chaque page.
 *
 *   3. Les cibles ont été choisies depuis les données réelles :
 *      les cours de niveau « مبتدی / همه سطوح » (meilleures portes d'entrée)
 *      et les ouvrages les plus complets par pagination.
 */

const COLS = [
  {
    titre: "آموزش",
    liens: [
      { href: "/", label: "صفحه اصلی" },
      { href: "/courses", label: "۳۱ دوره ویدیویی" },
      { href: "/in-person", label: "آموزش حضوری" },
      { href: "/distance-learning", label: "آموزش آنلاین زنده" },
      { href: "/books", label: "کتاب‌های دیجیتال" },
    ],
  },
  {
    titre: "دوره‌های پرطرفدار",
    liens: [
      { href: "/courses/pre-formulation-and-product-design", label: "پیش‌فرمولاسیون و طراحی محصول" },
      { href: "/courses/emulsion-formulation-and-texture", label: "امولسیون‌های O/W و W/O" },
      { href: "/courses/humectants-and-skin-hydration", label: "هومکتانت‌ها و آبرسانی پوست" },
      { href: "/courses/emollients-esters-and-spreadability", label: "امولینت‌ها و روغن‌های گیاهی" },
    ],
  },
  {
    titre: "کتاب‌های مرجع",
    liens: [
      { href: "/books/how-to-read-an-inci-list", label: "خواندن فهرست INCI" },
      { href: "/books/sensory-and-stability-testing", label: "ارزیابی حسی و پایداری" },
      { href: "/books/sunscreen-spf-formulation-for-iran", label: "ضدآفتاب و فرمولاسیون SPF" },
      { href: "/books/sensitive-skin-and-redness", label: "پوست حساس و قرمزی" },
    ],
  },
  {
    titre: "منابع",
    liens: [
      { href: "/blog", label: "وبلاگ آموزشی" },
      { href: "/faq", label: "پرسش‌های متداول" },
      { href: "/about", label: "درباره ما" },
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
    <footer style={{ background: "var(--pine-dd)", color: "var(--sage-l)", marginTop: 60 }}>
      <div className="container" style={{ padding: "56px 22px 30px" }}>
        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(auto-fit, minmax(180px, 1fr))",
            gap: 32,
          }}
        >
          <div>
            {/* 1. Le bloc de marque renvoie désormais vers l'accueil. */}
            <Link
              href="/"
              style={{ display: "flex", alignItems: "center", gap: 10, textDecoration: "none" }}
            >
              <span
                style={{
                  width: 40,
                  height: 40,
                  borderRadius: 10,
                  background: "var(--brass)",
                  color: "var(--white)",
                  display: "grid",
                  placeItems: "center",
                  fontWeight: 800,
                  fontSize: "1.15rem",
                }}
              >
                ک
              </span>
              <strong style={{ color: "var(--white)", fontSize: "1.12rem" }}>کاسمتیک‌پرو</strong>
            </Link>
            <p style={{ fontSize: "0.9rem", lineHeight: 1.9, marginTop: 14, color: "var(--sage)" }}>
              آموزش حرفه‌ای فرمولاسیون آرایشی و بهداشتی؛ از مبانی تا فرمولاسیون پیشرفته،
              با تمرکز بر کاربرد واقعی در آزمایشگاه.
            </p>
          </div>

          {COLS.map((c) => (
            <div key={c.titre}>
              <h3 style={{ color: "var(--white)", fontSize: "0.98rem", marginBottom: 14 }}>
                {c.titre}
              </h3>
              <ul style={{ listStyle: "none", margin: 0, padding: 0 }}>
                {c.liens.map((l) => (
                  <li key={l.href + l.label} style={{ marginBottom: 9 }}>
                    <Link href={l.href} style={{ color: "var(--sage)", fontSize: "0.88rem" }}>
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
            color: "var(--sage)",
          }}
        >
          <span>© {new Date().getFullYear()} کاسمتیک‌پرو — تمام حقوق محفوظ است.</span>
          <span>طراحی‌شده با ❤️ برای فرمولیست‌های فارسی‌زبان</span>
        </div>
      </div>
    </footer>
  );
}
