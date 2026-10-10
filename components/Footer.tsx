import Link from "next/link";

const columns = [
  { title: "مسیرهای یادگیری", links: [
    { href: "/courses", label: "دوره‌های ویدیویی" }, { href: "/in-person", label: "کارگاه حضوری" },
    { href: "/distance-learning", label: "کلاس آنلاین زنده" }, { href: "/books", label: "کتاب‌های دیجیتال" },
  ] },
  { title: "آکادمی", links: [
    { href: "/about", label: "داستان ما" }, { href: "/blog", label: "مجله آموزشی" },
    { href: "/faq", label: "پرسش‌های متداول" }, { href: "/contact", label: "تماس با ما" },
  ] },
  { title: "حساب و راهنما", links: [
    { href: "/account", label: "حساب و کتابخانه من" }, { href: "/login", label: "ورود به حساب" },
    { href: "/register", label: "ثبت‌نام رایگان" }, { href: "/admin/login", label: "ورود مدیران" },
  ] },
];

export default function Footer() {
  return (
    <footer className="site-footer">
      <div className="container">
        <div className="footer-intro">
          <div>
            <span className="eyebrow">کاسمتیک‌پرو / آکادمی فرمولاسیون</span>
            <h2>دانش را به <em>محصول</em> تبدیل کنید.</h2>
          </div>
          <Link href="/courses" className="btn btn--gold">کشف مسیرهای آموزشی ←</Link>
        </div>
        <div className="footer-grid">
          <div className="footer-about">
            <Link href="/" className="footer-brand">کاسمتیک‌پرو <span>✳</span></Link>
            <p>آموزش تخصصی فرمولاسیون آرایشی و بهداشتی؛ جایی برای یادگرفتن، آزمودن و ساختن با اطمینان بیشتر.</p>
            <span className="footer-about__tag">ساخته‌شده برای فرمولیست‌های فارسی‌زبان</span>
          </div>
          {columns.map((column) => <div key={column.title} className="footer-column">
            <h3>{column.title}</h3>
            <ul>{column.links.map((link) => <li key={link.href}><Link href={link.href}>{link.label}</Link></li>)}</ul>
          </div>)}
        </div>
        <div className="footer-bottom">
          <span>© {new Date().getFullYear()} کاسمتیک‌پرو. تمامی حقوق محفوظ است.</span>
          <div><Link href="/terms">شرایط استفاده</Link><Link href="/privacy">حریم خصوصی</Link></div>
        </div>
      </div>
    </footer>
  );
}
