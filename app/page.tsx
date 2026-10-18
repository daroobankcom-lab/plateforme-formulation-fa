import Link from "next/link";
import BookCover from "@/components/BookCover";
import JsonLd from "@/components/JsonLd";
import { lireCours, lireLivresPublies, lireFaq } from "@/lib/catalog";
import { toman, num } from "@/lib/store";
import { alternates } from "@/lib/seo";

export const dynamic = "force-dynamic";

export const metadata = {
  ...alternates("/"),
};

export default function HomePage() {
  const cours = lireCours().slice(0, 3);
  const livres = lireLivresPublies().slice(0, 3);
  const faq = lireFaq().slice(0, 4);

  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";

  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@graph": [
            {
              "@type": "Organization",
              "@id": `${siteUrl}/#organization`,
              name: "کاسمتیک‌پرو",
              url: siteUrl,
              logo: `${siteUrl}/icon.svg`,
              description:
                "آکادمی تخصصی آموزش فرمولاسیون آرایشی و بهداشتی؛ دوره‌های عملی، کتاب‌های دیجیتال و پشتیبانی آزمایشگاهی.",
            },
            {
              "@type": "WebSite",
              "@id": `${siteUrl}/#website`,
              url: siteUrl,
              name: "کاسمتیک‌پرو",
              inLanguage: "fa",
              publisher: { "@id": `${siteUrl}/#organization` },
            },
          ],
        }}
      />
      {/* ------------------------------- هدر ------------------------------- */}
      <section style={{ position: "relative", overflow: "hidden", background: "var(--pine-dd)" }}>
        <img
          src="/images/hero-lab.jpg"
          alt=""
          aria-hidden="true"
          style={{
            position: "absolute",
            inset: 0,
            width: "100%",
            height: "100%",
            objectFit: "cover",
            opacity: 0.42,
          }}
        />
        <div className="container" style={{ position: "relative", padding: "96px 22px 88px", maxWidth: 1160 }}>
          <p className="eyebrow" style={{ color: "var(--sand-l)" }}>
            آکادمی تخصصی فرمولاسیون آرایشی و بهداشتی
          </p>
          <h1 style={{ color: "var(--white)", fontSize: "clamp(2rem, 4.6vw, 3.2rem)", maxWidth: 720, lineHeight: 1.45 }}>
            فرمولاسیون را حرفه‌ای بیاموزید؛ از ایده تا محصولی که می‌ماند
          </h1>
          <p style={{ color: "#d6e2dd", fontSize: "1.12rem", maxWidth: 620, lineHeight: 2, margin: "18px 0 32px" }}>
            دوره‌های کاربردی، کتاب‌های دیجیتال و آموزش گام‌به‌گام برای ساخت محصولات آرایشی و
            بهداشتی — با انضباط آزمایشگاهی، به زبان ساده.
          </p>
          <div style={{ display: "flex", flexWrap: "wrap", gap: 12 }}>
            <Link href="/courses" className="btn btn--gold">۳۱ دوره ویدیویی</Link>
            <Link href="/in-person" className="btn btn--ghost" style={{ color: "var(--white)", borderColor: "rgba(255,255,255,0.55)" }}>آموزش حضوری</Link>
            <Link href="/distance-learning" className="btn btn--ghost" style={{ color: "var(--white)", borderColor: "rgba(255,255,255,0.55)" }}>آموزش آنلاین زنده</Link>
          </div>

          <div
            style={{
              display: "flex",
              flexWrap: "wrap",
              gap: 36,
              marginTop: 52,
              color: "var(--sand-l)",
            }}
          >
            {[
              { n: "۳۱", t: "دوره ویدیویی تخصصی" },
              { n: "+۱٬۲۰۰", t: "هنرجوی فعال" },
              { n: "+۳", t: "کتاب دیجیتال" },
              { n: "۹۸٪", t: "رضایت هنرجویان" },
            ].map((s) => (
              <div key={s.t}>
                <div style={{ fontSize: "1.75rem", fontWeight: 800, lineHeight: 1.2 }}>{s.n}</div>
                <div style={{ color: "var(--sage)", fontSize: "0.88rem" }}>{s.t}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ---------------------------- ویژگی‌ها ---------------------------- */}
      <section className="section">
        <div className="container">
          <div className="grid grid--4">
            {[
              { i: "🧪", t: "آموزش کاربردی", d: "هر درس با پروتکل عملی و قابل اجرا در خانه یا آزمایشگاه." },
              { i: "📚", t: "منابع معتبر", d: "کتاب‌ها و جزوه‌هایی که از دل تجربه واقعی نوشته شده‌اند." },
              { i: "🎓", t: "گواهی‌نامه قابل استعلام", d: "در پایان هر دوره، گواهی دیجیتال رسمی صادر می‌شود." },
              { i: "♾️", t: "دسترسی مادام‌العمر", d: "خریدهای شما برای همیشه در حساب کاربری‌تان می‌مانند." },
            ].map((f) => (
              <div key={f.t} className="card" style={{ padding: 26 }}>
                <div style={{ fontSize: "1.8rem", marginBottom: 12 }}>{f.i}</div>
                <h3 style={{ fontSize: "1.05rem", marginBottom: 8 }}>{f.t}</h3>
                <p className="muted" style={{ margin: 0, fontSize: "0.92rem", lineHeight: 1.9 }}>
                  {f.d}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ----------------------------- دوره‌ها ----------------------------- */}
      <section className="section section--cream">
        <div className="container">
          <p className="eyebrow">دوره‌های ویژه</p>
          <h2 style={{ fontSize: "1.85rem" }}>مسیر یادگیری خود را آغاز کنید</h2>
          <p className="lede" style={{ marginBottom: 32 }}>
            از مبانی تا فرمولاسیون پیشرفته؛ هر دوره طراحی شده تا در پایان، محصول واقعی بسازید.
          </p>

          <div className="grid grid--3">
            {cours.map((c) => (
              <Link key={c.slug} href={"/courses/" + c.slug} className="card" style={{ textDecoration: "none", color: "inherit" }}>
                <div style={{ height: 150, background: teinteFond(c.couleur), display: "grid", placeItems: "center" }}>
                  <span style={{ fontSize: "2.4rem" }}>⚗️</span>
                </div>
                <div className="card-body">
                  <span className="badge" style={{ alignSelf: "flex-start", marginBottom: 10 }}>
                    {c.niveau}
                  </span>
                  <h3 className="card-title">{c.titre}</h3>
                  <p className="card-sub">{c.sousTitre}</p>
                  <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: "auto" }}>
                    <span className="price">{toman(c.prix)}</span>
                    <span className="meta">{num(c.dureeHeures)} ساعت</span>
                  </div>
                </div>
              </Link>
            ))}
          </div>

          <div className="center" style={{ marginTop: 32 }}>
            <Link href="/courses" className="btn btn--ghost">
              مشاهده همه دوره‌ها ←
            </Link>
          </div>
        </div>
      </section>

      {/* ------------------------------ کتاب‌ها ------------------------------ */}
      <section className="section">
        <div className="container">
          <p className="eyebrow">فروشگاه کتاب دیجیتال</p>
          <h2 style={{ fontSize: "1.85rem" }}>کتاب‌هایی که کنار دستتان می‌مانند</h2>
          <p className="lede" style={{ marginBottom: 32 }}>
            خرید فوری، دانلود نامحدود، دسترسی دائمی در «کتابخانه من».
          </p>

          <div className="grid grid--3">
            {livres.map((l) => (
              <Link key={l.slug} href={"/books/" + l.slug} className="card" style={{ textDecoration: "none", color: "inherit" }}>
                <div style={{ background: "var(--espresso)", height: 190, overflow: "hidden" }}>
                  <BookCover titre={l.titre} auteur={l.auteur} couleur={l.couleur} image={l.couverture} ratio="bandeau" />
                </div>
                <div className="card-body">
                  <h3 className="card-title">{l.titre}</h3>
                  <p className="card-sub">{l.sousTitre}</p>
                  <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: "auto" }}>
                    <span className="price">{toman(l.prix)}</span>
                    <span className="meta">
                      {num(l.pages)} صفحه · {l.format}
                    </span>
                  </div>
                </div>
              </Link>
            ))}
          </div>

          <div className="center" style={{ marginTop: 32 }}>
            <Link href="/books" className="btn btn--primary">
              ورود به فروشگاه کتاب ←
            </Link>
          </div>
        </div>
      </section>

      {/* ------------------------------ روش ما ------------------------------ */}
      <section className="section section--pine">
        <div className="container">
          <p className="eyebrow">روش آموزشی ما</p>
          <h2 style={{ fontSize: "1.85rem", maxWidth: 640 }}>
            یادگیری فرمولاسیون، یک مسیر چهارمرحله‌ای است
          </h2>
          <div className="grid grid--4" style={{ marginTop: 36 }}>
            {[
              { n: "۱", t: "درک مفاهیم", d: "چرا هر جزء در فرمول حضور دارد؟" },
              { n: "۲", t: "ساخت همراه مربی", d: "فرمول را خط‌به‌خط با هم می‌سازیم." },
              { n: "۳", t: "آزمون و عیب‌یابی", d: "پایداری را می‌سنجیم و اصلاح می‌کنیم." },
              { n: "۴", t: "محصول نهایی", d: "خروجی شما: فرمولی قابل تولید و مستند." },
            ].map((e) => (
              <div key={e.n}>
                <div
                  style={{
                    width: 46,
                    height: 46,
                    borderRadius: "50%",
                    background: "rgba(255,255,255,0.12)",
                    display: "grid",
                    placeItems: "center",
                    fontWeight: 800,
                    fontSize: "1.25rem",
                    color: "var(--sand-l)",
                    marginBottom: 14,
                  }}
                >
                  {e.n}
                </div>
                <h3 style={{ fontSize: "1.05rem" }}>{e.t}</h3>
                <p style={{ margin: 0, fontSize: "0.92rem", lineHeight: 1.9 }}>{e.d}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ----------------------------- نظرات ----------------------------- */}
      <section className="section">
        <div className="container">
          <p className="eyebrow">تجربه هنرجویان</p>
          <h2 style={{ fontSize: "1.85rem", marginBottom: 32 }}>آن‌ها چه می‌گویند</h2>
          <div className="grid grid--3">
            {[
              {
                t: "برای اولین بار توانستم فرمول کرم خودم را بنویسم و بعد از دو ماه هم پایدار بماند. انضباط آزمایشگاهی این دوره واقعاً فرق می‌کند.",
                n: "مریم احمدی",
                r: "فرمولیست مستقل",
              },
              {
                t: "کتاب امولسیون‌ها مثل یک مربی کنار میز کارم است؛ هر وقت کرمی می‌شکند، اول همان جدول‌ها را چک می‌کنم.",
                n: "سارا کریمی",
                r: "بنیان‌گذار برند مراقبت پوست",
              },
              {
                t: "پشتیبانی آموزشی دقیق و سریع است. سؤالاتم در همان جلسه پاسخ داده می‌شد و این برای من ارزش زیادی داشت.",
                n: "علی رضایی",
                r: "دانش‌آموخته دوره شوینده‌ها",
              },
            ].map((v) => (
              <div key={v.n} className="card" style={{ padding: 26 }}>
                <div style={{ color: "var(--brass)", fontSize: "1.2rem", marginBottom: 10 }}>★★★★★</div>
                <p style={{ margin: "0 0 18px", lineHeight: 2, fontSize: "0.95rem" }}>{v.t}</p>
                <div style={{ marginTop: "auto" }}>
                  <strong style={{ display: "block" }}>{v.n}</strong>
                  <span className="meta">{v.r}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ------------------------------- FAQ ------------------------------- */}
      <section className="section section--cream">
        <div className="container">
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", flexWrap: "wrap", gap: 12 }}>
            <h2 style={{ fontSize: "1.75rem", margin: 0 }}>پرسش‌های متداول</h2>
            <Link href="/faq">مشاهده همه پرسش‌ها ←</Link>
          </div>
          <div style={{ marginTop: 26, display: "grid", gap: 12 }}>
            {faq.map((f) => (
              <details
                key={f.q}
                style={{
                  background: "var(--white)",
                  border: "1px solid var(--line)",
                  borderRadius: 12,
                  padding: "16px 20px",
                }}
              >
                <summary style={{ cursor: "pointer", fontWeight: 800, fontSize: "1rem" }}>{f.q}</summary>
                <p style={{ margin: "12px 0 0", lineHeight: 2, color: "var(--mut)", fontSize: "0.95rem" }}>{f.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      {/* ------------------------------- CTA ------------------------------- */}
      <section className="section section--tight">
        <div className="container">
          <div
            style={{
              background: "var(--pine)",
              borderRadius: 18,
              padding: "46px 40px",
              display: "flex",
              flexWrap: "wrap",
              gap: 20,
              alignItems: "center",
              justifyContent: "space-between",
            }}
          >
            <div>
              <h2 style={{ color: "var(--white)", fontSize: "1.55rem", marginBottom: 8 }}>
                آماده‌اید اولین فرمول خود را بسازید؟
              </h2>
              <p style={{ color: "#d6e2dd", margin: 0 }}>
                همین امروز ثبت‌نام کنید و از دوره مبانی شروع کنید.
              </p>
            </div>
            <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
              <Link href="/register" className="btn btn--gold">
                ثبت‌نام رایگان
              </Link>
              <Link href="/contact" className="btn btn--light">
                مشاوره رایگان
              </Link>
            </div>
          </div>
        </div>
      </section>
    </main>
  );
}

function teinteFond(nom: string): string {
  const teintes: Record<string, string> = {
    pin: "var(--mint-l)",
    laiton: "var(--brass-l)",
    argile: "var(--blush-l)",
    prune: "var(--orchid-l)",
    sauge: "var(--mint)",
    encre: "var(--mist)",
  };
  return teintes[(nom || "").toLowerCase()] || "var(--mint-l)";
}
