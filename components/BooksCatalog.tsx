"use client";

/**
 * Catalogue de la librairie (client) — 55 titres ne doivent pas s'afficher
 * d'un bloc : on expose 8 catégories, une recherche, un filtre de niveau et
 * une pagination progressive (12 titres, puis « نمایش بیشتر »).
 *
 * Conventions du projet : RTL, tokens de `globals.css`, cibles ≥ 44 px,
 * `aria-pressed` sur les filtres, compteur en `aria-live`.
 */

import { useMemo, useState } from "react";
import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";
import type { CategorieLivreId, LivreCarte, NiveauLivre } from "@/lib/librairie";
import { CATEGORIES_LIVRES, categorieDeLivre, urlSlugLivre } from "@/lib/librairie";

// Helpers locaux : `@/lib/store` lit le système de fichiers et ne doit pas
// entrer dans le bundle client (même approche que `CourseCatalog`).
const num = (n: number) => new Intl.NumberFormat("fa-IR").format(n);
const toman = (n: number) => `${num(n)} تومان`;

const NIVEAUX: NiveauLivre[] = ["همه سطوح", "مبتدی", "متوسط", "پیشرفته"];
const PAR_PAGE = 12;

type Tri = "pishnahadi" | "prix-asc" | "prix-desc" | "pages-desc";

export default function BooksCatalog({
  livres,
  categorieInitiale,
}: {
  livres: LivreCarte[];
  /** Permet d'arriver sur `/books?cat=peau` depuis un fil d'Ariane ou un lien. */
  categorieInitiale?: CategorieLivreId;
}) {
  const [recherche, setRecherche] = useState("");
  const [categorie, setCategorie] = useState<CategorieLivreId | "toutes">(
    categorieInitiale ?? "toutes",
  );
  const [niveau, setNiveau] = useState<NiveauLivre | "tous">("tous");
  const [tri, setTri] = useState<Tri>("pishnahadi");
  const [visibles, setVisibles] = useState(PAR_PAGE);

  const compterParCategorie = useMemo(() => {
    const compte = new Map<CategorieLivreId, number>();
    for (const livre of livres) {
      if (livre.categorie) compte.set(livre.categorie, (compte.get(livre.categorie) ?? 0) + 1);
    }
    return compte;
  }, [livres]);

  const filtres = useMemo(() => {
    const q = recherche.trim().toLocaleLowerCase("fa");
    const resultat = livres.filter((livre) => {
      const memeCategorie = categorie === "toutes" || livre.categorie === categorie;
      const memeNiveau = niveau === "tous" || (livre.niveau ?? "همه سطوح") === niveau;
      const texte = [livre.titre, livre.sousTitre, livre.resume].join(" ").toLocaleLowerCase("fa");
      return memeCategorie && memeNiveau && (!q || texte.includes(q));
    });

    if (tri === "prix-asc") return [...resultat].sort((a, b) => (a.prix ?? Infinity) - (b.prix ?? Infinity));
    if (tri === "prix-desc") return [...resultat].sort((a, b) => (b.prix ?? -Infinity) - (a.prix ?? -Infinity));
    if (tri === "pages-desc") return [...resultat].sort((a, b) => b.pages - a.pages);
    return resultat;
  }, [categorie, livres, niveau, recherche, tri]);

  const actifs = categorie !== "toutes" || niveau !== "tous" || recherche.trim().length > 0;
  const reinitialiser = () => {
    setCategorie("toutes");
    setNiveau("tous");
    setRecherche("");
    setTri("pishnahadi");
    setVisibles(PAR_PAGE);
  };

  const changerCategorie = (id: CategorieLivreId | "toutes") => {
    setCategorie(id);
    setVisibles(PAR_PAGE);
  };
  const changerNiveau = (valeur: NiveauLivre | "tous") => {
    setNiveau(valeur);
    setVisibles(PAR_PAGE);
  };

  return (
    <>
      {/* 1. Entrées par catégorie : donne une carte mentale du fonds. */}
      <div className="books-categories" aria-label="دسته‌بندی کتاب‌ها">
        {CATEGORIES_LIVRES.map((cat) => {
          const nombre = compterParCategorie.get(cat.id) ?? 0;
          const actif = categorie === cat.id;
          return (
            <button
              key={cat.id}
              type="button"
              className={`books-category${actif ? " is-active" : ""}`}
              onClick={() => changerCategorie(actif ? "toutes" : cat.id)}
              aria-pressed={actif}
            >
              <span className="books-category__icon" aria-hidden="true">
                <Icon name={cat.icone} size={19} />
              </span>
              <span className="books-category__texte">
                <strong>{cat.titre}</strong>
                <small>{cat.resume}</small>
              </span>
              <span className="books-category__count" aria-hidden="true">
                {num(nombre)}
              </span>
            </button>
          );
        })}
      </div>

      {/* 2. Recherche, niveau, tri. */}
      <div className="books-filters">
        <label className="books-search">
          <span>جست‌وجو در عنوان‌ها و موضوع‌ها</span>
          <span className="books-search__champ">
            <Icon name="search" size={17} />
            <input
              type="search"
              value={recherche}
              onChange={(e) => {
                setRecherche(e.target.value);
                setVisibles(PAR_PAGE);
              }}
              placeholder="مثلاً: امولسیون، شامپو، رتینول، صابون…"
              aria-label="جست‌وجو در کتاب‌ها"
            />
          </span>
        </label>

        <div className="books-filter-block">
          <strong id="filtre-niveau">سطح</strong>
          <div className="books-chips" role="group" aria-labelledby="filtre-niveau">
            <button
              type="button"
              className={niveau === "tous" ? "is-active" : ""}
              aria-pressed={niveau === "tous"}
              onClick={() => changerNiveau("tous")}
            >
              همه
            </button>
            {NIVEAUX.map((item) => (
              <button
                key={item}
                type="button"
                className={niveau === item ? "is-active" : ""}
                aria-pressed={niveau === item}
                onClick={() => changerNiveau(item)}
              >
                {item}
              </button>
            ))}
          </div>
        </div>

        <div className="books-filter-block books-filter-block--tri">
          <label htmlFor="tri-livres">ترتیب</label>
          <select
            id="tri-livres"
            value={tri}
            onChange={(e) => {
              setTri(e.target.value as Tri);
              setVisibles(PAR_PAGE);
            }}
          >
            <option value="pishnahadi">پیشنهاد ما</option>
            <option value="prix-asc">ارزان‌ترین</option>
            <option value="prix-desc">گران‌ترین</option>
            <option value="pages-desc">بیشترین صفحه</option>
          </select>
        </div>
      </div>

      {/* 3. Compteur et remise à zéro. */}
      <div className="books-results">
        <p aria-live="polite">
          <strong>{num(filtres.length)}</strong> کتاب
          {categorie !== "toutes" && <> در دستهٔ «{categorieDeLivre({ categorie }).titre}»</>}
        </p>
        {actifs && (
          <button type="button" onClick={reinitialiser}>
            پاک‌کردن فیلترها
          </button>
        )}
      </div>

      {/* 4. Grille de résultats. */}
      {filtres.length > 0 ? (
        <>
          <div className="books-grid">
            {filtres.slice(0, visibles).map((livre) => {
              const cat = categorieDeLivre(livre);
              return (
                <Link
                  key={livre.slug}
                  href={`/books/${urlSlugLivre(livre)}`}
                  className="book-card"
                  aria-label={typeof livre.prix === "number" ? `${livre.titre} — ${toman(livre.prix)}` : livre.titre}
                >
                  <span className="book-card__cover">
                    <BookCover
                      titre={livre.titre}
                      auteur="دکتر آریا مرادخانی"
                      couleur={livre.couleur}
                      image={livre.couverture}
                      ratio="bandeau"
                    />
                  </span>
                  <span className="book-card__body">
                    <span className="book-card__badges">
                      <span className="badge">{cat.titre}</span>
                      <span className="badge badge--line">{livre.niveau ?? "همه سطوح"}</span>
                    </span>
                    <span className="book-card__titre">{livre.titre}</span>
                    <span className="book-card__sous">{livre.sousTitre}</span>
                    <span className="book-card__extrait">{livre.resume}</span>
                    <span className="book-card__pied">
                      {typeof livre.prix === "number" ? (
                        <span className="price">{toman(livre.prix)}</span>
                      ) : null}
                      <span className="book-card__meta">
                        {num(livre.pages)} صفحه · {livre.format}
                      </span>
                    </span>
                    <span className="book-card__cta">مشاهده و خرید</span>
                  </span>
                </Link>
              );
            })}
          </div>

          {visibles < filtres.length && (
            <div className="books-plus">
              <button type="button" className="btn btn--primary btn--lg" onClick={() => setVisibles((n) => n + PAR_PAGE)}>
                نمایش {num(Math.min(PAR_PAGE, filtres.length - visibles))} کتاب بیشتر
              </button>
              <span className="meta">
                {num(visibles)} از {num(filtres.length)} کتاب نمایش داده شده است
              </span>
            </div>
          )}
        </>
      ) : (
        <div className="books-empty">
          <strong>کتابی با این فیلترها پیدا نشد.</strong>
          <p>عبارت جست‌وجو یا دسته را تغییر دهید؛ همهٔ {num(livres.length)} عنوان از فهرست پایین صفحه در دسترس است.</p>
          <button type="button" className="btn btn--primary btn--sm" onClick={reinitialiser}>
            نمایش همهٔ کتاب‌ها
          </button>
        </div>
      )}

      <style jsx>{`
        .books-categories {
          display: grid;
          grid-template-columns: repeat(4, minmax(0, 1fr));
          gap: 12px;
          margin-block-end: 26px;
        }
        .books-category {
          display: flex;
          align-items: flex-start;
          gap: 12px;
          text-align: start;
          padding: 16px 16px 14px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          cursor: pointer;
          font: inherit;
          color: var(--text);
          min-height: 96px;
          transition: border-color 0.16s var(--ease-standard), box-shadow 0.2s var(--ease-out-quint),
            transform 0.16s var(--ease-out-quint), background 0.16s var(--ease-standard);
        }
        .books-category:hover {
          border-color: var(--forest-300);
          box-shadow: var(--shadow);
          transform: translateY(-2px);
        }
        .books-category:focus-visible {
          outline: 2px solid var(--focus-ring);
          outline-offset: 2px;
        }
        .books-category.is-active {
          background: var(--forest-50);
          border-color: var(--forest-600);
          box-shadow: inset 0 0 0 1px var(--forest-600);
        }
        .books-category__icon {
          flex: none;
          inline-size: 36px;
          block-size: 36px;
          display: grid;
          place-items: center;
          border-radius: 10px;
          background: var(--forest-50);
          border: 1px solid var(--forest-100);
          color: var(--forest-600);
        }
        .books-category.is-active .books-category__icon {
          background: var(--forest-900);
          border-color: var(--forest-800);
          color: var(--saffron-300);
        }
        .books-category__texte {
          display: grid;
          gap: 3px;
          flex: 1;
        }
        .books-category__texte strong {
          font-size: 0.93rem;
          font-weight: 800;
          line-height: 1.7;
        }
        .books-category__texte small {
          font-size: 0.79rem;
          line-height: 1.8;
          color: var(--text-muted);
        }
        .books-category__count {
          flex: none;
          font-size: 0.78rem;
          font-weight: 800;
          color: var(--accent-text);
          background: var(--saffron-50);
          border: 1px solid var(--saffron-100);
          border-radius: var(--radius-xs);
          padding: 1px 8px;
        }

        .books-filters {
          display: grid;
          grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr) auto;
          gap: 18px 24px;
          align-items: end;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          padding: 20px 22px;
          box-shadow: var(--shadow);
        }
        .books-search span,
        .books-filter-block > strong,
        .books-filter-block > label {
          display: block;
          font-size: 0.79rem;
          font-weight: 700;
          color: var(--text-muted);
          margin-block-end: 9px;
        }
        .books-search__champ {
          display: flex;
          align-items: center;
          gap: 9px;
          border: 1px solid var(--border-strong);
          border-radius: var(--radius-s);
          background: var(--bg-raised);
          padding-inline: 13px;
          min-height: 48px;
          transition: border-color 0.15s var(--ease-standard), box-shadow 0.15s var(--ease-standard);
        }
        .books-search__champ :global(svg) {
          color: var(--text-faint);
          flex: none;
        }
        .books-search__champ:focus-within {
          border-color: var(--primary);
          box-shadow: 0 0 0 3px rgba(42, 107, 87, 0.16);
        }
        .books-search__champ input {
          border: 0;
          background: transparent;
          font: inherit;
          color: var(--text);
          inline-size: 100%;
          min-height: 46px;
          outline: none;
        }
        .books-chips {
          display: flex;
          gap: 8px;
          flex-wrap: wrap;
        }
        .books-chips button {
          min-height: 40px;
          padding: 7px 14px;
          border: 1px solid var(--border-strong);
          border-radius: var(--radius-xs);
          background: var(--surface);
          color: var(--text);
          font: 700 0.79rem var(--sans);
          cursor: pointer;
          transition: background 0.15s var(--ease-standard), border-color 0.15s, color 0.15s,
            transform 0.12s var(--ease-out-cubic);
        }
        .books-chips button:hover {
          background: var(--forest-50);
          border-color: var(--forest-300);
        }
        .books-chips button:active {
          transform: scale(0.97);
        }
        .books-chips button.is-active {
          background: var(--forest-900);
          border-color: var(--forest-900);
          color: var(--inverse-text);
        }
        .books-chips button:focus-visible {
          outline: 2px solid var(--focus-ring);
          outline-offset: 2px;
        }
        .books-filter-block--tri select {
          min-height: 44px;
          border: 1px solid var(--border-strong);
          border-radius: var(--radius-s);
          background: var(--bg-raised);
          color: var(--text);
          font: inherit;
          font-size: 0.86rem;
          padding: 8px 12px;
          cursor: pointer;
        }

        .books-results {
          display: flex;
          justify-content: space-between;
          align-items: center;
          gap: 12px;
          flex-wrap: wrap;
          margin-block: 22px 16px;
          color: var(--text-muted);
        }
        .books-results p {
          margin: 0;
          font-size: 0.92rem;
        }
        .books-results button {
          border: 0;
          background: transparent;
          color: var(--link);
          font: 700 0.85rem var(--sans);
          cursor: pointer;
          min-height: 44px;
          padding-inline: 6px;
          text-decoration: underline;
          text-decoration-color: var(--saffron-300);
          text-underline-offset: 3px;
        }
        .books-results button:hover {
          color: var(--link-hover);
        }

        .books-grid {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 22px;
        }
        .book-card {
          display: flex;
          flex-direction: column;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          overflow: hidden;
          color: inherit;
          text-decoration: none;
          transition: transform 0.2s var(--ease-out-quint), box-shadow 0.25s var(--ease-out-quint),
            border-color 0.2s var(--ease-standard);
        }
        .book-card:hover {
          transform: translateY(-4px);
          box-shadow: var(--shadow-l);
          border-color: var(--border-strong);
        }
        .book-card:focus-visible {
          outline: 2px solid var(--focus-ring);
          outline-offset: 3px;
        }
        .book-card__cover {
          display: block;
          background: var(--espresso);
          overflow: hidden;
          border-block-end: 1px solid var(--border);
        }
        .book-card__body {
          display: flex;
          flex-direction: column;
          gap: 6px;
          padding: 18px 20px 20px;
          flex: 1;
        }
        .book-card__badges {
          display: flex;
          gap: 6px;
          flex-wrap: wrap;
          margin-block-end: 2px;
        }
        .book-card__titre {
          font-family: var(--serif);
          font-size: 1.06rem;
          font-weight: 800;
          line-height: 1.7;
          color: var(--heading);
          /* Les titres longs sont tronqués avec « … » (le titre complet reste
             dans le DOM et sur la fiche du livre). */
          display: -webkit-box;
          -webkit-line-clamp: 2;
          -webkit-box-orient: vertical;
          overflow: hidden;
        }
        .book-card__sous {
          font-size: 0.83rem;
          line-height: 1.85;
          color: var(--text-muted);
          display: -webkit-box;
          -webkit-line-clamp: 2;
          -webkit-box-orient: vertical;
          overflow: hidden;
        }
        .book-card__extrait {
          font-size: 0.86rem;
          line-height: 1.95;
          color: var(--text-muted);
          display: -webkit-box;
          -webkit-line-clamp: 3;
          -webkit-box-orient: vertical;
          overflow: hidden;
          margin-block: 2px 10px;
        }
        .book-card__pied {
          display: flex;
          align-items: baseline;
          justify-content: space-between;
          gap: 10px;
          flex-wrap: wrap;
          margin-block-start: auto;
          padding-block-start: 12px;
          border-block-start: 1px solid var(--border);
        }
        .book-card__meta {
          font-size: 0.78rem;
          color: var(--text-faint);
          font-variant-numeric: tabular-nums;
        }
        .book-card__cta {
          margin-block-start: 10px;
          font-size: 0.85rem;
          font-weight: 800;
          color: var(--link);
          display: inline-flex;
          align-items: center;
          gap: 6px;
        }
        .book-card__cta::after {
          content: "←";
          color: var(--accent-text);
        }
        .book-card:hover .book-card__cta {
          color: var(--link-hover);
        }

        .books-plus {
          display: flex;
          flex-direction: column;
          align-items: center;
          gap: 10px;
          margin-block-start: 30px;
        }
        .books-empty {
          padding: 46px 24px;
          border: 1px dashed var(--border-strong);
          border-radius: var(--radius);
          background: var(--surface);
          text-align: center;
        }
        .books-empty p {
          color: var(--text-muted);
          margin: 8px 0 18px;
          line-height: 1.9;
        }

        @media (max-width: 1040px) {
          .books-categories {
            grid-template-columns: repeat(2, minmax(0, 1fr));
          }
          .books-filters {
            grid-template-columns: 1fr 1fr;
          }
          .books-filter-block--tri {
            grid-column: 1 / -1;
          }
          .books-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr));
          }
        }
        @media (max-width: 640px) {
          .books-categories {
            grid-template-columns: 1fr;
          }
          .books-filters {
            grid-template-columns: 1fr;
            padding: 18px;
          }
          .books-grid {
            grid-template-columns: 1fr;
          }
          .book-card__body {
            padding: 16px 16px 18px;
          }
        }
      `}</style>
    </>
  );
}
