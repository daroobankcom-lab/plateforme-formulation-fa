import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";
import JsonLd from "@/components/JsonLd";
import { lireCours, lireLivresPublies, lireFaq, lireArticlesResumes, urlSlugCours, urlSlugLivre } from "@/lib/catalog";
import { categorieDeLivre } from "@/lib/librairie";
import { ATELIERS } from "@/lib/ateliers";
import { FORMATIONS_EN_LIGNE, cheminFormation } from "@/lib/formations-en-ligne";
import { visuelCours, srcRepli } from "@/lib/cours-images";
import { graineRequete, selection } from "@/lib/rotation";
import { toman, num, dateFa } from "@/lib/store";
import { alternates, SITE_URL } from "@/lib/seo";

export const dynamic = "force-dynamic";

export const metadata = {
  ...alternates("/"),
  title: "آموزش فرمولاسیون آرایشی و بهداشتی | کاسمتیک‌پرو",
  description:
    "دوره‌های ویدیویی، دوره‌های آنلاین و کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی، همراه با کتاب‌های تخصصی و مقاله‌های مواد اولیه، پوست، مو و کنترل کیفیت.",
};

/** Retire le préfixe « قطب ۱ — » : on n'affiche que le domaine. */
const domaine = (pole: string) => pole.replace(/^قطب [۰-۹0-9]+ — /, "");

export default function HomePage() {
  /* ---------------------------------------------------------------------- */
  /* Source unique : les mêmes fichiers que les pages de section.            */
  /* Aucun titre, prix ou visuel n'est recopié ici : toute modification      */
  /* faite dans `data/` ou `lib/formations-en-ligne` remonte automatiquement. */
  /* ---------------------------------------------------------------------- */
  const cours = lireCours();
  const livres = lireLivresPublies();
  const articles = lireArticlesResumes().filter((article) => !article.noindex);
  const formations = FORMATIONS_EN_LIGNE;
  const faq = lireFaq().slice(0, 4);

  /* Rotation : une graine par requête, puis un décalage par section pour que
     deux blocs ne tirent pas les mêmes éléments. */
  const graine = graineRequete();
  const vedette = selection(cours, 1, graine + 1)[0] as (typeof cours)[number] | undefined;
  const visuelVedette = vedette ? visuelCours(urlSlugCours(vedette)) : null;
  const coursChoisis = selection(
    cours.filter((c) => c.slug !== vedette?.slug),
    3,
    graine + 2,
    (c) => c.pole
  );
  const formationsChoisies = selection(formations, 3, graine + 3, (f) => f.famille);
  const ateliersChoisis = selection(ATELIERS, 3, graine + 4);
  const livresChoisis = selection(livres, 3, graine + 5, (l) => l.categorie ?? "—");
  const articlesChoisis = selection(articles, 3, graine + 6, (a) => a.categorie);

  const siteUrl = SITE_URL;

  const voies = [
    {
      href: "/video-cosmetic-formulation-courses",
      titre: "دوره‌های ویدیویی",
      desc: "درس‌های ضبط‌شده با سرفصل، سطح و مدت مشخص؛ تماشا از حساب کاربری.",
      compte: cours.length,
      unite: "دوره",
    },
    {
      href: "/online-cosmetic-formulation-courses",
      titre: "دوره‌های آنلاین",
      desc: "برنامهٔ کامل با کلاس زنده، تمرین و پرسش‌وپاسخ فنی در طول دوره.",
      compte: formations.length,
      unite: "برنامه",
    },
    {
      href: "/in-person-cosmetic-formulation-workshops",
      titre: "کارگاه‌های حضوری",
      desc: "کار عملی در آزمایشگاه؛ زمان، ظرفیت و شهریهٔ هر نوبت پیش از ثبت‌نام اعلام می‌شود.",
      compte: ATELIERS.length,
      unite: "محور",
    },
    {
      href: "/books",
      titre: "کتاب‌های تخصصی",
      desc: "مرجع دیجیتال فرمولاسیون، مواد اولیه و کنترل کیفیت؛ دانلود پس از خرید.",
      compte: livres.length,
      unite: "کتاب",
    },
    {
      href: "/blog",
      titre: "دانشنامهٔ مقاله‌ها",
      desc: "مقاله‌های رایگان دربارهٔ مواد اولیه، امولسیون، پوست، مو و ارزیابی فرمول.",
      compte: articles.length,
      unite: "مقاله",
    },
  ];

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
            {
              "@type": "EducationalOrganization",
              "@id": `${siteUrl}/#academie`,
              name: "آکادمی کاسمتیک‌پرو",
              url: siteUrl,
              parentOrganization: { "@id": `${siteUrl}/#organization` },
              hasOfferCatalog: {
                "@type": "OfferCatalog",
                name: "دوره‌های فرمولاسیون آرایشی و بهداشتی",
                numberOfItems: cours.length + formations.length,
              },
            },
          ],
        }}
      />

      {/* ------------------------------------------------------------------ */}
      {/* 1. هدر — چهار مسیر یادگیری + یک دورهٔ منتخب که در هر بازدید تغییر می‌کند */}
      {/* ------------------------------------------------------------------ */}
      <section className="hero hero--home">
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img src="/images/hero-lab.jpg" alt="" aria-hidden="true" className="hero__bg" />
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
              چهار مسیر آموزشی در یک مجموعه: دورهٔ ویدیویی، دورهٔ آنلاین، کارگاه حضوری و کتاب
              تخصصی؛ به‌همراه دانشنامهٔ رایگان مقاله‌ها. هر مسیر موضوع، سطح و شرایط خودش را دارد و پیش
              از خرید می‌توانید سرفصل و مدت آن را ببینید.
            </p>
            <div className="hero-actions">
              <Link href="/video-cosmetic-formulation-courses" className="btn btn--gold btn--lg">
                <Icon name="circle-play" size={19} />
                {num(cours.length)} دورهٔ ویدیویی
              </Link>
              <Link href="/online-cosmetic-formulation-courses" className="btn btn--outline-light">
                {num(formations.length)} دورهٔ آنلاین
              </Link>
              <Link href="/in-person-cosmetic-formulation-workshops" className="btn btn--outline-light">
                کارگاه حضوری
              </Link>
            </div>
          </div>

          {vedette ? (
            <aside className="acc-spot">
              <div className="acc-spot__tete">
                <span className="acc-spot__label">دورهٔ منتخب</span>
                <span className="acc-spot__hint">در هر بازدید، یک دوره از میان {num(cours.length)} دوره</span>
              </div>

              <Link
                href={`/video-cosmetic-formulation-courses/${urlSlugCours(vedette)}`}
                className="acc-spot__carte"
              >
                <span className="acc-spot__media">
                  {visuelVedette ? (
                    <picture>
                      <source srcSet={visuelVedette.src} type="image/webp" />
                      {/* eslint-disable-next-line @next/next/no-img-element */}
                      <img
                        src={srcRepli(visuelVedette.src)}
                        alt={visuelVedette.alt}
                        width={1200}
                        height={800}
                        loading="eager"
                        decoding="async"
                      />
                    </picture>
                  ) : (
                    <span className="acc-spot__sans" aria-hidden="true" />
                  )}
                  <span className="acc-spot__pole">{domaine(vedette.pole)}</span>
                </span>

                <span className="acc-spot__corps">
                  <span className="acc-spot__meta">
                    <span className="badge badge--inverse">{vedette.niveau}</span>
                    <span>
                      {num(vedette.seances)} بخش · {num(vedette.dureeHeures)} ساعت
                    </span>
                  </span>
                  <span className="acc-spot__titre">{vedette.titre}</span>
                  <span className="acc-spot__sous">{vedette.sousTitre}</span>
                  <span className="acc-spot__pied">
                    <span className="price">{toman(vedette.prix)}</span>
                    <span className="acc-spot__cta">
                      برنامه و سرفصل
                      <span aria-hidden="true">←</span>
                    </span>
                  </span>
                </span>
              </Link>
            </aside>
          ) : null}
        </div>

        <div className="container">
          <ul className="acc-stats" aria-label="محتوای آکادمی در یک نگاه">
            {[
              { n: cours.length, t: "دورهٔ ویدیویی" },
              { n: formations.length, t: "دورهٔ آنلاین" },
              { n: ATELIERS.length, t: "محور کارگاه حضوری" },
              { n: livres.length, t: "کتاب دیجیتال" },
              { n: articles.length, t: "مقالهٔ تخصصی" },
            ].map((s) => (
              <li className="acc-stats__item" key={s.t}>
                <span className="acc-stats__n">{num(s.n)}</span>
                <span className="acc-stats__t">{s.t}</span>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 2. انتخاب مسیر — liste éditoriale, pas quatre cartes identiques     */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--tight" aria-labelledby="acc-voies-titre">
        <div className="container">
          <div className="section-head acc-head">
            <div>
              <p className="eyebrow">۰۱ — انتخاب مسیر</p>
              <h2 id="acc-voies-titre">از کجا شروع کنیم؟</h2>
              <p className="lede">
                هر مسیر برای یک هدف ساخته شده است: یادگیری گام‌به‌گام در خانه، کلاس زنده با
                پرسش‌وپاسخ، کار عملی در آزمایشگاه، یا مرجع مطالعه. یکی را انتخاب کنید و جزئیاتش را
                ببینید.
              </p>
            </div>
          </div>

          <ul className="acc-voies">
            {voies.map((v, index) => (
              <li key={v.href}>
                <Link href={v.href} className="acc-voie">
                  <span className="acc-voie__n" aria-hidden="true">
                    {num(index + 1)}
                  </span>
                  <span className="acc-voie__corps">
                    <span className="acc-voie__titre">{v.titre}</span>
                    <span className="acc-voie__desc">{v.desc}</span>
                  </span>
                  <span className="acc-voie__compte">
                    <strong>{num(v.compte)}</strong>
                    <span>{v.unite}</span>
                  </span>
                  <span className="acc-voie__fleche" aria-hidden="true">
                    ←
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 3. دوره‌های ویدیویی — trois fiches avec leur visuel réel             */}
      {/* ------------------------------------------------------------------ */}
      <section className="section" aria-labelledby="acc-video-titre">
        <div className="container">
          <div className="section-head acc-head">
            <div>
              <p className="eyebrow">۰۲ — دوره‌های ویدیویی</p>
              <h2 id="acc-video-titre">سه دوره از {num(cours.length)} دورهٔ ویدیویی</h2>
              <p className="lede">
                هر دوره یک موضوع مشخص را از مبانی تا اجرا پوشش می‌دهد: امولسیون، سد پوستی،
                سورفکتانت‌ها، فعال‌های آرایشی و کنترل کیفیت. سطح و مدت، همان است که در صفحهٔ دوره
                ثبت شده.
              </p>
            </div>
            <Link href="/video-cosmetic-formulation-courses" className="link-more">
              همهٔ {num(cours.length)} دوره
              <span aria-hidden="true">←</span>
            </Link>
          </div>

          <div className="acc-grille">
            {coursChoisis.map((c) => {
              const visuel = visuelCours(urlSlugCours(c));
              return (
                <Link
                  key={c.slug}
                  href={`/video-cosmetic-formulation-courses/${urlSlugCours(c)}`}
                  className="acc-carte acc-cours"
                >
                  <div className="acc-cours__media">
                    {visuel ? (
                      <picture>
                        <source srcSet={visuel.src} type="image/webp" />
                        {/* eslint-disable-next-line @next/next/no-img-element */}
                        <img
                          src={srcRepli(visuel.src)}
                          alt={visuel.alt}
                          width={1200}
                          height={800}
                          loading="lazy"
                          decoding="async"
                        />
                      </picture>
                    ) : (
                      <span className="acc-cours__sans" aria-hidden="true" />
                    )}
                    <span className="acc-cours__pole">{domaine(c.pole)}</span>
                  </div>

                  <div className="acc-cours__corps">
                    <div className="acc-cours__meta">
                      <span className="badge">{c.niveau}</span>
                      <span className="meta">
                        {num(c.seances)} بخش · {num(c.dureeHeures)} ساعت
                      </span>
                    </div>
                    <h3 className="acc-cours__titre">{c.titre}</h3>
                    <p className="acc-cours__sous">{c.sousTitre}</p>
                    <div className="acc-cours__pied">
                      <span className="price">{toman(c.prix)}</span>
                      <span className="acc-lien">
                        برنامهٔ دوره
                        <span aria-hidden="true">←</span>
                      </span>
                    </div>
                  </div>
                </Link>
              );
            })}
          </div>

          <p className="acc-note">
            در هر بازدید، سه دوره از میان {num(cours.length)} دوره نمایش داده می‌شود؛ فهرست کامل همیشه
            در صفحهٔ دوره‌ها در دسترس است.
          </p>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 4. دوره‌های آنلاین — bande sombre, cartes sans photo                */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--pine" aria-labelledby="acc-enligne-titre">
        <div className="container">
          <div className="section-head acc-head">
            <div>
              <p className="eyebrow">۰۳ — دوره‌های آنلاین</p>
              <h2 id="acc-enligne-titre">برنامه‌های کامل، با کلاس زنده</h2>
              <p className="lede">
                {num(formations.length)} برنامهٔ آنلاین با ساختاری یکسان: اهداف، مبانی علمی، مراحل
                ساخت، پارامترهای کنترل و خطاهای رایج. همهٔ دوره‌ها به‌صورت آنلاین برگزار می‌شوند و
                از کارگاه‌های حضوری جدا هستند.
              </p>
            </div>
            <Link href="/online-cosmetic-formulation-courses" className="link-more">
              همهٔ {num(formations.length)} برنامه
              <span aria-hidden="true">←</span>
            </Link>
          </div>

          <div className="acc-grille">
            {formationsChoisies.map((f, index) => (
              <article className="acc-ol" key={f.slug}>
                <div className="acc-ol__top">
                  <span className="acc-ol__index" aria-hidden="true">
                    {num(index + 1)}
                  </span>
                  <span className="acc-ol__tags">
                    <span className="badge badge--inverse">{f.famille}</span>
                    <span className="badge badge--inverse-muted">{f.niveau}</span>
                  </span>
                </div>

                <h3 className="acc-ol__titre">
                  <Link href={cheminFormation(f.slug)}>{f.titre}</Link>
                </h3>
                <p className="acc-ol__resume">{f.resume}</p>

                <ul className="acc-ol__axes">
                  {f.axes.slice(0, 2).map((axe) => (
                    <li key={axe}>
                      <Icon name="check" size={15} />
                      <span>{axe}</span>
                    </li>
                  ))}
                </ul>

                <div className="acc-ol__pied">
                  <span className="acc-ol__meta">
                    <Icon name="clock" size={15} />
                    {num(f.dureeHeures)} ساعت · {num(f.seances)} جلسه
                  </span>
                  <span className="price acc-ol__prix">{toman(f.prix)}</span>
                </div>
                <Link href={cheminFormation(f.slug)} className="acc-lien acc-lien--inverse">
                  برنامهٔ کامل
                  <span aria-hidden="true">←</span>
                </Link>
              </article>
            ))}
          </div>

          <p className="acc-note acc-note--inverse">
            سه برنامه در هر بازدید، از میان {num(formations.length)} برنامه انتخاب می‌شود. سطح، مدت و
            سرفصل هر برنامه در صفحهٔ اختصاصی آن آمده است.
          </p>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 5. کارگاه‌های حضوری — trois axes numérotés, sans prix               */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--cream" aria-labelledby="acc-ateliers-titre">
        <div className="container">
          <div className="section-head acc-head">
            <div>
              <p className="eyebrow">۰۴ — کارگاه‌های حضوری</p>
              <h2 id="acc-ateliers-titre">کار عملی در آزمایشگاه</h2>
              <p className="lede">
                {num(ATELIERS.length)} محور کارگاهی مستقل؛ در هر کارگاه فرمول ساخته می‌شود و
                اندازه‌گیری می‌شود. تقویم، ظرفیت و شهریهٔ هر نوبت پیش از ثبت‌نام اعلام می‌شود.
              </p>
            </div>
            <Link href="/in-person-cosmetic-formulation-workshops" className="link-more">
              همهٔ {num(ATELIERS.length)} محور
              <span aria-hidden="true">←</span>
            </Link>
          </div>

          <div className="acc-grille">
            {ateliersChoisis.map((a) => (
              <article className="acc-atelier" key={a.titre}>
                <span className="acc-atelier__n" aria-hidden="true">
                  <Icon name="flask" size={20} />
                </span>
                <h3>{a.titre}</h3>
                <p>{a.resume}</p>
                <p className="acc-atelier__objectif">
                  <strong>هدف کارگاه:</strong> {a.objectif}
                </p>
                <Link
                  href="/in-person-cosmetic-formulation-workshops#pratique"
                  className="acc-lien"
                >
                  مکان و شهریه
                  <span aria-hidden="true">←</span>
                </Link>
              </article>
            ))}
          </div>

          <p className="acc-note">
            حضور در کارگاه به زمان و ظرفیت نوبت وابسته است؛ پیش از ثبت‌نام، وضعیت نوبت را از صفحهٔ
            کارگاه‌ها یا از راه تماس بررسی کنید.
          </p>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 6. کتاب‌ها — couvertures réelles + prix inchangés                    */}
      {/* ------------------------------------------------------------------ */}
      <section className="section" aria-labelledby="acc-livres-titre">
        <div className="container">
          <div className="section-head acc-head">
            <div>
              <p className="eyebrow">۰۵ — کتاب‌های دیجیتال</p>
              <h2 id="acc-livres-titre">سه کتاب از {num(livres.length)} عنوان</h2>
              <p className="lede">
                کتاب‌ها برای مراجعهٔ سریع در طول کار نوشته شده‌اند: محاسبه، انتخاب مواد، عیب‌یابی و
                ارزیابی. خرید و دانلود در «کتابخانهٔ من» انجام می‌شود.
              </p>
            </div>
            <Link href="/books" className="link-more">
              همهٔ {num(livres.length)} کتاب
              <span aria-hidden="true">←</span>
            </Link>
          </div>

          <div className="acc-grille">
            {livresChoisis.map((l) => {
              const categorie = categorieDeLivre(l);
              return (
                <Link key={l.slug} href={`/books/${urlSlugLivre(l)}`} className="acc-carte acc-livre">
                  <div className="acc-livre__couverture">
                    <BookCover
                      titre={l.titre}
                      auteur={l.auteur}
                      couleur={l.couleur}
                      image={l.couverture}
                      ratio="bandeau"
                    />
                  </div>
                  <div className="acc-livre__corps">
                    <div className="acc-livre__badges">
                      <span className="badge">{categorie.titre}</span>
                      <span className="badge badge--line">{l.niveau ?? "همه سطوح"}</span>
                    </div>
                    <h3 className="acc-livre__titre">{l.titre}</h3>
                    <p className="acc-livre__sous">{l.sousTitre}</p>
                    <div className="acc-livre__pied">
                      <span className="price">{toman(l.prix)}</span>
                      <span className="meta">
                        {num(l.pages)} صفحه · {l.format}
                      </span>
                    </div>
                  </div>
                </Link>
              );
            })}
          </div>

          <p className="acc-note">
            در هر بازدید، سه عنوان از میان {num(livres.length)} کتاب نمایش داده می‌شود. قیمت هر کتاب
            همان مبلغی است که در صفحهٔ آن و در سبد خرید ثبت می‌شود.
          </p>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 7. وبلاگ — cartes avec image de couverture et temps de lecture      */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--cream" aria-labelledby="acc-blog-titre">
        <div className="container">
          <div className="section-head acc-head">
            <div>
              <p className="eyebrow">۰۶ — دانشنامه</p>
              <h2 id="acc-blog-titre">مقاله‌هایی برای مسئله‌های واقعی فرمول</h2>
              <p className="lede">
                از جدایش فاز امولسیون تا انتخاب نگهدارنده و طراحی شامپو؛ هر مقاله یک پرسش مشخص را
                باز می‌کند و به موضوع‌های مرتبط ارجاع می‌دهد.
              </p>
            </div>
            <Link href="/blog" className="link-more">
              همهٔ {num(articles.length)} مقاله
              <span aria-hidden="true">←</span>
            </Link>
          </div>

          <div className="acc-grille">
            {articlesChoisis.map((a) => (
              <Link key={a.slug} href={`/blog/${a.slug}`} className="acc-carte acc-post">
                <div className="acc-post__media">
                  {a.image ? (
                    /* eslint-disable-next-line @next/next/no-img-element */
                    <img src={a.image} alt={a.titre} loading="lazy" decoding="async" />
                  ) : (
                    <span className="acc-post__fallback" aria-hidden="true">
                      <Icon name="file-text" size={32} />
                    </span>
                  )}
                </div>
                <div className="acc-post__corps">
                  <div className="acc-post__badges">
                    <span className="badge badge--pine">{a.categorie}</span>
                    <span className="badge badge--line">{dateFa(a.date)}</span>
                    {a.tempsLecture ? (
                      <span className="badge badge--line">{num(a.tempsLecture)} دقیقه مطالعه</span>
                    ) : null}
                  </div>
                  <h3 className="acc-post__titre">{a.titre}</h3>
                  <p className="acc-post__extrait">{a.extrait}</p>
                  <span className="acc-lien">
                    خواندن مقاله
                    <span aria-hidden="true">←</span>
                  </span>
                </div>
              </Link>
            ))}
          </div>

          <p className="acc-note">
            در هر بازدید، سه مقاله از میان {num(articles.length)} مقاله انتخاب و نمایش داده می‌شود.
          </p>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 8. مدرس — photo réelle, deux liens utiles                          */}
      {/* ------------------------------------------------------------------ */}
      <section className="section" aria-labelledby="acc-formateur-titre">
        <div className="container">
          <div className="acc-formateur">
            <div className="acc-formateur__photo">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src="/images/trainer/dr-aria-moradkhani.jpg"
                alt="دکتر آریا مرادخانی، داروساز و مدرس دوره‌های فرمولاسیون آرایشی و بهداشتی"
                width={960}
                height={1200}
                loading="lazy"
                decoding="async"
              />
            </div>
            <div className="acc-formateur__texte">
              <p className="eyebrow">۰۷ — مدرس</p>
              <h2 id="acc-formateur-titre">دکتر آریا مرادخانی</h2>
              <p className="acc-formateur__role">
                داروساز، متخصص فرمولاسیون آرایشی و بهداشتی — مدرس دوره‌های ویدیویی، آنلاین و
                کارگاه‌های حضوری
              </p>
              <p>
                آموزش این مجموعه بر محاسبه، اندازه‌گیری و کنترل پارامترهای فرمول بنا شده است: نسبت
                فازها، انتخاب امولسیفایر و نگهدارنده، رفتار رئولوژیک و پایداری. در هر مسیر، سرفصل‌ها
                پیش از شروع منتشر می‌شوند تا بدانید چه چیزی یاد می‌گیرید.
              </p>
              <div className="acc-formateur__liens">
                <Link href="/about" className="btn btn--primary">
                  دربارهٔ مدرس
                </Link>
                <Link href="/contact" className="btn btn--ghost">
                  پرسش پیش از ثبت‌نام
                </Link>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 9. پرسش‌های متداول                                                  */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--cream" aria-labelledby="acc-faq-titre">
        <div className="container">
          <div className="section-head acc-head">
            <div>
              <p className="eyebrow">۰۸ — پیش از خرید</p>
              <h2 id="acc-faq-titre">پرسش‌های متداول</h2>
            </div>
            <Link href="/faq" className="link-more">
              همهٔ پرسش‌ها
              <span aria-hidden="true">←</span>
            </Link>
          </div>
          <div className="faq-grid">
            {faq.map((f) => (
              <details key={f.q} className="faq-item">
                <summary>{f.q}</summary>
                <p>{f.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* 10. CTA final                                                       */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--tight">
        <div className="container">
          <div className="cta-band">
            <div>
              <h2>هنوز مطمئن نیستید از کجا شروع کنید؟</h2>
              <p>
                مسیر مناسب به هدف شما بستگی دارد: اگر تازه شروع کرده‌اید، مبانی و مواد اولیه؛ اگر روی
                یک فرمول کار می‌کنید، عیب‌یابی و ارزیابی. برای انتخاب، پرسش خود را بفرستید.
              </p>
            </div>
            <div className="cta-actions">
              <Link href="/video-cosmetic-formulation-courses" className="btn btn--gold btn--lg">
                مشاهدهٔ دوره‌ها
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
