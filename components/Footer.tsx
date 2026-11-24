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
      { href: "/video-cosmetic-formulation-courses", label: "۳۱ دوره ویدیویی" },
      { href: "/in-person-cosmetic-formulation-workshops", label: "آموزش حضوری" },
      { href: "/online-cosmetic-formulation-courses", label: "دوره‌های آنلاین" },
      { href: "/books", label: "کتاب‌های دیجیتال" },
    ],
  },
  {
    titre: "دوره‌های پرطرفدار",
    liens: [
      { href: "/video-cosmetic-formulation-courses/pre-formulation-and-product-design", label: "پیش‌فرمولاسیون و طراحی محصول" },
      { href: "/video-cosmetic-formulation-courses/emulsion-formulation-and-texture", label: "امولسیون‌های O/W و W/O" },
      { href: "/video-cosmetic-formulation-courses/humectants-and-skin-hydration", label: "هومکتانت‌ها و آبرسانی پوست" },
      { href: "/video-cosmetic-formulation-courses/emollients-esters-and-spreadability", label: "امولینت‌ها و روغن‌های گیاهی" },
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
      { href: "/knowledge-base", label: "دانشنامۀ تخصصی" },
      { href: "/knowledge-base/formulations", label: "فرمول‌های مرجع" },
      { href: "/knowledge-base/ingredients", label: "دایرة‌المعارف مواد اولیه" },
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
      { href: "/login", label: "ورود / ثبت‌نام" },
    ],
  },
  {
    titre: "قوانین",
    liens: [
      { href: "/terms", label: "شرایط استفاده" },
      { href: "/privacy", label: "سیاست حریم خصوصی" },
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
            {/* Logotype « زیبولوژی » — même fichier que l'en-tête (réf. 9). */}
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img
              className="footer-logo"
              src="/images/brand/zibology-logo-header.png"
              alt="زیبولوژی (Zibology)"
              height={30}
            />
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
        <span>© {new Date().getFullYear()} زیبولوژی — تمام حقوق محفوظ است.</span>
        <span>
          ساخته‌شده با <span className="footer-heart">♥</span> برای فرمولیست‌های فارسی‌زبان
        </span>
      </div>
    </footer>
  );
}
