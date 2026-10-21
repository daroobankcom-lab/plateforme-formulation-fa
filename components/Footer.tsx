import Link from "next/link";

/* پابرگ سایت — نسخه ۲ (RTL)
 *
 * La version SEO « optimisée » est conservée à l'identique : la marque
 * renvoie à l'accueil, les huit liens commerciaux (cours + livres) restent
 * en place, idem pour les colonnes ressources/compte/règles. Seuls le
 * gabarit et l'habillage changent : bandes sombres profondes, titres avec
 * filet safran, grille 4 colonnes.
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
      { href: "/courses/pre-formulation-design-strategie", label: "پیش‌فرمولاسیون و طراحی محصول" },
      { href: "/courses/emulsions-fondamentales-hipe-texture", label: "امولسیون‌های O/W و W/O" },
      { href: "/courses/humectants-hydratation-cutanee", label: "هومکتانت‌ها و آبرسانی پوست" },
      { href: "/courses/emollients-esters-huiles-etalement", label: "امولینت‌ها و روغن‌های گیاهی" },
    ],
  },
  {
    titre: "کتاب‌های مرجع",
    liens: [
      { href: "/books/khandan-fehrest-inci-fa", label: "خواندن فهرست INCI" },
      { href: "/books/arzyabi-hessi-paedari-fa", label: "ارزیابی حسی و پایداری" },
      { href: "/books/zad-aftab-spf-fa", label: "ضدآفتاب و فرمولاسیون SPF" },
      { href: "/books/pust-hassas-fa", label: "پوست حساس و قرمزی" },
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
    <footer className="site-footer">
      <div className="container footer-grid">
        <div className="footer-brand">
          {/* Le bloc de marque renvoie à l'accueil (choix SEO, conservé). */}
          <Link href="/" className="footer-brand__row">
            <span className="brand__mark" aria-hidden="true">ک</span>
            <strong style={{ color: "var(--inverse-fg-strong)", fontSize: "1.12rem" }}>کاسمتیک‌پرو</strong>
          </Link>
          <p>
            آموزش حرفه‌ای فرمولاسیون آرایشی و بهداشتی؛ از مبانی تا فرمولاسیون پیشرفته،
            با تمرکز بر کاربرد واقعی در آزمایشگاه.
          </p>
          <p className="meta" style={{ marginTop: 14, color: "var(--inverse-muted)" }}>
            دوره‌های ویدیویی · کارگاه حضوری · کلاس آنلاین زنده · کتاب دیجیتال
          </p>
        </div>

        {COLS.map((c) => (
          <div key={c.titre}>
            <h3 className="footer-title">{c.titre}</h3>
            <ul className="footer-links">
              {c.liens.map((l) => (
                <li key={l.href + l.label}>
                  <Link href={l.href}>{l.label}</Link>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>

      <div className="container footer-bottom">
        <span>© {new Date().getFullYear()} کاسمتیک‌پرو — تمام حقوق محفوظ است.</span>
        <span>
          ساخته‌شده با <span className="footer-heart">♥</span> برای فرمولیست‌های فارسی‌زبان
        </span>
      </div>
    </footer>
  );
}
