"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import CartIcon from "./CartIcon";

const liens = [
  { href: "/", label: "خانه" },
  { href: "/courses", label: "دوره‌های ویدیویی" },
  { href: "/in-person", label: "کارگاه حضوری" },
  { href: "/distance-learning", label: "کلاس آنلاین" },
  { href: "/books", label: "کتابخانه" },
  { href: "/cart", label: "سبد خرید" },
  { href: "/blog", label: "مجله آموزشی" },
  { href: "/about", label: "درباره ما" },
  { href: "/contact", label: "تماس با ما" },
];

export default function Header() {
  const pathname = usePathname();
  const [open, setOpen] = useState(false);
  const [authenticated, setAuthenticated] = useState(false);

  useEffect(() => {
    let active = true;
    fetch("/api/auth/me")
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => { if (active) setAuthenticated(Boolean(data?.authenticated)); })
      .catch(() => { if (active) setAuthenticated(false); });
    setOpen(false);
    return () => { active = false; };
  }, [pathname]);

  useEffect(() => {
    if (!open) return;
    const closeOnEscape = (event: KeyboardEvent) => { if (event.key === "Escape") setOpen(false); };
    window.addEventListener("keydown", closeOnEscape);
    return () => window.removeEventListener("keydown", closeOnEscape);
  }, [open]);

  const current = (href: string) => href === "/" ? pathname === "/" : pathname === href || pathname.startsWith(`${href}/`);

  return (
    <header className="site-header">
      <div className="header-ribbon">
        <div className="container header-ribbon__inner">
          <span>آموزش فرمولاسیون، از دانستن تا ساختن</span>
          <Link href="/contact">برای انتخاب مسیر یادگیری راهنمایی می‌خواهید؟ <strong>با ما گفت‌وگو کنید ←</strong></Link>
        </div>
      </div>
      <div className="container header-main">
        <Link href="/" className="brand" aria-label="کاسمتیک‌پرو، صفحه اصلی">
          <span className="brand__mark" aria-hidden="true">ک<span>✳</span></span>
          <span className="brand__copy"><strong>کاسمتیک‌پرو</strong><small>آکادمی فرمولاسیون</small></span>
        </Link>
        <div className="header-main__aside">
          <span className="header-main__note">دانش علمی <span aria-hidden="true">/</span> تجربه عملی</span>
          <CartIcon />
          {authenticated ? <Link href="/account" className="btn btn--primary btn--sm">حساب کاربری ←</Link> : (
            <div className="header-auth">
              <Link href="/login" className="header-auth__login">ورود</Link>
              <Link href="/register" className="btn btn--primary btn--sm">شروع یادگیری ←</Link>
            </div>
          )}
          <button className="nav-toggle" type="button" aria-label={open ? "بستن منو" : "باز کردن منو"} aria-expanded={open} aria-controls="main-navigation" onClick={() => setOpen(!open)}>
            <span aria-hidden="true">{open ? "×" : "☰"}</span>
          </button>
        </div>
      </div>
      <nav id="main-navigation" className={`header-nav ${open ? "header-nav--open" : ""}`} aria-label="ناوبری اصلی">
        <div className="container header-nav__inner">
          {liens.map((link) => (
            <Link key={link.href} href={link.href} className={`header-nav__link ${current(link.href) ? "is-current" : ""}`} aria-current={current(link.href) ? "page" : undefined} onClick={() => setOpen(false)}>{link.label}</Link>
          ))}
          <div className="header-nav__mobile-auth">
            {authenticated ? <Link href="/account" onClick={() => setOpen(false)}>حساب کاربری</Link> : <><Link href="/login" onClick={() => setOpen(false)}>ورود</Link><Link href="/register" onClick={() => setOpen(false)}>ثبت‌نام رایگان</Link></>}
          </div>
        </div>
      </nav>
    </header>
  );
}
