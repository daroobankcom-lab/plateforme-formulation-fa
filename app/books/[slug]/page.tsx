import Link from "next/link";
import { notFound } from "next/navigation";
import { cookies } from "next/headers";
import BookCover from "@/components/BookCover";
import AjouterPanier from "@/components/AjouterPanier";
import AuthorCard from "@/components/AuthorCard";
import ApercuMarkdown from "@/components/ApercuMarkdown";
import Icon from "@/components/Icon";
import {
  categorieDeLivre,
  coursDuLivre,
  lireCours,
  lireLivre,
  lireLivresPublies,
  livresAssocies,
  niveauDeLivre,
  titreAffichage,
  urlSlugCours,
  urlSlugLivre,
} from "@/lib/catalog";
import { toman, num } from "@/lib/store";
import { verifierJeton } from "@/lib/auth";
import { possede } from "@/lib/purchase";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL, titreSeo, titreSeoMarque, descriptionSeo, resumeComplet, offreCatalogue } from "@/lib/seo";
import fs from "fs";
import path from "path";

export const dynamic = "force-dynamic";

type Props = { params: Promise<{ slug: string }> };

/**
 * Méta-données : le titre reste le nom de l'ouvrage (pas de collision entre les
 * 55 pages), la description part de l'objectif pédagogique quand il existe —
 * plus spécifique que le résumé générique — et retombe sur le résumé enrichi.
 */
export async function generateMetadata({ params }: Props) {
  const { slug } = await params;
  const livre = lireLivre(slug);
  // La description éditoriale (premier paragraphe) est plus riche et plus
  // spécifique que l'objectif seul ; `descriptionSeo` la ramène à ~160 signes
  // en coupant sur une phrase complète.
  const source = livre
    ? [livre.description, livre.objectif, livre.resume].filter(Boolean).join(" ")
    : null;
  // Certaines phrases d'ouverture sont courtes : on complète alors par la
  // finalité commerciale (achat + téléchargement immédiat) pour occuper
  // utilement l'espace de la balise sans dépasser 160 signes.
  const base = descriptionSeo(source);
  const description =
    base.length >= 120
      ? base
      : descriptionSeo(`${base.replace(/\.$/, "")}؛ خرید و دانلود فوری PDF از زیبولوژی.`);
  const image = livre && ["saboon-sard-sonati-fa", "grooming-mardane-fa"].includes(livre.slug) && livre.couverture
    ? livre.couverture
    : "/images/hero-lab.jpg";
  // Les fiches « دانلود و خرید کتاب … » portent le préfixe commercial dans le
  // `<title>` comme dans le H1 ; les fiches historiques restent au titre nu.
  const titreH1 = livre && livre.h1Achat
    ? `دانلود و خرید کتاب ${titreAffichage(livre)}`
    : null;
  return {
    title: livre
      ? titreH1
        ? titreSeo(titreH1)
        : titreSeoMarque(titreAffichage(livre), "زیبولوژی")
      : undefined,
    description,
    ...alternates(`/books/${livre ? urlSlugLivre(livre) : slug}`),
    openGraph: livre
      ? {
          type: "article",
          locale: "fa_IR",
          url: `/books/${urlSlugLivre(livre)}`,
          siteName: "زیبولوژی",
          title: `${titreAffichage(livre)} | زیبولوژی`,
          description,
          images: [{
            url: image,
            width: livre.slug === "grooming-mardane-fa" ? 768 : livre.slug === "saboon-sard-sonati-fa" ? 1024 : 1200,
            height: livre.slug === "grooming-mardane-fa" ? 1376 : livre.slug === "saboon-sard-sonati-fa" ? 1024 : 630,
            alt: titreAffichage(livre),
          }],
        }
      : undefined,
    twitter: livre
      ? {
          card: "summary_large_image",
          title: `${titreAffichage(livre)} | زیبولوژی`,
          description,
          images: [image],
        }
      : undefined,
  };
}

// Lire l'aperçu du livre (premiers chapitres)
function lireApercu(slug: string): string | null {
  const livresDir = path.join(process.cwd(), "content", "livres", slug);
  const chapitresDir = path.join(livresDir, "chapitres");

  if (!fs.existsSync(chapitresDir)) return null;

  try {
    const fichiers = fs
      .readdirSync(chapitresDir)
      .filter((f) => f.endsWith(".md"))
      .sort()
      .slice(0, 3); // Premiers 3 chapitres pour l'aperçu

    let contenu = "";
    for (const fichier of fichiers) {
      const chemin = path.join(livresDir, "chapitres", fichier);
      const texte = fs.readFileSync(chemin, "utf8").replace(/^\uFEFF/, "");
      contenu += texte + "\n\n---\n\n";
    }

    return contenu.substring(0, 8000);
  } catch {
    return null;
  }
}

/**
 * صفحات نمونهٔ واقعی که از PDF همین عنوان استخراج و واترمارک شده‌اند.
 * این‌ها همان تصاویر هستند که `/api/books/samples/[slug]/[fichier]` سرو می‌کند؛
 * به PDF کامل هیچ URL عمومی ندارد.
 */
function lireEchantillons(slug: string): string[] {
  const dossier = path.join(process.cwd(), "content", "livres", slug, "images", "pages");
  if (!fs.existsSync(dossier)) return [];
  return fs
    .readdirSync(dossier)
    .filter((f) => /^page-\d{2}\.jpg$/.test(f))
    .sort()
    .map((f) => `/api/books/samples/${slug}/${f}`);
}

export default async function BookDetailPage({ params }: Props) {
  const { slug } = await params;
  const livre = lireLivre(slug);
  if (!livre || !livre.publie) notFound();
  const slugPublic = urlSlugLivre(livre);

  const jar = await cookies();
  const email = verifierJeton(jar.get("auth_token")?.value);
  const dejaAchete = email ? await possede(email, "book", livre.slug) : false;

  const tous = lireLivresPublies();
  const associes = livresAssocies(livre, tous, 4);
  const categorie = categorieDeLivre(livre);
  const niveau = niveauDeLivre(livre);
  const coursLies = coursDuLivre(livre, lireCours());

  const apercu = lireApercu(livre.slug);
  const echantillons = lireEchantillons(livre.slug);
  // الگوی « دانلود و خرید کتاب … » فقط برای فهرست‌های دارای h1Achat؛ بقیه دست‌نخورده.
  const titreH1 = livre.h1Achat ? `دانلود و خرید کتاب ${titreAffichage(livre)}` : titreAffichage(livre);
  const resume = resumeComplet(livre.resume, livre.description);
  const urlLivre = new URL(`/books/${slugPublic}`, SITE_URL).toString();

  const competences = livre.competences ?? [];
  const applications = livre.applications ?? [];

  const jsonLd = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "Book",
        name: titreAffichage(livre),
        description: resume,
        url: urlLivre,
        inLanguage: "fa-IR",
        bookFormat: "https://schema.org/EBook",
        image: ["saboon-sard-sonati-fa", "grooming-mardane-fa"].includes(livre.slug) && livre.couverture
          ? livre.couverture
          : undefined,
        numberOfPages: livre.pages,
        genre: categorie.titre,
        about: categorie.titre,
        educationalLevel: niveau,
        audience: livre.publicCible
          ? { "@type": "Audience", audienceType: livre.publicCible }
          : undefined,
        author: {
          "@type": "Person",
          name: livre.auteur,
          ...(livre.auteur === "دکتر آریا مرادخانی"
            ? {
                jobTitle: "داروساز و متخصص فرمولاسیون آرایشی و بهداشتی",
                alumniOf: { "@type": "CollegeOrUniversity", name: "دانشگاه تهران" },
              }
            : {}),
        },
        ...(livre.contributeur ? { contributor: livre.contributeur } : {}),
        ...(livre.editeur
          ? { publisher: { "@type": "Organization", name: livre.editeur, url: SITE_URL } }
          : { publisher: { "@type": "Organization", name: "زیبولوژی", url: SITE_URL } }),
        ...(livre.isbn ? { isbn: livre.isbn } : {}),
        ...(typeof livre.annee === "number" ? { datePublished: String(livre.annee) } : {}),
        // Sans prix, on n'émet pas d'"Offer" : un prix à 0 serait une fausse
        // information commerciale (ni gratuit, ni offert).
        offers: typeof livre.prix === "number" ? offreCatalogue(livre.prix, urlLivre) : undefined,
      },
      {
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: "خانه", item: new URL("/", SITE_URL).toString() },
          { "@type": "ListItem", position: 2, name: "کتاب‌ها", item: new URL("/books", SITE_URL).toString() },
          {
            "@type": "ListItem",
            position: 3,
            name: categorie.titre,
            item: new URL(`/books?cat=${categorie.id}`, SITE_URL).toString(),
          },
          { "@type": "ListItem", position: 4, name: titreAffichage(livre), item: urlLivre },
        ],
      },
    ],
  };

  return (
    <main>
      <JsonLd data={jsonLd} />

      {/* ================================================================== */}
      {/* En-tête : couverture, repères et colonne d'achat                   */}
      {/* ================================================================== */}
      <section className="book-hero">
        <div className="container">
          <p className="breadcrumbs book-breadcrumb">
            <Link href="/">خانه</Link>
            <span aria-hidden="true"> / </span>
            <Link href="/books">کتاب‌ها</Link>
            <span aria-hidden="true"> / </span>
            <span>{categorie.titre}</span>
          </p>

          <div className="book-hero__grid">
            <div className="book-hero__main">
              <div className="book-hero__badges">
                <Link href="/books" className="badge">
                  {categorie.titre}
                </Link>
                <span className="badge badge--line">سطح: {niveau}</span>
                <span className="badge badge--line">{num(livre.pages)} صفحه</span>
              </div>

              <h1 className="book-hero__titre">{titreH1}</h1>
              <p className="book-hero__sous">{livre.sousTitre}</p>

              <p className="book-hero__auteur">
                <Icon name="award" size={16} />
                <span>
                  نوشتهٔ <strong>{livre.auteur}</strong>
                  {livre.auteur === "دکتر آریا مرادخانی"
                    ? " — داروساز و متخصص فرمولاسیون"
                    : livre.contributeur
                      ? ` — ${livre.contributeur}`
                      : ""}
                </span>
              </p>

              {livre.objectif && (
                <p className="book-hero__objectif">
                  <strong>هدف این کتاب:</strong> {livre.objectif}
                </p>
              )}

              {competences.length > 0 && (
                <ul className="book-hero__points">
                  {competences.slice(0, 3).map((point) => (
                    <li key={point}>
                      <Icon name="check" size={16} />
                      <span>{point}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>

            <aside className="book-buy" aria-label="خرید کتاب">
              <div className="book-buy__cover">
                <BookCover
                  titre={titreAffichage(livre)}
                  auteur={livre.auteur}
                  couleur={livre.couleur}
                  image={livre.couverture}
                />
              </div>

              {!dejaAchete ? (
                <div className="panel price-box book-buy__panel">
                  <div className="book-buy__prix">
                    {typeof livre.prix === "number" ? (
                      <span className="price price--lg">{toman(livre.prix)}</span>
                    ) : null}
                    <span className="meta">کتاب دیجیتال · دانلود فوری</span>
                  </div>
                  <AjouterPanier type="book" slug={livre.slug} titre={titreAffichage(livre)} />
                  <p className="book-buy__note">
                    پس از خرید، فایل PDF کامل به «کتابخانه من» اضافه می‌شود و برای همیشه قابل دانلود
                    است.
                  </p>
                </div>
              ) : (
                <div className="panel price-box book-buy__panel book-buy__panel--ok">
                  <p className="book-buy__ok">
                    <Icon name="check" size={18} />
                    این کتاب در کتابخانهٔ شماست
                  </p>
                  <Link href="/account" className="btn btn--primary btn--block">
                    رفتن به کتابخانهٔ من ←
                  </Link>
                </div>
              )}

              <dl className="book-buy__specs">
                <div>
                  <dt>فرمت</dt>
                  <dd>PDF قابل چاپ</dd>
                </div>
                <div>
                  <dt>تعداد صفحات</dt>
                  <dd>{num(livre.pages)} صفحه</dd>
                </div>
                <div>
                  <dt>سطح</dt>
                  <dd>{niveau}</dd>
                </div>
                <div>
                  <dt>دسترسی</dt>
                  <dd>دائمی و نامحدود</dd>
                </div>
              </dl>

              <p className="book-buy__secure">
                <Icon name="lock" size={15} />
                پرداخت امن؛ فایل فقط برای خریدار قابل دریافت است.
              </p>
            </aside>
          </div>
        </div>
      </section>

      {/* ================================================================== */}
      {/* Corps de la fiche                                                  */}
      {/* ================================================================== */}
      <section className="section book-content">
        <div className="container">
          {/* 1. Présentation ------------------------------------------------- */}
          <div className="book-block">
            <h2>دربارهٔ این کتاب</h2>
            <div className="book-prose">
              {livre.description.split("\n\n").map((p, i) => (
                <p key={i}>{p}</p>
              ))}
            </div>
          </div>

          {/* 2. Compétences --------------------------------------------------- */}
          {competences.length > 0 && (
            <div className="book-block">
              <h2>آنچه از این کتاب یاد می‌گیرید</h2>
              <ul className="book-learn">
                {competences.map((point) => (
                  <li key={point}>
                    <Icon name="check" size={18} />
                    <span>{point}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {/* 3. Public et applications ---------------------------------------- */}
          <div className="book-block book-two">
            <div>
              <h2>این کتاب برای چه کسی است؟</h2>
              <p className="book-prose">
                {livre.publicCible ??
                  "این کتاب برای فرمولاتورها، دانشجویان علوم آرایشی و کارشناسان واحد تحقیق و توسعه نوشته شده است."}
              </p>
              <p className="book-level">
                <strong>سطح پیشنهادی:</strong> {niveau}
              </p>
              <div className="book-domaines">
                <span className="meta">حوزه‌های کاری که این کتاب به آن‌ها مربوط است:</span>
                <ul>
                  {categorie.domaines.map((d) => (
                    <li key={d}>{d}</li>
                  ))}
                </ul>
              </div>
            </div>
            {applications.length > 0 && (
              <div>
                <h2>کاربردهای عملی</h2>
                <ul className="book-apps">
                  {applications.map((app) => (
                    <li key={app}>
                      <span aria-hidden="true">←</span>
                      <span>{app}</span>
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </div>

          {/* 4. Sommaire ------------------------------------------------------ */}
          {livre.sommaire.length > 0 && (
            <div className="book-block">
              <div className="book-block__head">
                <h2>فهرست مطالب</h2>
                <span className="meta">
                  {num(livre.sommaire.length)} بخش · {num(livre.pages)} صفحه
                </span>
              </div>
              <ol className="book-toc">
                {livre.sommaire.map((item, i) => (
                  <li key={i}>
                    <span aria-hidden="true">{num(i + 1)}</span>
                    <p>{item}</p>
                  </li>
                ))}
              </ol>
            </div>
          )}

          {/* 5. Aperçu -------------------------------------------------------- */}
          {apercu && (
            <div className="book-block book-preview">
              <div className="book-block__head">
                <h2>پیش‌نمایش کتاب</h2>
                <span className="meta">بخشی از فصل‌های نخست</span>
              </div>
              <div className="livre-apercu">
                <ApercuMarkdown texte={apercu} />
              </div>
              <p className="meta center" style={{ margin: "20px 0 0", fontSize: "0.86rem" }}>
                پیش‌نمایش برای آشنایی با سبک کتاب است؛ متن کامل پس از خرید در دسترس قرار می‌گیرد.
              </p>
            </div>
          )}

          {/* 5bis. صفحات نمونهٔ واقعی --------------------------------------- */}
          {echantillons.length > 0 && (
            <div className="book-block">
              <div className="book-block__head">
                <h2>صفحات نمونه</h2>
                <span className="meta">{num(echantillons.length)} صفحهٔ واقعی از نسخهٔ PDF (واترمارک‌شده)</span>
              </div>
              <div className="book-samples">
                {echantillons.map((src) => (
                  <img key={src} src={src} alt="صفحهٔ نمونهٔ کتاب" loading="lazy" />
                ))}
              </div>
              <p className="meta center" style={{ margin: "16px 0 0", fontSize: "0.84rem" }}>
                این صفحات پیش‌نمایش هستند؛ نسخهٔ کامل PDF پس از خرید در «کتابخانهٔ من» قابل دانلود است.
              </p>
            </div>
          )}

          {/* 6. Formations associées ------------------------------------------ */}
          <div className="book-block">
            <div className="book-block__head">
              <h2>دوره‌ها و کارگاه‌های مرتبط</h2>
              <Link href="/video-cosmetic-formulation-courses" className="link-more">
                همهٔ دوره‌ها <span aria-hidden="true">←</span>
              </Link>
            </div>
            <p className="book-prose">
              این کتاب را می‌توانید با آموزش‌های مکمل همان موضوع ادامه دهید: دورهٔ ویدیویی برای
              مرور ساخت‌یافتهٔ مبانی، کارگاه حضوری برای کار عملی در آزمایشگاه و کلاس آنلاین برای
              پرسش‌وپاسخ زنده.
            </p>

            {coursLies.length > 0 && (
              <ul className="book-courses">
                {coursLies.map((c) => (
                  <li key={c.slug}>
                    <Link href={`/video-cosmetic-formulation-courses/${urlSlugCours(c)}`} className="book-course">
                      <span className="book-course__type">دورهٔ ویدیویی</span>
                      <strong>{c.titre}</strong>
                      <span className="book-course__sub">{c.sousTitre}</span>
                      <span className="book-course__meta">
                        <span>{c.niveau}</span>
                        <span>{num(c.seances)} بخش · {num(c.dureeHeures)} ساعت</span>
                        <span className="book-course__prix">{toman(c.prix)}</span>
                      </span>
                    </Link>
                  </li>
                ))}
              </ul>
            )}

            <div className="book-complement">
              <Link href="/in-person-cosmetic-formulation-workshops" className="book-complement__item">
                <span className="feature-icon" aria-hidden="true">
                  <Icon name="flask" size={20} />
                </span>
                <span>
                  <strong>کارگاه حضوری: {categorie.atelier}</strong>
                  <span className="meta">تمرین ساخت نمونه در آزمایشگاه، تهران — کوی نصر (گیشا)</span>
                </span>
              </Link>
              <Link href="/online-cosmetic-formulation-courses" className="book-complement__item">
                <span className="feature-icon" aria-hidden="true">
                  <Icon name="broadcast" size={20} />
                </span>
                <span>
                  <strong>کلاس آنلاین زنده</strong>
                  <span className="meta">پرسش‌وپاسخ مستقیم با مدرس، از هر شهر</span>
                </span>
              </Link>
            </div>
          </div>

          {/* 7. Auteur --------------------------------------------------------- */}
          <div className="book-block">
            {livre.auteur === "دکتر آریا مرادخانی" ? (
              <AuthorCard />
            ) : (
              <div className="book-biblio">
                <h2>دربارهٔ نویسنده و ناشر</h2>
                <dl>
                  <div>
                    <dt>نویسنده</dt>
                    <dd>{livre.auteur}</dd>
                  </div>
                  {livre.contributeur && (
                    <div>
                      <dt>دستیار ویراست / سری</dt>
                      <dd>{livre.contributeur}</dd>
                    </div>
                  )}
                  {livre.editeur && (
                    <div>
                      <dt>ناشر</dt>
                      <dd>{livre.editeur}</dd>
                    </div>
                  )}
                  {livre.isbn && (
                    <div>
                      <dt>شابک</dt>
                      <dd dir="ltr">{livre.isbn}</dd>
                    </div>
                  )}
                  {typeof livre.annee === "number" && (
                    <div>
                      <dt>سال انتشار</dt>
                      <dd>{num(livre.annee)}</dd>
                    </div>
                  )}
                  {livre.edition && (
                    <div>
                      <dt>نسخه</dt>
                      <dd>{livre.edition}</dd>
                    </div>
                  )}
                </dl>
                <p className="meta center" style={{ marginTop: 14, fontSize: "0.84rem" }}>
                  این عنوان یک اثر منتشرشدهٔ تخصصی است که طبق مجوزِ ارائه‌شده برای فروش در
                  کتابخانهٔ زیبولوژی در دسترس است؛ محتوا و فهرست مطالب نسخهٔ اصلی تغییر نکرده است.
                </p>
              </div>
            )}
          </div>

          {/* 8. Livres associés ------------------------------------------------ */}
          {associes.length > 0 && (
            <div className="book-block">
              <div className="book-block__head">
                <h2>کتاب‌های مرتبط</h2>
                <Link href="/books" className="link-more">
                  همهٔ کتاب‌ها <span aria-hidden="true">←</span>
                </Link>
              </div>
              <div className="book-related">
                {associes.map((l) => (
                  <Link key={l.slug} href={`/books/${urlSlugLivre(l)}`} className="book-related__item">
                    <span className="book-related__cover">
                      <BookCover titre={titreAffichage(l)} auteur={l.auteur} couleur={l.couleur} image={l.couverture} ratio="bandeau" />
                    </span>
                    <span className="book-related__body">
                      <strong>{titreAffichage(l)}</strong>
                      <span className="meta">{categorieDeLivre(l).titre}</span>
                      {typeof l.prix === "number" ? (
                        <span className="price">{toman(l.prix)}</span>
                      ) : null}
                    </span>
                  </Link>
                ))}
              </div>
            </div>
          )}
        </div>
      </section>

      {/* ================================================================== */}
      {/* CTA final                                                          */}
      {/* ================================================================== */}
      <section className="section section--tight">
        <div className="container">
          <div className="cta-band">
            <div>
              <p className="eyebrow" style={{ color: "var(--saffron-300)" }}>
                قدم بعدی
              </p>
              <h2>این کتاب را در آزمایشگاه تمرین کنید</h2>
              <p>
                اگر می‌خواهید همان موضوع را به‌صورت عملی و با اصلاح فرمول در کنار مدرس تمرین کنید،
                کارگاه حضوری متناظر را ببینید.
              </p>
            </div>
            <div className="cta-actions">
              <Link href="/in-person-cosmetic-formulation-workshops" className="btn btn--gold">
                کارگاه‌های حضوری
              </Link>
              <Link href="/contact" className="btn--outline-light">
                پرسش پیش از خرید
              </Link>
            </div>
          </div>
        </div>
      </section>

      <style>{`
        .book-breadcrumb { margin-block-end: 18px; }
        .book-hero {
          background: var(--surface);
          border-block-end: 1px solid var(--border);
          padding-block: clamp(26px, 4vw, 46px) clamp(30px, 4vw, 52px);
        }
        .book-hero__grid {
          display: grid;
          grid-template-columns: minmax(0, 1fr) minmax(300px, 372px);
          gap: clamp(26px, 4vw, 54px);
          align-items: start;
        }
        .book-hero__badges { display: flex; gap: 8px; flex-wrap: wrap; margin-block-end: 16px; }
        .book-hero__badges .badge { text-decoration: none; }
        .book-hero__titre {
          font-size: clamp(1.7rem, 1.15rem + 2vw, 2.4rem);
          line-height: 1.5;
          margin: 0 0 10px;
        }
        .book-hero__sous {
          font-size: 1.06rem;
          line-height: 1.95;
          color: var(--text-muted);
          margin: 0 0 16px;
          max-inline-size: 62ch;
        }
        .book-hero__auteur {
          display: flex;
          align-items: center;
          gap: 8px;
          font-size: 0.92rem;
          color: var(--text-muted);
          margin: 0 0 18px;
        }
        .book-hero__auteur :global(svg) { color: var(--accent-text); flex: none; }
        .book-hero__objectif {
          background: var(--surface-2);
          border-inline-start: 3px solid var(--accent);
          border-radius: var(--radius-s);
          padding: 14px 16px;
          font-size: 0.95rem;
          line-height: 2;
          color: var(--text);
          margin: 0 0 18px;
          max-inline-size: 68ch;
        }
        .book-hero__points {
          list-style: none;
          margin: 0;
          padding: 0;
          display: grid;
          gap: 9px;
          max-inline-size: 68ch;
        }
        .book-hero__points li {
          display: flex;
          gap: 9px;
          align-items: flex-start;
          font-size: 0.94rem;
          line-height: 1.9;
          color: var(--text-muted);
        }
        .book-hero__points :global(svg) { flex: none; margin-block-start: 4px; color: var(--forest-500); }

        .book-buy { position: sticky; top: 92px; }
        .book-buy__cover {
          aspect-ratio: 320 / 440;
          border-radius: var(--radius);
          overflow: hidden;
          border: 1px solid var(--border-strong);
          box-shadow: var(--shadow-l);
          margin-block-end: 18px;
          background: var(--espresso);
        }
        .book-buy__panel { margin: 0 0 16px; box-shadow: var(--shadow); }
        .book-buy__prix {
          display: flex;
          align-items: baseline;
          justify-content: space-between;
          gap: 12px;
          margin-block-end: 14px;
          flex-wrap: wrap;
        }
        .book-buy__note {
          margin: 12px 0 0;
          font-size: 0.83rem;
          line-height: 1.9;
          color: var(--text-muted);
        }
        .book-buy__panel--ok { border-color: var(--ok-border); background: var(--ok-tint); }
        .book-buy__ok {
          margin: 0 0 14px;
          color: var(--forest-700);
          font-weight: 800;
          font-size: 1rem;
          display: flex;
          align-items: center;
          gap: 8px;
        }
        .book-buy__specs {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 1px;
          margin: 0 0 14px;
          background: var(--border);
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          overflow: hidden;
        }
        .book-buy__specs > div { background: var(--surface); padding: 11px 14px; }
        .book-buy__specs dt { font-size: 0.73rem; color: var(--text-muted); margin-block-end: 2px; }
        .book-buy__specs dd { margin: 0; font-size: 0.9rem; font-weight: 800; color: var(--forest-700); }
        .book-buy__secure {
          display: flex;
          align-items: flex-start;
          gap: 7px;
          margin: 0;
          font-size: 0.8rem;
          line-height: 1.8;
          color: var(--text-muted);
        }
        .book-buy__secure :global(svg) { flex: none; margin-block-start: 3px; color: var(--forest-500); }

        .book-content { padding-block: clamp(38px, 5vw, 62px); }
        .book-block + .book-block { margin-block-start: clamp(30px, 4vw, 46px); }
        .book-block > h2,
        .book-block__head h2 { margin: 0 0 16px; font-size: clamp(1.2rem, 1rem + 0.6vw, 1.42rem); }
        .book-block__head {
          display: flex;
          align-items: baseline;
          justify-content: space-between;
          gap: 14px;
          flex-wrap: wrap;
          margin-block-end: 4px;
        }
        .book-block__head h2 { margin-block-end: 14px; }
        .book-prose { max-inline-size: 76ch; }
        .book-prose p { color: var(--text-muted); line-height: 2.15; margin: 0 0 1em; font-size: 1rem; }
        .book-learn {
          list-style: none;
          margin: 0;
          padding: 0;
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 10px 22px;
        }
        .book-learn li {
          display: flex;
          gap: 10px;
          align-items: flex-start;
          padding: 12px 14px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          font-size: 0.93rem;
          line-height: 1.95;
          color: var(--text-muted);
        }
        .book-learn :global(svg) { flex: none; margin-block-start: 4px; color: var(--forest-500); }
        .book-two {
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: clamp(24px, 4vw, 48px);
        }
        .book-two > div > h2 { margin-block-end: 14px; font-size: clamp(1.2rem, 1rem + 0.6vw, 1.42rem); }
        .book-level { font-size: 0.92rem; color: var(--text-muted); margin: 14px 0 0; }
        .book-domaines { margin-block-start: 16px; }
        .book-domaines > .meta { display: block; margin-block-end: 8px; font-size: 0.82rem; }
        .book-domaines ul { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 8px; }
        .book-domaines li {
          font-size: 0.82rem;
          line-height: 1.8;
          padding: 4px 12px;
          border-radius: 999px;
          background: var(--surface-2);
          border: 1px solid var(--border);
          color: var(--text-muted);
        }
        .book-apps { list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; }
        .book-apps li {
          display: flex;
          gap: 9px;
          align-items: flex-start;
          font-size: 0.93rem;
          line-height: 1.95;
          color: var(--text-muted);
        }
        .book-apps li span[aria-hidden] { color: var(--accent-text); font-weight: 800; }

        .book-toc {
          list-style: none;
          margin: 0;
          padding: 0;
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 0 34px;
        }
        .book-toc li {
          display: flex;
          gap: 12px;
          align-items: baseline;
          padding-block: 10px;
          border-block-end: 1px solid var(--border);
        }
        .book-toc li > span {
          flex: none;
          min-inline-size: 26px;
          color: var(--accent-text);
          font-size: 0.78rem;
          font-weight: 800;
          font-variant-numeric: tabular-nums;
        }
        .book-toc li p { margin: 0; font-size: 0.9rem; line-height: 1.85; color: var(--text-muted); }

        .book-preview {
          background: var(--surface-2);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          padding: clamp(22px, 3vw, 34px);
        }

        .book-biblio dl { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
        .book-biblio dl > div {
          background: var(--surface-2);
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          padding: 12px 14px;
        }
        .book-biblio dt { font-size: 0.8rem; color: var(--muted, #6b7280); margin: 0 0 4px; }
        .book-biblio dd { margin: 0; font-weight: 600; }
        @media (max-width: 760px) { .book-biblio dl { grid-template-columns: 1fr; } }

        .book-samples {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 14px;
        }
        .book-samples img {
          display: block;
          width: 100%;
          height: auto;
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          background: var(--surface);
        }
        @media (max-width: 760px) {
          .book-samples { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        }

        .book-courses {
          list-style: none;
          margin: 18px 0 0;
          padding: 0;
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 14px;
        }
        .book-course {
          display: flex;
          flex-direction: column;
          gap: 5px;
          block-size: 100%;
          padding: 18px 20px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          color: inherit;
          text-decoration: none;
          transition: border-color 0.18s var(--ease-standard), box-shadow 0.2s var(--ease-out-quint),
            transform 0.18s var(--ease-out-quint);
        }
        .book-course:hover {
          border-color: var(--forest-300);
          box-shadow: var(--shadow);
          transform: translateY(-2px);
        }
        .book-course__type {
          font-size: 0.72rem;
          font-weight: 800;
          color: var(--accent-text);
        }
        .book-course strong { font-size: 0.98rem; line-height: 1.75; color: var(--heading); }
        .book-course__sub { font-size: 0.82rem; line-height: 1.8; color: var(--text-muted); }
        .book-course__meta {
          display: flex;
          flex-wrap: wrap;
          gap: 6px 14px;
          margin-block-start: auto;
          padding-block-start: 10px;
          font-size: 0.78rem;
          color: var(--text-faint);
        }
        .book-course__prix { color: var(--forest-700); font-weight: 800; }

        .book-complement {
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 14px;
          margin-block-start: 18px;
        }
        .book-complement__item {
          display: flex;
          gap: 13px;
          align-items: flex-start;
          padding: 16px 18px;
          background: var(--surface-2);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          color: inherit;
          text-decoration: none;
        }
        .book-complement__item:hover { border-color: var(--forest-300); }
        .book-complement__item .feature-icon { margin: 0; inline-size: 40px; block-size: 40px; }
        .book-complement__item strong { display: block; font-size: 0.92rem; line-height: 1.7; }
        .book-complement__item .meta { font-size: 0.79rem; line-height: 1.8; }

        .book-related {
          display: grid;
          grid-template-columns: repeat(4, minmax(0, 1fr));
          gap: 16px;
        }
        .book-related__item {
          display: flex;
          flex-direction: column;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          overflow: hidden;
          color: inherit;
          text-decoration: none;
          transition: border-color 0.18s var(--ease-standard), box-shadow 0.2s var(--ease-out-quint),
            transform 0.18s var(--ease-out-quint);
        }
        .book-related__item:hover {
          border-color: var(--forest-300);
          box-shadow: var(--shadow);
          transform: translateY(-2px);
        }
        .book-related__cover { display: block; background: var(--espresso); }
        .book-related__body {
          display: grid;
          gap: 3px;
          padding: 13px 14px 15px;
          align-content: start;
        }
        .book-related__body strong {
          font-size: 0.88rem;
          line-height: 1.7;
          color: var(--heading);
          /* Les titres longs sont tronqués avec « … » (le titre complet reste
             dans le DOM et sur la fiche du livre). */
          display: -webkit-box;
          -webkit-line-clamp: 2;
          -webkit-box-orient: vertical;
          overflow: hidden;
        }
        .book-related__body .meta { font-size: 0.72rem; }
        .book-related__body .price { font-size: 0.95rem; margin-block-start: 4px; }

        @media (max-width: 1024px) {
          .book-related { grid-template-columns: repeat(2, minmax(0, 1fr)); }
          .book-hero__grid { grid-template-columns: 1fr; }
          .book-buy { position: static; order: -1; display: grid; grid-template-columns: 180px minmax(0, 1fr); gap: 18px; align-items: start; }
          .book-buy__cover { margin-block-end: 0; }
          .book-buy__specs { grid-column: 1 / -1; }
          .book-buy__secure { grid-column: 1 / -1; }
        }
        @media (max-width: 760px) {
          .book-learn,
          .book-two,
          .book-courses,
          .book-complement,
          .book-toc { grid-template-columns: 1fr; }
          .book-toc { gap: 0; }
          .book-buy { grid-template-columns: 1fr; }
          .book-buy__cover { max-inline-size: 240px; }
        }
      `}</style>
    </main>
  );
}
