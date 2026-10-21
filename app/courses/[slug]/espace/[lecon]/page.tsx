import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { accesEspace, leconsDuCours, progressionDe, sessionActuelle } from "@/lib/espace";
import { videoDeLecon } from "@/lib/videos";
import { lireCoursParSlug } from "@/lib/catalog";
import LeconActions from "@/components/LeconActions";
import Icon from "@/components/Icon";

export const dynamic = "force-dynamic";
export const metadata = {
  title: "درس دوره | کاسمتیک‌پرو",
  robots: { index: false, follow: false },
};

const nombre = (n: number) => new Intl.NumberFormat("fa-IR").format(n);

/* /courses/[slug]/espace/[lecon] — une leçon : contenu, points à retenir,
   auto-évaluation (questions/réponses), navigation et bouton « fait ». */
export default async function EspaceLeconPage({
  params,
}: {
  params: Promise<{ slug: string; lecon: string }>;
}) {
  const { slug, lecon } = await params;
  const cours = lireCoursParSlug(slug);
  if (!cours) notFound();

  const acces = await accesEspace(slug);
  if (!acces) {
    // Connecté sans achat -> vers la fiche (page d'achat) ; anonyme -> login avec retour.
    const email = await sessionActuelle();
    if (email) redirect(`/courses/${slug}`);
    redirect(`/login?next=${encodeURIComponent(`/courses/${slug}/espace/${lecon}`)}`);
  }

  const { lecons, sources } = leconsDuCours(cours);
  const id = Number(lecon);
  if (!Number.isInteger(id) || id < 1 || id > lecons.length) redirect(`/courses/${slug}/espace`);

  const l = lecons[id - 1];
  const fait = new Set(acces.eleve ? progressionDe(acces.email, slug) : []);
  const estFait = fait.has(id);
  const video = videoDeLecon(slug, id);
  const prec = id > 1 ? lecons[id - 2] : null;
  const suiv = id < lecons.length ? lecons[id] : null;

  return (
    <main>
      <section className="section section--tight">
        <div className="container lecon">
          <nav className="lecon__fil" aria-label="مسیر صفحه">
            <Link href={`/courses/${slug}/espace`}>فضای دوره</Link>
            <span aria-hidden="true">←</span>
            <span>{l.module}</span>
            <span aria-hidden="true">←</span>
            <strong>درس {nombre(id)} از {nombre(lecons.length)}</strong>
          </nav>

          <header className="lecon__head">
            <h1>{l.titre}</h1>
            {l.objectif ? <p className="lecon__objectif">هدف درس: {l.objectif}</p> : null}
          </header>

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
              {video.dureeMin ? <figcaption>≈&nbsp;{nombre(video.dureeMin)} دقیقه</figcaption> : null}
            </figure>
          ) : null}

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
            cours={slug}
            id={id}
            fait={estFait}
            suivant={suiv?.id ?? null}
            peutNoter={acces.eleve}
          />

          <nav className="lecon__nav" aria-label="درس بعدی و قبلی">
            {prec ? (
              <Link className="btn btn--ghost btn--sm" href={`/courses/${slug}/espace/${prec.id}`}>
                → درس {nombre(prec.id)}: {prec.titre}
              </Link>
            ) : (
              <span />
            )}
            {suiv ? (
              <Link className="btn btn--ghost btn--sm" href={`/courses/${slug}/espace/${suiv.id}`}>
                درس {nombre(suiv.id)}: {suiv.titre} ←
              </Link>
            ) : (
              <Link className="btn btn--ghost btn--sm" href={`/courses/${slug}/espace`}>
                بازگشت به فضای دوره ←
              </Link>
            )}
          </nav>
        </div>
      </section>
    </main>
  );
}
