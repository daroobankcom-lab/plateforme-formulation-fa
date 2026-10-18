"use client";

/* سربرگ سایت — RTL، منوی موبایل و وضعیت ورود کاربر */

import { useEffect, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import CartIcon from "./CartIcon";

const LIENS = [
  { href: "/", label: "خانه" },
  { href: "/courses", label: "ویدیویی" },
  { href: "/in-person", label: "حضوری" },
  { href: "/distance-learning", label: "آنلاین" },
  { href: "/books", label: "کتاب‌ها" },
  { href: "/blog", label: "وبلاگ" },
  { href: "/about", label: "درباره ما" },
  { href: "/contact", label: "تماس" },
];

export default function Header() {
  const chemin = usePathname();
  const [ouvert, setOuvert] = useState(false);
  const [connecte, setConnecte] = useState(false);

  useEffect(() => {
    fetch("/api/auth/me")
      .then((r) => (r.ok ? r.json() : null))
      .then((d) => setConnecte(Boolean(d && d.authenticated)))
      .catch(() => setConnecte(false));
    setOuvert(false);
  }, [chemin]);

  const estIci = (href: string) =>
    href === "/" ? chemin === "/" : chemin === href || chemin.startsWith(href + "/");

  return (
    <header
      style={{
        position: "sticky",
        top: 0,
        zIndex: 50,
        background: "rgba(255,253,250,0.96)",
        backdropFilter: "blur(8px)",
        borderBottom: "1px solid var(--line)",
      }}
    >
      <div className="container header-row" style={{ display: "flex", direction: "rtl", justifyContent: "flex-start", alignItems: "center", gap: 14, minHeight: 68, flexWrap: "nowrap" }}>
        <Link href="/" style={{ display: "flex", alignItems: "center", gap: 10, textDecoration: "none" }}>
          <span
            style={{
              width: 40,
              height: 40,
              borderRadius: 10,
              background: "var(--pine)",
              color: "var(--white)",
              display: "grid",
              placeItems: "center",
              fontWeight: 800,
              fontSize: "1.15rem",
            }}
          >
            ک
          </span>
          <span style={{ display: "flex", flexDirection: "column", lineHeight: 1.3 }}>
            <strong style={{ color: "var(--ink)", fontSize: "1.06rem" }}>کاسمتیک‌پرو</strong>
            <small style={{ color: "var(--brass-d)", fontSize: "0.68rem", letterSpacing: "0.05em", fontWeight: 700 }}>
              آموزش فرمولاسیون آرایشی
            </small>
          </span>
        </Link>

        <nav style={{ display: "flex", direction: "rtl", justifyContent: "flex-start", gap: 2 }} className="nav-desktop" aria-label="ناوبری اصلی">
          {LIENS.map((l) => (
            <Link
              key={l.href}
              href={l.href}
              aria-current={estIci(l.href) ? "page" : undefined}
              style={{
                padding: "9px 9px",
                borderRadius: 999,
                fontWeight: estIci(l.href) ? 800 : 600,
                fontSize: "0.93rem",
                color: estIci(l.href) ? "var(--pine-d)" : "var(--ink)",
                background: estIci(l.href) ? "var(--pine-l)" : "transparent",
              }}
            >
              {l.label}
            </Link>
          ))}
        </nav>

        <div style={{ display: "flex", direction: "rtl", alignItems: "center", gap: 7 }} className="nav-actions">
          <CartIcon />
          {connecte ? (
            <Link href="/account" className="btn btn--primary btn--sm">
              حساب کاربری
            </Link>
          ) : (
            <>
              <Link href="/login" className="btn btn--ghost btn--sm">
                ورود
              </Link>
              <Link href="/register" className="btn btn--primary btn--sm">
                ثبت‌نام
              </Link>
            </>
          )}
          <button
            type="button"
            onClick={() => setOuvert(!ouvert)}
            aria-label={ouvert ? "بستن منو" : "باز کردن منو"}
            aria-expanded={ouvert}
            aria-controls="main-navigation-mobile"
            className="nav-burger"
            style={{
              display: "none",
              background: "var(--cream)",
              border: "1px solid var(--line)",
              borderRadius: 9,
              width: 42,
              height: 42,
              cursor: "pointer",
              fontSize: "1.15rem",
            }}
          >
            ☰
          </button>
        </div>
      </div>

      <nav
        id="main-navigation-mobile"
        className="container"
        hidden={!ouvert}
        style={{ paddingBottom: 14, direction: "rtl", textAlign: "right" }}
        aria-label="ناوبری موبایل"
      >
          {LIENS.map((l) => (
            <Link
              key={l.href}
              href={l.href}
              onClick={() => setOuvert(false)}
              style={{
                display: "block",
                padding: "11px 8px",
                borderBottom: "1px solid var(--line)",
                fontWeight: 700,
                color: "var(--ink)",
              }}
            >
              {l.label}
            </Link>
          ))}
      </nav>

      <style>{`
        @media (max-width: 1040px) {
          .nav-desktop { display: none !important; }
          .nav-burger { display: block !important; }
          .header-row { justify-content: flex-start !important; flex-wrap: wrap !important; padding-top: 8px; padding-bottom: 8px; }
          .nav-actions { margin-inline-start: 0 !important; }
        }
        @media (min-width: 1041px) {
          .nav-actions { margin-inline-start: 0 !important; }
        }
      `}</style>
    </header>
  );
}
