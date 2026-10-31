import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";
import JsonLd from "@/components/JsonLd";
import { lireCours, lireLivresPublies, lireFaq, lireArticlesResumes, urlSlugCours, urlSlugLivre } from "@/lib/catalog";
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
              آموزش فرمولاسیون <em>آرایشی و بهداشتی</em>؛
              <br />
              از ایده تا محصول
            </h1>
            <p className="hero__lede">
              دوره‌های ویدیویی، کتاب‌های تخصصی و مقاله‌های فرمولاسیون محصولات آرایشی و بهداشتی را بررسی کنید؛
              برای کلاس آنلاین زنده یا کارگاه حضوری، زمان و شرایط هر نوبت را پیش از ثبت‌نام تأیید کنید.
            </p>
            <div className="hero-actions">
              <Link href="/video-cosmetic-formulation-courses" className="btn btn--gold btn--lg">
                <Icon name="circle-play" size={19} />
                {num(tousLesCours.length)} دوره ویدیویی
              </Link>
              <Link href="/in-person-cosmetic-formulation-workshops" className="btn--outline-light">اطلاع از کارگاه حضوری</Link>
              <Link href="/online-cosmetic-formulation-courses" className="btn--outline-light">دوره‌های آنلاین فرمولاسیون</Link>
            </div>
          </div>

          <div className="hero-stats" role="list">
            {[
              { n: num(tousLesCours.length), t: "دوره ویدیویی" },
              { n: num(articles.length), t: "مقاله آموزشی" },
              { n: num(tousLesLivres.length), t: "کتاب دیجیتال" },
              { n: "۶", t: "حوزه آموزشی" },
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
              { i: "flask", t: "موضوع‌های تخصصی", d: "مقاله‌ها و دوره‌ها موضوعاتی مانند امولسیون، مواد اولیه، محصولات پوست و مو و کنترل کیفیت را پوشش می‌دهند." },
              { i: "book", t: "کتاب‌های دیجیتال", d: "مجموعه کتاب‌های PDF را بر اساس موضوع و توضیحات هر عنوان بررسی کنید." },
              { i: "file-text", t: "انتخاب با جزئیات", d: "سرفصل، سطح و مدت هر دوره را در صفحه اختصاصی آن ببینید." },
              { i: "infinity", t: "دسترسی آنلاین", d: "پس از تأیید سفارش، محتوای دیجیتال طبق شرایط استفاده در حساب کاربری قرار می‌گیرد." },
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
                دوره‌های ویدیویی را بر اساس موضوع، سطح، سرفصل و مدتِ درج‌شده در صفحه هر دوره مقایسه کنید.
              </p>
            </div>
            <Link href="/video-cosmetic-formulation-courses" className="link-more">
              مشاهده همه ۳۱ دوره
              <span aria-hidden="true">←</span>
            </Link>
          </div>

          <div className="grid grid--3 grid--loose">
            {cours.map((c) => (
              <Link key={c.slug} href={"/video-cosmetic-formulation-courses/" + urlSlugCours(c)} className="card" style={{ textDecoration: "none", color: "inherit" }}>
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
              <Link key={l.slug} href={"/books/" + urlSlugLivre(l)} className="card" style={{ textDecoration: "none", color: "inherit" }}>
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
          <p className="eyebrow">۰۳ — موضوع‌های آموزشی</p>
          <h2 style={{ maxWidth: "640px" }}>
            از شناخت مواد تا ارزیابی فرمولاسیون
          </h2>
          <div className="grid grid--4" style={{ marginTop: "40px" }}>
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

      {/* --------------------------- مقاله‌های منتخب --------------------------- */}
      <section className="section">
        <div className="container">
          <div className="section-head">
            <div>
              <p className="eyebrow">۰۴ — از دانشنامه شروع کنید</p>
              <h2>راهنماهای فرمولاسیون برای مسئله‌های واقعی</h2>
              <p className="lede" style={{ margin: "10px 0 0" }}>
                از عیب‌یابی امولسیون تا انتخاب نگهدارنده و طراحی شامپو؛ هر مقاله روی یک موضوع مشخص تمرکز دارد.
              </p>
            </div>
            <Link href="/blog" className="link-more">
              همه مقاله‌ها
              <span aria-hidden="true">←</span>
            </Link>
          </div>

          <div className="grid grid--3 grid--loose">
            {[
              { href: "/blog/why-cream-separates", title: "جدایش فاز کرم", text: "نشانه‌ها و علت‌های احتمالی ناپایداری امولسیون را از هم تفکیک کنید." },
              { href: "/blog/rheology-modifiers-gums-polymers-thixotropy", title: "رئولوژی و ویسکوزیته فرمول", text: "نقش پلیمرها و رفتار بافت در طراحی محصولات آرایشی را مرور کنید." },
              { href: "/blog/sulfate-free-shampoo-formulation-viscosity-salt-curve-foam", title: "فرمولاسیون شامپو", text: "سورفکتانت، ویسکوزیته و کف را در طراحی شامپو بررسی کنید." },
            ].map((item) => (
              <Link key={item.href} href={item.href} className="card" style={{ padding: 24, textDecoration: "none", color: "inherit" }}>
                <h3 className="card-title">{item.title}</h3>
                <p className="card-sub" style={{ margin: 0 }}>{item.text}</p>
                <span className="link-more" style={{ marginTop: "auto" }}>
                  خواندن مقاله
                  <span aria-hidden="true">←</span>
                </span>
              </Link>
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
              <h2>به‌دنبال یادگیری فرمولاسیون هستید؟</h2>
              <p>دوره‌های موجود و اطلاعات هرکدام را بررسی کنید؛ برای پرسش درباره انتخاب دوره با ما تماس بگیرید.</p>
            </div>
            <div className="cta-actions">
              <Link href="/video-cosmetic-formulation-courses" className="btn btn--gold btn--lg">
                مشاهده دوره‌ها
              </Link>
              <Link href="/contact" className="btn--outline-light">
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
