import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";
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
      <section className="hero">
        <img
          src="/images/hero-lab.jpg"
          alt=""
          aria-hidden="true"
          className="hero__bg"
        />
        <div className="hero__scrim" aria-hidden="true" />
        <div className="container hero__inner">
          <div className="hero__titles">
            <p className="eyebrow">آکادمی تخصصی فرمولاسیون آرایشی و بهداشتی</p>
            <h1>
              فرمولاسیون را <em>حرفه‌ای</em> بیاموزید؛
              <br />
              از ایده تا محصولی که می‌ماند
            </h1>
            <p className="hero__lede">
              دوره‌های کاربردی، کتاب‌های دیجیتال و آموزش گام‌به‌گام برای ساخت محصولات آرایشی و
              بهداشتی — با انضباط آزمایشگاهی، به زبان ساده.
            </p>
            <div className="hero-actions">
              <Link href="/courses" className="btn btn--gold btn--lg">
                <Icon name="circle-play" size={19} />
                ۳۱ دوره ویدیویی
              </Link>
              <Link href="/in-person" className="btn--outline-light">کارگاه حضوری</Link>
              <Link href="/distance-learning" className="btn--outline-light">کلاس آنلاین زنده</Link>
            </div>
          </div>

          <div className="hero-stats" role="list">
            {[
              { n: "۳۱", t: "دوره ویدیویی تخصصی" },
              { n: "+۱٬۲۰۰", t: "هنرجوی فعال" },
              { n: "۵۵", t: "کتاب دیجیتال" },
              { n: "۹۸٪", t: "رضایت هنرجویان" },
            ].map((s) => (
              <div className="stat" role="listitem" key={s.t}>
                <div className="stat__n">{s.n}</div>
                <div className="stat__t">{s.t}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ---------------------------- ویژگی‌ها ---------------------------- */}
      <section className="section section--tight">
        <div className="container">
          <div className="grid grid--4">
            {[
              { i: "flask", t: "آموزش کاربردی", d: "هر درس با پروتکل عملی و قابل اجرا در خانه یا آزمایشگاه." },
              { i: "book", t: "منابع معتبر", d: "کتاب‌ها و جزوه‌هایی که از دل تجربه واقعی نوشته شده‌اند." },
              { i: "award", t: "گواهی‌نامه قابل استعلام", d: "در پایان هر دوره، گواهی دیجیتال رسمی صادر می‌شود." },
              { i: "infinity", t: "دسترسی مادام‌العمر", d: "خریدهای شما برای همیشه در حساب کاربری‌تان می‌مانند." },
            ].map((f) => (
              <div key={f.t} className="feature-card">
                <span className="feature-icon" aria-hidden="true">
                  <Icon name={f.i as "flask"} size={22} />
                </span>
                <h3>{f.t}</h3>
                <p>{f.d}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ----------------------------- دوره‌ها ----------------------------- */}
      <section className="section">
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">۰۱ — دوره‌های ویژه</p>
              <h2>مسیر یادگیری خود را آغاز کنید</h2>
              <p className="lede" style={{ margin: "10px 0 0" }}>
                از مبانی تا فرمولاسیون پیشرفته؛ هر دوره طراحی شده تا در پایان، محصول واقعی بسازید.
              </p>
            </div>
            <Link href="/courses" className="link-more">
              مشاهده همه ۳۱ دوره
              <span aria-hidden="true">←</span>
            </Link>
          </div>

          <div className="grid grid--3 grid--loose">
            {cours.map((c) => (
              <Link key={c.slug} href={"/courses/" + c.slug} className="card" style={{ textDecoration: "none", color: "inherit" }}>
                <div className="card-media" style={{ height: 148, background: teinteFond(c.couleur) }}>
                  <span className="card-media__icon" aria-hidden="true">
                    <Icon name="flask" size={34} />
                  </span>
                  <small>{c.pole.replace(/^قطب [۰-۹0-9]+ — /, "")}</small>
                </div>
                <div className="card-body">
                  <span className="badge" style={{ alignSelf: "flex-start", marginBlockEnd: 10 }}>
                    {c.niveau}
                  </span>
                  <h3 className="card-title">{c.titre}</h3>
                  <p className="card-sub">{c.sousTitre}</p>
                  <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: "auto", gap: 10 }}>
                    <span className="price">{toman(c.prix)}</span>
                    <span className="meta">{num(c.dureeHeures)} ساعت</span>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* ------------------------------ کتاب‌ها ------------------------------ */}
      <section className="section section--cream">
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">۰۲ — فروشگاه کتاب دیجیتال</p>
              <h2>کتاب‌هایی که کنار دستتان می‌مانند</h2>
              <p className="lede" style={{ margin: "10px 0 0" }}>
                خرید فوری، دانلود نامحدود، دسترسی دائمی در «کتابخانه من».
              </p>
            </div>
            <Link href="/books" className="link-more">
              ورود به فروشگاه
              <span aria-hidden="true">←</span>
            </Link>
          </div>

          <div className="grid grid--3 grid--loose">
            {livres.map((l) => (
              <Link key={l.slug} href={"/books/" + l.slug} className="card" style={{ textDecoration: "none", color: "inherit" }}>
                <div style={{ background: "var(--espresso)", minHeight: 190, overflow: "hidden" }}>
                  <BookCover titre={l.titre} auteur={l.auteur} couleur={l.couleur} image={l.couverture} ratio="bandeau" />
                </div>
                <div className="card-body">
                  <h3 className="card-title">{l.titre}</h3>
                  <p className="card-sub">{l.sousTitre}</p>
                  <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: "auto", gap: 10 }}>
                    <span className="price">{toman(l.prix)}</span>
                    <span className="meta">
                      {num(l.pages)} صفحه · {l.format}
                    </span>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* ------------------------------ روش ما ------------------------------ */}
      <section className="section section--pine">
        <div className="container">
          <p className="eyebrow">۰۳ — روش آموزشی ما</p>
          <h2 style={{ maxWidth: "640px" }}>
            یادگیری فرمولاسیون، یک مسیر چهارمرحله‌ای است
          </h2>
          <div className="grid grid--4" style={{ marginTop: "40px" }}>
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
                    borderRadius: 12,
                    background: "rgba(242,239,228,0.10)",
                    border: "1px solid rgba(242,239,228,0.22)",
                    display: "grid",
                    placeItems: "center",
                    fontWeight: 800,
                    fontSize: "1.25rem",
                    color: "var(--saffron-300)",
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
          <p className="eyebrow">۰۴ — تجربه هنرجویان</p>
          <h2 style={{ marginBlockEnd: "32px" }}>آن‌ها چه می‌گویند</h2>
          <div className="grid grid--3 grid--loose">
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
              <figure key={v.n} className="card quote-card" style={{ margin: 0 }}>
                <div className="stars" aria-label="امتیاز ۵ از ۵" role="img">
                  {[...Array(5)].map((_, i) => (
                    <Icon key={i} name="star" size={15} />
                  ))}
                </div>
                <blockquote style={{ margin: 0 }}>{v.t}</blockquote>
                <figcaption>
                  <strong style={{ display: "block" }}>{v.n}</strong>
                  <span className="meta">{v.r}</span>
                </figcaption>
              </figure>
            ))}
          </div>
        </div>
      </section>

      {/* ------------------------------- FAQ ------------------------------- */}
      <section className="section section--cream">
        <div className="container">
          <div className="section-head">
            <h2 style={{ margin: 0 }}>پرسش‌های متداول</h2>
            <Link href="/faq" className="link-more">
              مشاهده همه پرسش‌ها
              <span aria-hidden="true">←</span>
            </Link>
          </div>
          <div className="faq-grid" style={{ marginTop: "26px" }}>
            {faq.map((f) => (
              <details key={f.q} className="faq-item">
                <summary>{f.q}</summary>
                <p>{f.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      {/* ------------------------------- CTA ------------------------------- */}
      <section className="section section--tight">
        <div className="container">
          <div className="cta-band">
            <div>
              <h2>آماده‌اید اولین فرمول خود را بسازید؟</h2>
              <p>همین امروز ثبت‌نام کنید و از دوره مبانی شروع کنید.</p>
            </div>
            <div className="cta-actions">
              <Link href="/register" className="btn btn--gold btn--lg">
                ثبت‌نام رایگان
              </Link>
              <Link href="/contact" className="btn--outline-light">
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
