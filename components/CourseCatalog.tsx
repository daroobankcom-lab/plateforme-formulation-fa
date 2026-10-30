"use client";

/**
 * Catalogue des 31 formations vidéo.
 *
 * Le catalogue se présente comme une galerie éditoriale : un visuel
 * photographique par formation, un titre lisible, les trois informations qui
 * décident d'un achat (niveau, volume, prix) et un seul appel à l'action.
 * Les filtres restent en haut, collants sur grand écran, pour que la
 * navigation dans 31 fiches ne demande jamais de remonter la page.
 *
 * Le composant est client (filtres instantanés) mais n'importe aucun module
 * Node : les visuels viennent de `lib/cours-images.ts`, simple table TypeScript.
 */

import { useId, useMemo, useState } from "react";
import Link from "next/link";
import type { Cours } from "@/lib/catalog";
import { visuelCours, srcRepli } from "@/lib/cours-images";

const NIVEAUX = ["همه", "مبتدی", "متوسط", "پیشرفته", "همه سطوح"] as const;

const nombre = (n: number) => new Intl.NumberFormat("fa-IR").format(n);
const toman = (n: number) => `${nombre(n)} تومان`;

/** Retire le préfixe « قطب ۱ — » pour n'afficher que le domaine. */
const domaine = (pole: string) => pole.replace(/^قطب [۰-۹0-9]+ — /, "");

export default function CourseCatalog({ courses }: { courses: Cours[] }) {
  const [recherche, setRecherche] = useState("");
  const [pole, setPole] = useState("همه");
  const [niveau, setNiveau] = useState<(typeof NIVEAUX)[number]>("همه");
  const idRecherche = useId();

  const poles = useMemo(() => {
    const comptes = new Map<string, number>();
    for (const c of courses) comptes.set(c.pole, (comptes.get(c.pole) ?? 0) + 1);
    return [{ nom: "همه", compte: courses.length }, ...Array.from(comptes, ([nom, compte]) => ({ nom, compte }))];
  }, [courses]);

  const visibles = useMemo(() => {
    const q = recherche.trim().toLocaleLowerCase("fa");
    return courses.filter((course) => {
      const dansPole = pole === "همه" || course.pole === pole;
      const dansNiveau = niveau === "همه" || course.niveau === niveau;
      if (!dansPole || !dansNiveau) return false;
      if (!q) return true;
      const texte = [course.titre, course.sousTitre, course.resume, course.description, course.pole, ...course.matieres]
        .join(" ")
        .toLocaleLowerCase("fa");
      return texte.includes(q);
    });
  }, [courses, niveau, pole, recherche]);

  const filtre = pole !== "همه" || niveau !== "همه" || recherche.trim() !== "";
  const reinitialiser = () => {
    setPole("همه");
    setNiveau("همه");
    setRecherche("");
  };

  return (
    <div className="cc">
      <div className="cc-barre">
        <div className="cc-recherche">
          <label htmlFor={idRecherche}>جست‌وجو در عنوان، سرفصل و مواد اولیه (INCI)</label>
          <div className="cc-recherche__champ">
            <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
              <circle cx="11" cy="11" r="7" />
              <path d="m20 20-3.6-3.6" />
            </svg>
            <input
              id={idRecherche}
              type="search"
              value={recherche}
              onChange={(event) => setRecherche(event.target.value)}
              placeholder="برای نمونه: امولسیون، سد پوستی، شامپو یا Ceramide"
              autoComplete="off"
            />
          </div>
        </div>

        <div className="cc-groupe" role="group" aria-label="فیلتر بر پایهٔ قطب آموزشی">
          <p className="cc-groupe__titre" id="cc-poles-titre">قطب آموزشی</p>
          <div className="cc-puces" role="group" aria-describedby="cc-poles-titre">
            {poles.map((item) => (
              <button
                key={item.nom}
                type="button"
                aria-pressed={pole === item.nom}
                className={pole === item.nom ? "is-active" : undefined}
                onClick={() => setPole(item.nom)}
              >
                {item.nom === "همه" ? "همهٔ قطب‌ها" : domaine(item.nom)}
                <span className="cc-puces__n">{nombre(item.compte)}</span>
              </button>
            ))}
          </div>
        </div>

        <div className="cc-groupe cc-groupe--niveaux" role="group" aria-label="فیلتر بر پایهٔ سطح">
          <p className="cc-groupe__titre" id="cc-niveaux-titre">سطح</p>
          <div className="cc-puces" role="group" aria-describedby="cc-niveaux-titre">
            {NIVEAUX.map((item) => (
              <button
                key={item}
                type="button"
                aria-pressed={niveau === item}
                className={niveau === item ? "is-active" : undefined}
                onClick={() => setNiveau(item)}
              >
                {item}
              </button>
            ))}
          </div>
        </div>
      </div>

      <div className="cc-resultats" aria-live="polite">
        <p>
          <strong>{nombre(visibles.length)}</strong> دوره از {nombre(courses.length)} دوره نمایش داده می‌شود
        </p>
        {filtre && (
          <button type="button" className="cc-reset" onClick={reinitialiser}>
            پاک‌کردن فیلترها
          </button>
        )}
      </div>

      {visibles.length ? (
        <ul className="cc-grille">
          {visibles.map((course) => {
            const visuel = visuelCours(course.urlSlug || course.slug);
            return (
              <li key={course.slug}>
                <article className="cc-carte">
                  <Link href={`/video-cosmetic-formulation-courses/${course.urlSlug || course.slug}`} className="cc-carte__lien">
                    <span className="cc-carte__media">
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
                        <span className="cc-carte__sans-visuel" aria-hidden="true" />
                      )}
                      <span className="cc-carte__pole">{domaine(course.pole)}</span>
                    </span>

                    <span className="cc-carte__corps">
                      <span className="cc-carte__meta">
                        <span className="badge">{course.niveau}</span>
                        <span className="cc-carte__volume">
                          {nombre(course.seances)} بخش · {nombre(course.dureeHeures)} ساعت
                        </span>
                      </span>
                      <h3 className="cc-carte__titre">{course.titre}</h3>
                      <span className="cc-carte__sous">{course.sousTitre}</span>
                      <span className="cc-carte__pied">
                        <span className="price">{toman(course.prix)}</span>
                        <span className="cc-carte__cta">مشاهدهٔ برنامه</span>
                      </span>
                    </span>
                  </Link>
                </article>
              </li>
            );
          })}
        </ul>
      ) : (
        <div className="cc-vide" role="status">
          <strong>دوره‌ای با این فیلتر پیدا نشد.</strong>
          <p>عبارت جست‌وجو را کوتاه‌تر کنید یا یکی از فیلترها را بردارید.</p>
          <button type="button" className="btn btn--primary btn--sm" onClick={reinitialiser}>
            نمایش هر ۳۱ دوره
          </button>
        </div>
      )}

      <style jsx>{`
        .cc { --cc-gap: clamp(16px, 2vw, 24px); }

        .cc-barre {
          position: relative;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          padding: clamp(16px, 2.4vw, 24px);
          box-shadow: var(--shadow);
          margin-block-end: 20px;
          display: grid;
          gap: 14px;
        }
        .cc-recherche > label {
          display: block;
          font-size: 0.78rem;
          font-weight: 700;
          color: var(--text-muted);
          margin-block-end: 8px;
        }
        .cc-recherche__champ {
          display: flex;
          align-items: center;
          gap: 10px;
          border: 1px solid var(--border-strong);
          border-radius: var(--radius-s);
          background: var(--bg-raised);
          padding-inline: 14px;
          transition: border-color 0.15s var(--ease-standard), box-shadow 0.15s var(--ease-standard);
        }
        .cc-recherche__champ:focus-within {
          border-color: var(--primary);
          box-shadow: 0 0 0 3px rgba(42, 107, 87, 0.16);
        }
        .cc-recherche__champ svg { color: var(--text-muted); flex: none; }
        .cc-recherche__champ input {
          flex: 1;
          border: 0;
          background: transparent;
          font: inherit;
          color: var(--text);
          padding-block: 12px;
          min-height: 48px;
          min-inline-size: 0;
        }
        .cc-recherche__champ input:focus { outline: none; }
        .cc-recherche__champ input::-webkit-search-cancel-button { cursor: pointer; }

        .cc-groupe__titre {
          margin: 0 0 8px;
          font-size: 0.78rem;
          font-weight: 700;
          color: var(--text-muted);
        }
        .cc-puces { display: flex; gap: 8px; flex-wrap: wrap; }
        .cc-puces button {
          display: inline-flex;
          align-items: center;
          gap: 7px;
          border: 1px solid var(--border-strong);
          background: var(--surface);
          color: var(--text);
          border-radius: 999px;
          min-height: 40px;
          padding: 7px 14px;
          font: 700 0.79rem var(--sans);
          cursor: pointer;
          transition: background 0.15s var(--ease-standard), border-color 0.15s, color 0.15s,
            transform 0.12s var(--ease-out-cubic);
        }
        .cc-puces button:hover { background: var(--forest-50); border-color: var(--forest-300); }
        .cc-puces button:active { transform: scale(0.97); }
        .cc-puces button:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; }
        .cc-puces button.is-active { background: var(--forest-900); border-color: var(--forest-900); color: #f2efe4; }
        .cc-puces__n {
          font-size: 0.7rem;
          font-weight: 700;
          opacity: 0.72;
          padding-inline-start: 6px;
          border-inline-start: 1px solid currentColor;
          line-height:1;
        }

        .cc-resultats {
          display: flex;
          justify-content: space-between;
          align-items: center;
          gap: 12px;
          flex-wrap: wrap;
          margin-block-end: 16px;
          color: var(--text-muted);
          font-size: 0.9rem;
        }
        .cc-resultats p { margin: 0; }
        .cc-resultats strong { color: var(--heading); }
        .cc-reset {
          border: 0;
          background: transparent;
          color: var(--link);
          font: 700 0.82rem var(--sans);
          cursor: pointer;
          padding: 8px 4px;
          text-decoration: underline;
          text-underline-offset: 4px;
        }
        .cc-reset:hover { color: var(--link-hover); }

        .cc-grille {
          list-style: none;
          margin: 0;
          padding: 0;
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: var(--cc-gap);
        }
        .cc-grille > li { display: flex; }

        .cc-carte {
          inline-size: 100%;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          overflow: hidden;
          box-shadow: 0 1px 2px rgba(28, 48, 41, 0.04);
          transition: transform 0.2s var(--ease-out-quint), box-shadow 0.2s var(--ease-out-quint),
            border-color 0.2s var(--ease-standard);
        }
        .cc-carte:hover { transform: translateY(-3px); box-shadow: var(--shadow); border-color: var(--forest-300); }
        .cc-carte:focus-within { border-color: var(--forest-300); box-shadow: var(--shadow); }
        .cc-carte__lien {
          display: flex;
          flex-direction: column;
          block-size: 100%;
          color: inherit;
          text-decoration: none;
        }
        .cc-carte__lien:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: -2px; }

        .cc-carte__media {
          position: relative;
          display: block;
          aspect-ratio: 3 / 2;
          overflow: hidden;
          background: var(--cream);
          /* liseré intérieur : détache la photo du fond sans contour coloré */
          box-shadow: inset 0 0 0 1px oklch(0 0 0 / 0.1);
        }
        .cc-carte__media img {
          inline-size: 100%;
          block-size: 100%;
          object-fit: cover;
          display: block;
          transition: transform 0.4s var(--ease-out-quint);
        }
        .cc-carte:hover .cc-carte__media img { transform: scale(1.035); }
        .cc-carte__pole {
          position: absolute;
          inset-block-end: 10px;
          inset-inline-start: 10px;
          background: rgba(15, 40, 32, 0.84);
          background: color-mix(in srgb, var(--forest-900) 88%, transparent);
          color: #f2efe4;
          font-size: 0.7rem;
          font-weight: 700;
          letter-spacing: 0.01em;
          padding: 5px 10px;
          border-radius: 999px;
          backdrop-filter: blur(2px);
        }
        .cc-carte__sans-visuel { display: block; block-size: 100%; background: var(--cream); }

        .cc-carte__corps {
          display: flex;
          flex-direction: column;
          gap: 8px;
          padding: 16px 18px 18px;
          flex: 1;
        }
        .cc-carte__meta { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
        .cc-carte__volume { font-size: 0.74rem; color: var(--text-muted); }
        .cc-carte__titre {
          margin: 0;
          font-size: 1.02rem;
          line-height: 1.7;
          color: var(--heading);
          font-weight: 800;
        }
        .cc-carte__sous {
          font-size: 0.86rem;
          line-height: 1.85;
          color: var(--text-muted);
          display: -webkit-box;
          -webkit-line-clamp: 2;
          -webkit-box-orient: vertical;
          overflow: hidden;
        }
        .cc-carte__pied {
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 10px;
          margin-block-start: auto;
          padding-block-start: 12px;
          border-block-start: 1px solid var(--border);
        }
        .cc-carte__pied .price { font-size: 0.98rem; }
        .cc-carte__cta {
          font-size: 0.78rem;
          font-weight: 700;
          color: var(--link);
          white-space: nowrap;
        }
        .cc-carte:hover .cc-carte__cta { color: var(--link-hover); }

        .cc-vide {
          padding: clamp(32px, 5vw, 56px) 22px;
          border: 1px dashed var(--border-strong);
          border-radius: var(--radius);
          text-align: center;
          background: var(--surface);
          display: grid;
          justify-items: center;
          gap: 10px;
        }
        .cc-vide p { margin: 0; color: var(--text-muted); }

        @media (max-width: 1024px) {
          .cc-grille { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        }
        @media (max-width: 620px) {
          .cc-grille { grid-template-columns: 1fr; }
          .cc-groupe--niveaux .cc-puces { flex-wrap: nowrap; overflow-x: auto; padding-block-end: 4px; }
          .cc-groupe--niveaux .cc-puces button { white-space: nowrap; }
        }
        @media (prefers-reduced-motion: reduce) {
          .cc-carte,
          .cc-carte__media img,
          .cc-puces button { transition: none; }
          .cc-carte:hover { transform: none; }
          .cc-carte:hover .cc-carte__media img { transform: none; }
        }
      `}</style>
    </div>
  );
}
