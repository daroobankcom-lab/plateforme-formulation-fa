import Link from "next/link";
import { notFound } from "next/navigation";
import {
  categorieDeLivre,
  lireCours,
  lireCoursParSlug,
  lireLivresPublies,
  livresDuCours,
  urlSlugCours,
  urlSlugLivre,
} from "@/lib/catalog";
import { toman, num } from "@/lib/store";
import Acheter from "@/components/Acheter";
import DejaInscrit from "@/components/DejaInscrit";
import Icon from "@/components/Icon";
import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL, titreSeoMarque, descriptionSeo, resumeComplet, offreCatalogue } from "@/lib/seo";
import { sectionsCours } from "@/lib/cours-contenu";
import BookCover from "@/components/BookCover";

export const dynamic = "force-dynamic";

type Props = { params: Promise<{ slug: string }> };

export function generateStaticParams() {
  return lireCours().map((c) => ({ slug: urlSlugCours(c) }));
}

export async function generateMetadata({ params }: Props) {
  const { slug } = await params;
  const cours = lireCoursParSlug(slug);
  return {
    title: titreSeoMarque(cours?.titre, "کاسمتیک‌پرو"),
    // La description éditoriale est complète ; le résumé, lui, était coupé
    // par un « … » dans 20 fiches sur 31.
    description: descriptionSeo(cours?.description || cours?.resume),
    ...alternates(`/courses/${cours ? urlSlugCours(cours) : slug}`),
  };
}

export default async function CourseDetailPage({ params }: Props) {
  const { slug } = await params;
  const cours = lireCoursParSlug(slug);
  if (!cours) notFound();

  const siteUrl = SITE_URL;
  const coursSlugPublic = urlSlugCours(cours);
  const urlCours = `${siteUrl}/courses/${coursSlugPublic}`;
  const sections = sectionsCours(cours);
  const accroche = resumeComplet(cours.resume, cours.description);
  const lies = lireCours()
    .filter((c) => c.slug !== cours.slug && c.pole === cours.pole)
    .slice(0, 3);
  // Maillage inverse : livres dont la fiche recommande ce cours.
  const livresLies = livresDuCours(cours, lireLivresPublies());

  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "Course",
          name: cours.titre,
          description: cours.description || cours.resume,
          url: urlCours,
          inLanguage: "fa-IR",
          educationalLevel: cours.niveau,
          timeRequired: `PT${cours.dureeHeures}H`,
          teaches: cours.programme.slice(0, 6),
          provider: { "@type": "Organization", name: "کاسمتیک‌پرو", url: siteUrl },
          coursePrerequisites:
            cours.niveau === "پیشرفته"
              ? "آشنایی با دوره‌های مقدماتی فرمولاسیون"
              : undefined,
          hasCourseInstance: {
            "@type": "CourseInstance",
            courseMode: "https://schema.org/OnlineMode",
            courseWorkload: cours.dureeHeures
              ? `PT${cours.dureeHeures}H`
              : undefined,
          },
          offers: offreCatalogue(cours.prix, urlCours),
        }}
      />

      {/* Bandeau d'identification de la fiche */}
      <section className="hero hero--plain hero--fiche">
        <div className="container" style={{ paddingBlock: "clamp(36px,5vw,54px)" }}>
          <p className="breadcrumbs" style={{ marginBlockEnd: 16, color: "var(--inverse-muted)" }}>
            <Link href="/courses" style={{ color: "var(--inverse-muted)" }}>دوره‌ها</Link>
            <span aria-hidden="true"> / </span>
            {cours.titre}
          </p>
          <div style={{ display: "flex", gap: 8, flexWrap: "wrap", marginBlockEnd: 14 }}>
            <span className="badge badge--inverse">{cours.niveau}</span>
            <span className="badge badge--inverse">{cours.pole}</span>
            <span className="badge badge--inverse-muted">
              {num(cours.seances)} بخش ویدیویی · {num(cours.dureeHeures)} ساعت
            </span>
          </div>
          <h1 style={{ fontSize: "clamp(1.7rem, 1.1rem + 2.4vw, 2.5rem)", maxWidth: "820px", marginBlockEnd: 10 }}>{cours.titre}</h1>
          <p className="hero__lede" style={{ margin: 0, fontSize: "1.08rem" }}>{cours.sousTitre}</p>
        </div>
      </section>

      <section className="section section--tight">
        <div className="container">
          <div className="fiche-grid">
            <article className="prose" style={{ maxWidth: "none" }}>
              <p style={{ fontSize: "1.05rem", lineHeight: "2.15", marginBlockEnd: "1.4em" }}>{accroche}</p>

              {sections.map((sec) => (
                <section key={sec.titre} style={{ marginTop: "40px" }}>
                  <h2 style={{ fontSize: "1.4rem", lineHeight: 1.65, marginBlockEnd: 14 }}>{sec.titre}</h2>
                  {sec.intro && (
                    <p style={{ fontSize: "1.02rem", lineHeight: 2.1, maxWidth: "700px" }}>{sec.intro}</p>
                  )}
                  {sec.paragraphes?.map((texte, i) => (
                    <p key={i} style={{ fontSize: "1.02rem", lineHeight: 2.1, color: "var(--text-muted)", maxWidth: "700px" }}>
                      {texte}
                    </p>
                  ))}
                  {sec.listeTitre && (
                    <p style={{ fontSize: "1rem", fontWeight: 700, margin: "18px 0 6px" }}>{sec.listeTitre}</p>
                  )}
                  {sec.liste && (
                    <ul style={{ margin: "0 0 10px", paddingInlineStart: 22, lineHeight: 2.05, maxWidth: 700 }}>
                      {sec.liste.map((item, i) => (
                        <li key={i}>{item}</li>
                      ))}
                    </ul>
                  )}
                  {sec.sousSections?.map((ss, i) => (
                    <div key={ss.titre} style={{ marginTop: "22px" }}>
                      <h3 style={{ fontSize: "1.12rem", lineHeight: 1.75, marginBlockEnd: 8 }}>
                        {num(i + 1)}. {ss.titre}
                      </h3>
                      {ss.texte && (
                        <p style={{ fontSize: "1rem", lineHeight: 2.05, color: "var(--text-muted)", maxWidth: "700px", margin: 0 }}>
                          {ss.texte}
                        </p>
                      )}
                    </div>
                  ))}
                  {sec.faq?.map((f) => (
                    <div key={f.q} style={{ marginTop: "20px" }}>
                      <h3 style={{ fontSize: "1.06rem", lineHeight: 1.8, marginBlockEnd: 6 }}>{f.q}</h3>
                      <p style={{ fontSize: "1rem", lineHeight: 2.05, color: "var(--text-muted)", maxWidth: "700px", margin: 0 }}>
                        {f.a}
                      </p>
                    </div>
                  ))}
                </section>
              ))}

              {lies.length > 0 && (
                <section style={{ marginTop: "48px" }}>
                  <h2 style={{ fontSize: "1.35rem", marginBlockEnd: 16 }}>دوره‌های مرتبط</h2>
                  <div className="grid grid--2">
                    {lies.map((c) => (
                      <Link key={c.slug} href={`/courses/${urlSlugCours(c)}`} className="card" style={{ textDecoration: "none", color: "inherit" }}>
                        <div className="card-body" style={{ padding: "18px 20px" }}>
                          <span className="badge badge--pine" style={{ alignSelf: "flex-start", marginBlockEnd: 8 }}>{c.niveau}</span>
                          <strong style={{ fontSize: "1.02rem", lineHeight: 1.7, display: "block" }}>{c.titre}</strong>
                          <span className="meta" style={{ marginTop: 6, display: "block" }}>{num(c.dureeHeures)} ساعت · {toman(c.prix)}</span>
                        </div>
                      </Link>
                    ))}
                  </div>
                </section>
              )}
              {livresLies.length > 0 && (
                <section style={{ marginTop: "48px" }} aria-labelledby="cours-livres-titre">
                  <h2 id="cours-livres-titre" style={{ fontSize: "1.35rem", marginBlockEnd: 8 }}>
                    کتاب‌های مرتبط با این دوره
                  </h2>
                  <p className="meta" style={{ marginBlockEnd: 16, lineHeight: 1.9 }}>
                    این عنوان‌ها در کتابخانهٔ ما، همین دوره را به‌عنوان آموزش مکمل پیشنهاد می‌کنند.
                  </p>
                  <div className="cours-livres">
                    {livresLies.map((l) => (
                      <Link key={l.slug} href={`/books/${urlSlugLivre(l)}`} className="cours-livre">
                        <span className="cours-livre__cover">
                          <BookCover titre={l.titre} auteur={l.auteur} couleur={l.couleur} image={l.couverture} ratio="bandeau" />
                        </span>
                        <span className="cours-livre__body">
                          <span className="meta">{categorieDeLivre(l).titre}</span>
                          <strong>{l.titre}</strong>
                          <span className="price">{toman(l.prix)}</span>
                        </span>
                      </Link>
                    ))}
                  </div>
                  <style>{`
                    .cours-livres {
                      display: grid;
                      grid-template-columns: repeat(3, minmax(0, 1fr));
                      gap: 16px;
                    }
                    .cours-livre {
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
                    .cours-livre:hover {
                      border-color: var(--forest-300);
                      box-shadow: var(--shadow);
                      transform: translateY(-2px);
                    }
                    .cours-livre__cover { display: block; background: var(--espresso); }
                    .cours-livre__body {
                      display: grid;
                      gap: 3px;
                      padding: 13px 14px 15px;
                      align-content: start;
                    }
                    .cours-livre__body strong { font-size: 0.9rem; line-height: 1.7; color: var(--heading); }
                    .cours-livre__body .meta { font-size: 0.72rem; }
                    .cours-livre__body .price { font-size: 0.95rem; margin-block-start: 2px; }
                    @media (max-width: 860px) {
                      .cours-livres { grid-template-columns: 1fr 1fr; }
                    }
                    @media (max-width: 520px) {
                      .cours-livres { grid-template-columns: 1fr; }
                    }
                  `}</style>
                </section>
              )}
            </article>

            {/* جعبه خرید */}
            <aside className="price-box">
              <div className="panel">
                <div className="meta" style={{ marginBlockEnd: 4 }}>سرمایه‌گذاری آموزشی شما</div>
                <div className="price price--lg" style={{ marginBlockEnd: 16 }}>
                  {toman(cours.prix)}
                </div>
                <Acheter type="course" slug={cours.slug} urlSlug={coursSlugPublic} titre={cours.titre} />
                <DejaInscrit slug={cours.slug} urlSlug={coursSlugPublic} />
                <ul className="checklist" style={{ marginTop: 18, fontSize: "0.9rem" }}>
                  <li>دسترسی به محتوای خریداری‌شده طبق شرایط استفاده</li>
                  <li>به‌روزرسانی همان محصول طبق شرایط استفاده</li>
                </ul>
                <p className="meta" style={{ marginTop: 14, lineHeight: 1.8, display: "flex", gap: 7, alignItems: "center" }}>
                  <Icon name="lock" size={14} style={{ color: "var(--accent-text)" }} />
                  حالت نمایشی: خرید بدون پرداخت واقعی تأیید می‌شود.
                </p>
              </div>
            </aside>
          </div>
        </div>
      </section>
    </main>
  );
}
