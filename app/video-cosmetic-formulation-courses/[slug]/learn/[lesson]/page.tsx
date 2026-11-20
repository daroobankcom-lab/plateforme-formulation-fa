import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { accesEspace, leconsDuCours, progressionDe, sessionActuelle } from "@/lib/espace";
import { videoDeLecon } from "@/lib/videos";
import { lireCoursParSlug, urlSlugCours } from "@/lib/catalog";
import LeconActions from "@/components/LeconActions";
import Icon from "@/components/Icon";

export const dynamic = "force-dynamic";
export const metadata = {
  title: "درس دوره | زیبولوژی",
  robots: { index: false, follow: false },
};

const nombre = (n: number) => new Intl.NumberFormat("fa-IR").format(n);

/* /video-cosmetic-formulation-courses/[slug]/learn/[lesson] — une leçon : contenu, points à retenir,
   auto-évaluation (questions/réponses), navigation et bouton « fait ». */
export default async function EspaceLeconPage({
  params,
}: {
  params: Promise<{ slug: string; lesson: string }>;
}) {
  const { slug, lesson } = await params;
  const cours = lireCoursParSlug(slug);
  if (!cours) notFound();
  const coursId = cours.slug;
  const slugPublic = urlSlugCours(cours);

  const acces = await accesEspace(coursId);
  if (!acces) {
    // Connecté sans achat -> vers la fiche (page d'achat) ; anonyme -> login avec retour.
    const email = await sessionActuelle();
    if (email) redirect(`/video-cosmetic-formulation-courses/${slugPublic}`);
    redirect(`/login?next=${encodeURIComponent(`/video-cosmetic-formulation-courses/${slugPublic}/learn/${lesson}`)}`);
  }

  const { lecons, sources } = leconsDuCours(cours);
  const id = Number(lesson);
  if (!Number.isInteger(id) || id < 1 || id > lecons.length) redirect(`/video-cosmetic-formulation-courses/${slugPublic}/learn`);

  const l = lecons[id - 1];
  const fait = new Set<number>(acces.eleve ? await progressionDe(acces.email, coursId) : []);
  const estFait = fait.has(id);
  // lecteur vidéo à côté du texte
  const video = videoDeLecon(coursId, id);
  const nVideos = lecons.reduce((s, x) => s + (videoDeLecon(coursId, x.id) ? 1 : 0), 0);
  const prec = id > 1 ? lecons[id - 2] : null;
  const suiv = id < lecons.length ? lecons[id] : null;

  return (
    <main>
      <section className="section section--tight">
        <div className="container lecon lecon--with-media">
          <nav className="lecon__fil" aria-label="مسیر صفحه">
            <Link href={`/video-cosmetic-formulation-courses/${slugPublic}/learn`}>فضای دوره</Link>
            <span aria-hidden="true">←</span>
            <span>{l.module}</span>
            <span aria-hidden="true">←</span>
            <strong>درس {nombre(id)} از {nombre(lecons.length)}</strong>
          </nav>

          <div className="lecon__grille">
            <aside className="lecon__media">
              <div className="lecon__media-card">
                {video ? (
                  <figure className="lecon__player">
                    <iframe
                      src={video.embed}
                      title={video.titre || `ویدیوی درس ${nombre(id)}`}
                      allow="autoplay; fullscreen; picture-in-picture; encrypted-media"
                      allowFullScreen
                      referrerPolicy="no-referrer"
                      loading="lazy"
                    />
                  </figure>
                ) : (
                  <div className="lecon__player lecon__player--vide" role="img" aria-label="ویدیوی این درس هنوز منتشر نشده است">
                    <span className="lecon__play" aria-hidden="true">
                      <Icon name="circle-play" size={30} />
                    </span>
                    <strong>ویدیوی این درس</strong>
                    <p>به‌زودی در همین قاب منتشر می‌شود؛ متن و خودآزمون همین درس از همین حالا کامل است.</p>
                  </div>
                )}
                <div className="lecon__media-meta">
                  <span>{`درس ${nombre(id)} از ${nombre(lecons.length)}`}</span>
                  <span>{video ? `آمادهٔ پخش${video.dureeMin ? ` — ≈ ${nombre(video.dureeMin)} دقیقه` : ""}` : nVideos > 0 ? `${nombre(nVideos)} از ${nombre(lecons.length)} درس ویدیو دارد` : "ویدیوها در حال آماده‌سازی"}</span>
                </div>
              </div>
            </aside>

            <div className="lecon__texte">

          <header className="lecon__head">
            <h1>{l.titre}</h1>
            {l.objectif ? <p className="lecon__objectif">هدف درس: {l.objectif}</p> : null}
          </header>

          <div className="lecon__corps">
            {l.corps.map((b, i) => {
              if (b.t === "h") return <h2 key={i}>{b.x}</h2>;
              if (b.t === "liste")
                return (
                  <ul key={i}>
                    {b.x.map((item, j) => (
                      <li key={j}>{item}</li>
                    ))}
                  </ul>
                );
              if (b.t === "note") return <aside key={i} className="bloc-note">{b.x}</aside>;
              if (b.t === "video")
                return (
                  <video
                    key={i}
                    controls
                    preload="metadata"
                    src={b.x}
                    className="lecon__video"
                    style={{ aspectRatio: "16 / 9", background: "var(--forest-950)" }}
                  />
                );
              return <p key={i}>{b.x}</p>;
            })}
          </div>

          {l.aRetenir?.length ? (
            <aside className="lecon__retenir">
              <h2>
                <Icon name="check" size={16} />
                <span>نکات کلیدی این درس</span>
              </h2>
              <ul>
                {l.aRetenir.map((k, i) => (
                  <li key={i}>{k}</li>
                ))}
              </ul>
            </aside>
          ) : null}

          {l.questions?.length ? (
            <section className="lecon__quiz">
              <h2>خودآزمون</h2>
              <p className="muted" style={{ margin: "0 0 12px" }}>
                پیش از دیدن پاسخ، خودتان جواب را بنویسید.
              </p>
              {l.questions.map((q, i) => (
                <details key={i}>
                  <summary>
                    <span className="lecon__quiz-n">{nombre(i + 1)}</span>
                    {q.q}
                  </summary>
                  <p>{q.a}</p>
                </details>
              ))}
            </section>
          ) : null}

          {sources.length > 0 && (
            <p className="lecon__sources">
              منبع پیشنهادی: <span dir="ltr">{sources[0]}</span>
            </p>
          )}

          <LeconActions
            cours={coursId}
            urlSlug={slugPublic}
            id={id}
            fait={estFait}
            suivant={suiv?.id ?? null}
            peutNoter={acces.eleve}
          />

          <nav className="lecon__nav" aria-label="درس بعدی و قبلی">
            {prec ? (
              <Link className="btn btn--ghost btn--sm" href={`/video-cosmetic-formulation-courses/${slugPublic}/learn/${prec.id}`}>
                → درس {nombre(prec.id)}: {prec.titre}
              </Link>
            ) : (
              <span />
            )}
            {suiv ? (
              <Link className="btn btn--ghost btn--sm" href={`/video-cosmetic-formulation-courses/${slugPublic}/learn/${suiv.id}`}>
                درس {nombre(suiv.id)}: {suiv.titre} ←
              </Link>
            ) : (
              <Link className="btn btn--ghost btn--sm" href={`/video-cosmetic-formulation-courses/${slugPublic}/learn`}>
                بازگشت به فضای دوره ←
              </Link>
            )}
          </nav>
            </div>
          </div>
        </div>
      </section>
    </main>
  );
}
