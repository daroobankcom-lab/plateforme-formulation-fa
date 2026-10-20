import Link from "next/link";
import { notFound } from "next/navigation";
import { lireCours, lireCoursParSlug } from "@/lib/catalog";
import { toman, num, dateFa } from "@/lib/store";
import Acheter from "@/components/Acheter";
import JsonLd from "@/components/JsonLd";
import { alternates, titreSeoMarque, descriptionSeo, resumeComplet, offreCatalogue } from "@/lib/seo";
import { sectionsCours } from "@/lib/cours-contenu";

export const dynamic = "force-dynamic";

type Props = { params: Promise<{ slug: string }> };

export function generateStaticParams() {
  return lireCours().map((c) => ({ slug: c.slug }));
}

export async function generateMetadata({ params }: Props) {
  const { slug } = await params;
  const cours = lireCoursParSlug(slug);
  return {
    title: titreSeoMarque(cours?.titre, "دوره‌ها"),
    // La description éditoriale est complète ; le résumé, lui, était coupé
    // par un « … » dans 20 fiches sur 31.
    description: descriptionSeo(cours?.description || cours?.resume),
    ...alternates(`/courses/${slug}`),
  };
}

export default async function CourseDetailPage({ params }: Props) {
  const { slug } = await params;
  const cours = lireCoursParSlug(slug);
  if (!cours) notFound();

  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";
  const urlCours = `${siteUrl}/courses/${cours.slug}`;
  const sections = sectionsCours(cours);
  const accroche = resumeComplet(cours.resume, cours.description);
  const lies = lireCours()
    .filter((c) => c.slug !== cours.slug && c.pole === cours.pole)
    .slice(0, 3);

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
      <section className="section section--tight">
        <div className="container">
          <p style={{ fontSize: "0.88rem", color: "var(--mut)", marginBottom: 20 }}>
            <Link href="/courses">دوره‌ها</Link>
            <span aria-hidden="true"> / </span>
            <span>{cours.titre}</span>
          </p>

          <div style={{ display: "grid", gridTemplateColumns: "1fr minmax(280px, 360px)", gap: 44, alignItems: "start" }} className="cours-fiche">
            <div>
              <div style={{ display: "flex", gap: 8, flexWrap: "wrap", marginBottom: 14 }}>
                <span className="badge">{cours.niveau}</span>
                <span className="badge badge--pine">{cours.pole}</span>
                <span className="badge badge--line">
                  {num(cours.seances)} بخش ویدیویی · {num(cours.dureeHeures)} ساعت
                </span>
              </div>
              <h1 style={{ fontSize: "2.15rem", lineHeight: 1.5 }}>{cours.titre}</h1>
              <p style={{ fontFamily: "var(--serif)", fontSize: "1.15rem", color: "var(--mut)", margin: "0 0 22px" }}>
                {cours.sousTitre}
              </p>
              {/* Accroche : la première phrase complète du cours (le résumé
                  d'origine était coupé par « … » dans 20 fiches sur 31). */}
              <p style={{ fontSize: "1.05rem", lineHeight: 2.1, maxWidth: 680 }}>{accroche}</p>

              {sections.map((sec) => (
                <section key={sec.titre} style={{ marginTop: 36 }}>
                  <h2 style={{ fontSize: "1.45rem", lineHeight: 1.6, marginBottom: 14 }}>
                    {sec.titre}
                  </h2>
                  {sec.intro && (
                    <p style={{ fontSize: "1.02rem", lineHeight: 2.1, maxWidth: 700 }}>{sec.intro}</p>
                  )}
                  {sec.paragraphes?.map((texte, i) => (
                    <p key={i} style={{ fontSize: "1.02rem", lineHeight: 2.1, color: "var(--mut)", maxWidth: 700 }}>
                      {texte}
                    </p>
                  ))}
                  {sec.listeTitre && (
                    <p style={{ fontSize: "1rem", fontWeight: 600, margin: "18px 0 6px" }}>{sec.listeTitre}</p>
                  )}
                  {sec.liste && (
                    <ul style={{ margin: "0 0 10px", paddingInlineStart: 22, lineHeight: 2.05, maxWidth: 700 }}>
                      {sec.liste.map((item, i) => (
                        <li key={i}>{item}</li>
                      ))}
                    </ul>
                  )}
                  {sec.sousSections?.map((ss, i) => (
                    <div key={ss.titre} style={{ marginTop: 22 }}>
                      <h3 style={{ fontSize: "1.15rem", lineHeight: 1.7, marginBottom: 8 }}>
                        {num(i + 1)}. {ss.titre}
                      </h3>
                      {ss.texte && (
                        <p style={{ fontSize: "1rem", lineHeight: 2.05, color: "var(--mut)", maxWidth: 700, margin: 0 }}>
                          {ss.texte}
                        </p>
                      )}
                    </div>
                  ))}
                  {sec.faq?.map((f) => (
                    <div key={f.q} style={{ marginTop: 20 }}>
                      <h3 style={{ fontSize: "1.08rem", lineHeight: 1.8, marginBottom: 6 }}>{f.q}</h3>
                      <p style={{ fontSize: "1rem", lineHeight: 2.05, color: "var(--mut)", maxWidth: 700, margin: 0 }}>
                        {f.a}
                      </p>
                    </div>
                  ))}
                </section>
              ))}

              {lies.length > 0 && (
                <section style={{ marginTop: 40 }}>
                  <h2 style={{ fontSize: "1.45rem", marginBottom: 14 }}>دوره‌های مرتبط</h2>
                  <ul style={{ margin: 0, paddingInlineStart: 20, lineHeight: 2.05 }}>
                    {lies.map((c) => (
                      <li key={c.slug}>
                        <Link href={`/courses/${c.slug}`}>{c.titre}</Link> — {num(c.dureeHeures)} ساعت
                      </li>
                    ))}
                  </ul>
                </section>
              )}
            </div>

            {/* جعبه خرید */}
            <aside style={{ position: "sticky", top: 100 }}>
              <div
                style={{
                  background: "var(--white)",
                  border: "1px solid var(--line)",
                  borderRadius: 16,
                  padding: 26,
                  boxShadow: "var(--shadow)",
                }}
              >
                <div style={{ fontSize: "0.86rem", color: "var(--mut)", marginBottom: 4 }}>سرمایه‌گذاری آموزشی شما</div>
                <div className="price price--lg" style={{ marginBottom: 16 }}>
                  {toman(cours.prix)}
                </div>
                <Acheter type="course" slug={cours.slug} titre={cours.titre} />
                <ul style={{ listStyle: "none", margin: "18px 0 0", padding: 0, fontSize: "0.9rem", color: "var(--mut)" }}>
                  <li style={{ padding: "5px 0" }}>✓ دسترسی مادام‌العمر</li>
                  <li style={{ padding: "5px 0" }}>✓ گواهی‌نامه پایان دوره</li>
                  <li style={{ padding: "5px 0" }}>✓ پشتیبانی آموزشی</li>
                  <li style={{ padding: "5px 0" }}>✓ به‌روزرسانی رایگان محتوا</li>
                </ul>
                <p className="meta" style={{ marginTop: 14, lineHeight: 1.8 }}>
                  حالت نمایشی: خرید بدون پرداخت واقعی تأیید می‌شود.
                </p>
              </div>
            </aside>
          </div>
        </div>
      </section>

      <style>{`@media (max-width: 900px){.cours-fiche{grid-template-columns:1fr !important}}`}</style>
    </main>
  );
}
