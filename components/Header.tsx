"use client";

/* سربرگ سایت — نسخه ۳ (RTL)
 *
 * چیدمان موبایل (≤۱۱۲۰px): همبرگر در سمت چپ، نشان (لوگو) دقیقاً در مرکز،
 * دکمهٔ ورود در سمت راست — سبد خرید و سایر دکمه‌ها فقط در دسکتاپ دیده
 * می‌شوند. دسکتاپ همان چیدمان قبلی را دارد (نشان راست، ناوبری وسط،
 * اقدامات چپ). دکمهٔ «ورود / ثبت‌نام» (مسیر واحد سایت) به‌جای رفتن به
 * صفحهٔ /login، پنجرهٔ ورود/ثبت‌نام پیامکی (مودال) را همان‌جا باز
 * می‌کند. */

import { useEffect, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import CartIcon from "./CartIcon";
import Icon from "./Icon";
import ModaleConnexion from "./ModaleConnexion";

/* «خانه» از فهرست برداشته شده است: نشان (لوگو) تنها راه بازگشت به صفحهٔ
   اصلی است. همین آرایه در منوی دسکتاپ و منوی موبایل رندر می‌شود، پس هر دو
   فهرست با هم هم‌خوان می‌مانند. */
const LIENS = [
  { href: "/video-cosmetic-formulation-courses", label: "ویدیویی" },
  { href: "/in-person-cosmetic-formulation-workshops", label: "حضوری" },
  { href: "/online-cosmetic-formulation-courses", label: "آنلاین" },
  { href: "/books", label: "کتاب‌ها" },
  { href: "/knowledge-base", label: "دانشنامه" },
  { href: "/blog", label: "وبلاگ" },
  { href: "/about", label: "درباره ما" },
  { href: "/contact", label: "تماس" },
];

export default function Header() {
  const chemin = usePathname();
  const [ouvert, setOuvert] = useState(false);
  const [connecte, setConnecte] = useState(false);
  const [modaleOuverte, setModaleOuverte] = useState(false);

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
        <Link href="/" className="brand brand--logo" aria-label="زیبولوژی — صفحهٔ اصلی">
          {/* Logotype « زیبولوژی » — mot central du logo référence 9,
              fichier graphique réel détouré ivoire (fond sombre de l'en-tête). */}
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img className="brand-logo" src="/images/brand/zibology-logo-header.png" alt="زیبولوژی (Zibology) — آموزش فرمولاسیون آرایشی و بهداشتی" />
          <small className="brand__tag brand-logo__tag">آموزش فرمولاسیون آرایشی</small>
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
            <button
              type="button"
              className="btn btn--gold btn--sm header-auth"
              onClick={() => setModaleOuverte(true)}
            >
              <span className="header-auth__complet">ورود / ثبت‌نام</span>
              <span className="header-auth__court">ورود</span>
            </button>
          )}
        </div>

        {/*
          همبرگر آخرین فرزند ردیف است: در دسکتاپ (RTL) دورترین لبهٔ چپ را
          می‌گیرد — دقیقاً مثل چیدمان قبلی. در موبایل، شبکهٔ سه‌ستونه با
          direction:ltr آن را به ستون چپ منتقل می‌کند (globals.css).
        */}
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

      <nav
        id="main-navigation-mobile"
        className="container nav-mobile"
        hidden={!ouvert}
        aria-label="ناوبری موبایل"
      >
        {/* Marque en tête du menu mobile — même logotype que la barre. */}
        <Link href="/" onClick={() => setOuvert(false)} className="nav-mobile__brand">
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img className="brand-logo" src="/images/brand/zibology-logo-header.png" alt="زیبولوژی (Zibology)" />
        </Link>
        {LIENS.map((l) => (
          <Link key={l.href} href={l.href} onClick={() => setOuvert(false)}>
            {l.label}
          </Link>
        ))}
      </nav>

      {/* پنجرهٔ ورود/ثبت‌نام با کد پیامکی — روی همین صفحه باز می‌شود */}
      <ModaleConnexion ouvert={modaleOuverte} onFermer={() => setModaleOuverte(false)} />

      <style>{`
        .header-auth__court { display: none; }
        @media (max-width: 1120px) {
          .header-auth__complet { display: none; }
          .header-auth__court { display: inline; }
        }
      `}</style>
    </header>
  );
}
