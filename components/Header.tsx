"use client";

/* سربرگ سایت — نسخه ۲ (RTL)
 *
 * Refonte visuelle complète : en-tête encre (vert forêt quasi noir) avec
 * filet safran, navigation à soulignement actif, panneau mobile plein
 * large. La logique est identique à la version précédente : mêmes liens,
 * détection de session via /api/auth/me, état du menu, aria-*.
 */

import { useEffect, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import CartIcon from "./CartIcon";
import Icon from "./Icon";

/* «خانه» از فهرست برداشته شده است: نشان (لوگو) تنها راه بازگشت به صفحهٔ
   اصلی است. همین آرایه در منوی دسکتاپ و منوی موبایل رندر می‌شود، پس هر دو
   فهرست با هم هم‌خوان می‌مانند. */
const LIENS = [
  { href: "/video-cosmetic-formulation-courses", label: "ویدیویی" },
  { href: "/in-person-cosmetic-formulation-workshops", label: "حضوری" },
  { href: "/online-cosmetic-formulation-courses", label: "آنلاین" },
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
    <header className="site-header">
      <div className="container header-row">
        <Link href="/" className="brand">
          <span className="brand__mark" aria-hidden="true">ک</span>
          <span>
            <strong className="brand__name">کاسمتیک‌پرو</strong>
            <small className="brand__tag">آموزش فرمولاسیون آرایشی</small>
          </span>
        </Link>

        <nav className="nav-desktop" aria-label="ناوبری اصلی">
          {LIENS.map((l) => (
            <Link
              key={l.href}
              href={l.href}
              className="nav-link"
              aria-current={estIci(l.href) ? "page" : undefined}
            >
              {l.label}
            </Link>
          ))}
        </nav>

        <div className="nav-actions">
          <CartIcon />
          {connecte ? (
            <Link href="/account" className="btn btn--gold btn--sm">
              حساب کاربری
            </Link>
          ) : (
            <>
              <Link href="/login" className="btn btn--sm header-login">
                ورود
              </Link>
              <Link href="/register" className="btn btn--gold btn--sm">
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
          >
            <Icon name={ouvert ? "close" : "menu"} size={20} />
          </button>
        </div>
      </div>

      <nav
        id="main-navigation-mobile"
        className="container nav-mobile"
        hidden={!ouvert}
        aria-label="ناوبری موبایل"
      >
        {LIENS.map((l) => (
          <Link key={l.href} href={l.href} onClick={() => setOuvert(false)}>
            {l.label}
          </Link>
        ))}
      </nav>

      <style>{`
        .header-login { background: transparent; color: var(--inverse-fg); border-color: var(--inverse-border); }
        .header-login:hover { background: rgba(242,239,228,.12); color: var(--inverse-fg-strong); }
      `}</style>
    </header>
  );
}
