import Link from "next/link";
import { notFound } from "next/navigation";
import { lireCours, lireCoursParSlug } from "@/lib/catalog";
import { toman, num, dateFa } from "@/lib/store";
import Acheter from "@/components/Acheter";
import JsonLd from "@/components/JsonLd";
import { alternates, titreSeoMarque, descriptionSeo } from "@/lib/seo";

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
    description: descriptionSeo(cours?.resume),
    ...alternates(`/courses/${slug}`),
  };
}

export default async function CourseDetailPage({ params }: Props) {
  const { slug } = await params;
  const cours = lireCoursParSlug(slug);
  if (!cours) notFound();

  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";
  const urlCours = `${siteUrl}/courses/${cours.slug}`;

  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "Course",
          name: cours.titre,
          description: cours.resume,
          url: urlCours,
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
          offers: {
            "@type": "Offer",
            price: cours.prix,
            priceCurrency: "IRR",
            url: urlCours,
            availability: "https://schema.org/InStock",
          },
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
              <p style={{ fontSize: "1.05rem", lineHeight: 2.1, maxWidth: 680 }}>{cours.resume}</p>
              <div style={{ whiteSpace: "pre-line", lineHeight: 2.1, color: "var(--mut)", maxWidth: 680 }}>{cours.description}</div>

              <div style={{ marginTop: 34 }}>
                <h2 style={{ fontSize: "1.35rem" }}>سرفصل‌های دوره</h2>
                <ol style={{ padding: 0, margin: 0, listStyle: "none", counterReset: "sh" }}>
                  {cours.programme.map((p, i) => (
                    <li
                      key={i}
                      style={{
                        display: "flex",
                        gap: 14,
                        padding: "13px 0",
                        borderBottom: "1px solid var(--line)",
                        fontSize: "0.98rem",
                        lineHeight: 1.9,
                      }}
                    >
                      <span
                        style={{
                          width: 32,
                          height: 32,
                          flex: "none",
                          borderRadius: "50%",
                          background: "var(--pine-l)",
                          color: "var(--pine)",
                          display: "grid",
                          placeItems: "center",
                          fontWeight: 800,
                          fontSize: "0.9rem",
                        }}
                      >
                        {num(i + 1)}
                      </span>
                      <span>{p}</span>
                    </li>
                  ))}
                </ol>
              </div>

              {cours.matieres.length > 0 && (
                <div
                  style={{
                    marginTop: 30,
                    background: "var(--cream)",
                    border: "1px solid var(--line)",
                    borderRadius: 12,
                    padding: "22px 26px",
                  }}
                >
                  <h2 style={{ fontSize: "1.12rem", marginBottom: 12 }}>مواد اولیه شاخص این دوره</h2>
                  <ul style={{ margin: 0, padding: 0, listStyle: "none" }}>
                    {cours.matieres.map((m, i) => (
                      <li key={i} style={{ padding: "6px 0", fontSize: "0.95rem" }}>
                        • {m}
                      </li>
                    ))}
                  </ul>
                </div>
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
