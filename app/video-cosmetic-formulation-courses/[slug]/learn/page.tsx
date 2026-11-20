import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import type { CSSProperties } from "react";
import { accesEspace, leconsDuCours, progressionDe, sessionActuelle } from "@/lib/espace";
import { videosValides, minutesTotal, nbVideos } from "@/lib/videos";
import { lireCoursParSlug, urlSlugCours } from "@/lib/catalog";
import Icon from "@/components/Icon";

export const dynamic = "force-dynamic";
export const metadata = {
  title: "فضای دوره | زیبولوژی",
  robots: { index: false, follow: false },
};

const nombre = (n: number) => new Intl.NumberFormat("fa-IR").format(n);

/* /video-cosmetic-formulation-courses/[slug]/learn — tableau de bord du cours pour l'inscrit :
   progression, liste séquencée des leçons par module, sources. */
export default async function EspaceCoursPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const cours = lireCoursParSlug(slug);
  if (!cours) notFound();
  const coursId = cours.slug;
  const slugPublic = urlSlugCours(cours);

  const acces = await accesEspace(coursId);
  if (!acces) {
    // Connecté sans achat -> vers la fiche (page d'achat) ; anonyme -> login avec retour.
    const email = await sessionActuelle();
    if (email) redirect(`/video-cosmetic-formulation-courses/${slugPublic}`);
    redirect(`/login?next=${encodeURIComponent(`/video-cosmetic-formulation-courses/${slugPublic}/learn`)}`);
  }

  const { lecons, sources } = leconsDuCours(cours);
  const reglage = videosValides(coursId);
  const nVideos = nbVideos(coursId);
  const minutes = minutesTotal(coursId);
  const fait = new Set<number>(acces.eleve ? await progressionDe(acces.email, coursId) : []);
  const pct = lecons.length ? Math.round((fait.size / lecons.length) * 100) : 0;
  const prochaine = lecons.find((l) => !fait.has(l.id));

  const modules: { nom: string; lecons: typeof lecons }[] = [];
  for (const l of lecons) {
    const m = modules.find((x) => x.nom === l.module);
    if (m) m.lecons.push(l);
    else modules.push({ nom: l.module, lecons: [l] });
  }

  return (
    <main>
      <section className="section section--tight">
        <div className="container espace">
          <div className="espace__head">
            <div>
              <span className="eyebrow" style={{ margin: 0 }}>فضای آموزشی</span>
              <h1 style={{ fontSize: "1.6rem", margin: "2px 0 6px", lineHeight: 1.7 }}>{cours.titre}</h1>
              <p className="muted" style={{ margin: 0 }}>{cours.sousTitre}</p>
            </div>
            <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
              <Link href={`/video-cosmetic-formulation-courses/${slugPublic}`} className="btn btn--ghost btn--sm">صفحهٔ دوره</Link>
              <Link href="/account" className="btn btn--ghost btn--sm">حساب کاربری</Link>
            </div>
          </div>

          {acces.admin && (
            <div className="alert" style={{ marginBottom: 18 }}>
              پیش‌نمایش مدیریتی — پیشرفت درس‌ها فقط برای حساب‌های خریدار ذخیره می‌شود.
            </div>
          )}

          {nVideos > 0 && (
            <p className="espace__videos">
              ▶ {nombre(nVideos)} درس ویدیویی{minutes > 0 ? ` — مجموعاً ≈ ${nombre(minutes)} دقیقه` : ""}
            </p>
          )}

          <div className="espace__jauge">
            <div className="espace__jauge-piste" aria-hidden="true">
              <span style={{ "--p": `${pct}%` } as CSSProperties} />
            </div>
            <p className="meta" style={{ margin: 0 }} role="status">
              {nombre(fait.size)} از {nombre(lecons.length)} درس انجام شده — {nombre(pct)}٪
            </p>
          </div>

          {prochaine ? (
            <p style={{ margin: "18px 0 26px" }}>
              <Link className="btn btn--primary" href={`/video-cosmetic-formulation-courses/${slugPublic}/learn/${prochaine.id}`}>
                {fait.size ? "ادامهٔ دوره از درس" : "شروع دوره"} {nombre(prochaine.id)} ←
              </Link>
            </p>
          ) : (
            <div className="alert alert--ok" style={{ marginBottom: 26 }}>
              ✓ همهٔ درس‌های این دوره را انجام داده‌اید. برای مرور دوباره از فهرست پایین استفاده کنید.
            </div>
          )}

          <div className="espace__modules">
            {modules.map((m, mi) => (
              <section key={m.nom} className="card espace__module">
                <header className="espace__module-head">
                  <span className="badge badge--pine">بخش {nombre(mi + 1)}</span>
                  <h2>{m.nom}</h2>
                </header>
                <ol>
                  {m.lecons.map((l) => (
                    <li key={l.id}>
                      <Link href={`/video-cosmetic-formulation-courses/${slugPublic}/learn/${l.id}`}>
                        <span className={"espace__dot" + (fait.has(l.id) ? " is-fait" : "")} aria-hidden="true">
                          {fait.has(l.id) ? <Icon name="check" size={14} /> : nombre(l.id)}
                        </span>
                        <span className="espace__lecon-txt">
                          <strong>
                            {l.titre}
                            {reglage[String(l.id)] ? (
                              <span className="espace__duree">
                                ▶{reglage[String(l.id)].dureeMin ? " ≈ " + nombre(reglage[String(l.id)].dureeMin as number) + " دقیقه" : ""}
                              </span>
                            ) : null}
                          </strong>
                          {l.objectif ? <small>{l.objectif}</small> : null}
                        </span>
                      </Link>
                    </li>
                  ))}
                </ol>
              </section>
            ))}
          </div>

          {sources.length > 0 && (
            <section className="espace__sources card">
              <h2>منابع و مطالعات بیشتر</h2>
              <ol>
                {sources.map((s) => (
                  <li key={s} dir="ltr">{s}</li>
                ))}
              </ol>
            </section>
          )}
        </div>
      </section>
    </main>
  );
}
