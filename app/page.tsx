import Link from "next/link";
import BookCover from "@/components/BookCover";
import JsonLd from "@/components/JsonLd";
import { lireCours, lireLivresPublies, lireFaq, lireArticlesResumes } from "@/lib/catalog";
import { toman, num } from "@/lib/store";
import { alternates, SITE_URL } from "@/lib/seo";

export const dynamic = "force-dynamic";

export const metadata = {
  ...alternates("/"),
  title: "آموزش فرمولاسیون آرایشی و بهداشتی | کاسمتیک‌پرو",
  description:
    "دوره‌های ویدیویی فرمولاسیون آرایشی و بهداشتی، اطلاعات کلاس آنلاین و کارگاه حضوری، کتاب‌های تخصصی و مقاله‌های تخصصی مواد اولیه، پوست، مو و کنترل کیفیت.",
};

export default function HomePage() {
  const tousLesCours = lireCours();
  const tousLesLivres = lireLivresPublies();
  const articles = lireArticlesResumes().filter((article) => !article.noindex);
  const cours = tousLesCours.slice(0, 3);
  const livres = tousLesLivres.slice(0, 3);
  const faq = lireFaq().slice(0, 4);

  const siteUrl = SITE_URL;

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
                "دوره‌های آموزشی، کتاب‌های دیجیتال و مقاله‌های تخصصی درباره فرمولاسیون محصولات آرایشی و بهداشتی.",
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
            آموزش فرمولاسیون آرایشی و بهداشتی؛ از ایده تا محصول
          </h1>
          <p style={{ color: "#d6e2dd", fontSize: "1.12rem", maxWidth: 620, lineHeight: 2, margin: "18px 0 32px" }}>
            دوره‌های ویدیویی، کتاب‌های تخصصی و مقاله‌های فرمولاسیون محصولات آرایشی و بهداشتی را بررسی کنید؛
            برای کلاس آنلاین زنده یا کارگاه حضوری، زمان و شرایط هر نوبت را پیش از ثبت‌نام تأیید کنید.
          </p>
          <div style={{ display: "flex", flexWrap: "wrap", gap: 12 }}>
            <Link href="/courses" className="btn btn--gold">{num(tousLesCours.length)} دوره ویدیویی</Link>
            <Link href="/in-person" className="btn btn--ghost" style={{ color: "var(--white)", borderColor: "rgba(255,255,255,0.55)" }}>اطلاع از کارگاه حضوری</Link>
            <Link href="/distance-learning" className="btn btn--ghost" style={{ color: "var(--white)", borderColor: "rgba(255,255,255,0.55)" }}>درخواست برنامه کلاس آنلاین</Link>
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
              { n: num(tousLesCours.length), t: "دوره ویدیویی" },
              { n: num(articles.length), t: "مقاله آموزشی" },
              { n: num(tousLesLivres.length), t: "کتاب دیجیتال" },
              { n: "۶", t: "حوزه آموزشی" },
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
              { i: "🧪", t: "موضوع‌های تخصصی", d: "مقاله‌ها و دوره‌ها موضوعاتی مانند امولسیون، مواد اولیه، محصولات پوست و مو و کنترل کیفیت را پوشش می‌دهند." },
              { i: "📚", t: "کتاب‌های دیجیتال", d: "مجموعه کتاب‌های PDF را بر اساس موضوع و توضیحات هر عنوان بررسی کنید." },
              { i: "🎓", t: "انتخاب با جزئیات", d: "سرفصل، سطح و مدت هر دوره را در صفحه اختصاصی آن ببینید." },
              { i: "♾️", t: "دسترسی آنلاین", d: "پس از تأیید سفارش، محتوای دیجیتال طبق شرایط استفاده در حساب کاربری قرار می‌گیرد." }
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
            دوره‌های ویدیویی را بر اساس موضوع، سطح، سرفصل و مدتِ درج‌شده در صفحه هر دوره مقایسه کنید.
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
          <p className="eyebrow">موضوع‌های آموزشی</p>
          <h2 style={{ fontSize: "1.85rem", maxWidth: 640 }}>
            از شناخت مواد تا ارزیابی فرمولاسیون
          </h2>
          <div className="grid grid--4" style={{ marginTop: 36 }}>
            {[
              { n: "۱", t: "مفاهیم پایه", d: "واژگان و اصولی را که در فرمولاسیون به‌کار می‌روند مرور کنید." },
              { n: "۲", t: "انتخاب مواد", d: "کارکرد مواد اولیه و نقش آن‌ها در فرمول را بررسی کنید." },
              { n: "۳", t: "طراحی و ارزیابی", d: "با سرفصل‌های طراحی فرمول و کنترل ویژگی‌های محصول آشنا شوید." },
              { n: "۴", t: "مطالعه بیشتر", d: "برای جزئیات هر موضوع، مقاله‌ها و دوره‌های مرتبط را ببینید." },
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

      {/* ------------------------- راهنماهای کاربردی ------------------------- */}
      <section className="section">
        <div className="container">
          <p className="eyebrow">از دانشنامه شروع کنید</p>
          <h2 style={{ fontSize: "1.85rem", marginBottom: 12 }}>راهنماهای فرمولاسیون برای مسئله‌های واقعی</h2>
          <p className="lede" style={{ marginBottom: 28 }}>
            از عیب‌یابی امولسیون تا انتخاب نگهدارنده و طراحی شامپو؛ هر مقاله روی یک موضوع مشخص تمرکز دارد.
          </p>
          <div className="grid grid--3">
            {[
              { href: "/blog/why-cream-separates", title: "جدایش فاز کرم", text: "نشانه‌ها و علت‌های احتمالی ناپایداری امولسیون را از هم تفکیک کنید." },
              { href: "/blog/rheology-modifiers-gums-polymers-thixotropy", title: "رئولوژی و ویسکوزیته فرمول", text: "نقش پلیمرها و رفتار بافت در طراحی محصولات آرایشی را مرور کنید." },
              { href: "/blog/sulfate-free-shampoo-formulation-viscosity-salt-curve-foam", title: "فرمولاسیون شامپو", text: "سورفکتانت، ویسکوزیته و کف را در طراحی شامپو بررسی کنید." },
            ].map((item) => (
              <Link key={item.href} href={item.href} className="card" style={{ padding: 24, textDecoration: "none", color: "inherit" }}>
                <h3 style={{ fontSize: "1.08rem" }}>{item.title}</h3>
                <p className="muted" style={{ margin: 0, lineHeight: 1.9 }}>{item.text}</p>
                <span style={{ display: "block", marginTop: 14, fontWeight: 800 }}>خواندن مقاله ←</span>
              </Link>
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
                به‌دنبال یادگیری فرمولاسیون هستید؟
              </h2>
              <p style={{ color: "#d6e2dd", margin: 0 }}>
                دوره‌های موجود و اطلاعات هرکدام را بررسی کنید؛ برای پرسش درباره انتخاب دوره با ما تماس بگیرید.
              </p>
            </div>
            <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
              <Link href="/courses" className="btn btn--gold">
                مشاهده دوره‌ها
              </Link>
              <Link href="/contact" className="btn btn--light">
                ارسال پرسش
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
