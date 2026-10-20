"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import Icon from "@/components/Icon";
import type { ArticleResume } from "@/lib/catalog";

const nombre = (n: number) => new Intl.NumberFormat("fa-IR").format(n);

function dateFaClient(iso: string): string {
  try {
    const d = new Date(iso);
    if (Number.isNaN(d.getTime())) return iso;
    return d.toLocaleDateString("fa-IR", { year: "numeric", month: "long", day: "numeric" });
  } catch {
    return iso;
  }
}

const LIMITE_INITIALE = 120;

export default function BlogCatalog({ articles }: { articles: ArticleResume[] }) {
  const [recherche, setRecherche] = useState("");
  const [categorie, setCategorie] = useState("همه");
  const [limite, setLimite] = useState(LIMITE_INITIALE);

  const categories = useMemo(
    () => ["همه", ...Array.from(new Set(articles.map((a) => a.categorie)))],
    [articles]
  );

  const visibles = useMemo(() => {
    const q = recherche.trim().toLocaleLowerCase("fa");
    return articles.filter((a) => {
      const dansCat = categorie === "همه" || a.categorie === categorie;
      if (!dansCat) return false;
      if (!q) return true;
      const texte = [a.titre, a.extrait, a.categorie, a.slug].join(" ").toLocaleLowerCase("fa");
      return texte.includes(q);
    });
  }, [articles, categorie, recherche]);

  const affiches = visibles.slice(0, limite);

  return (
    <>
      <div className="blog-filters" aria-label="فیلتر مقالات وبلاگ">
        <label className="blog-search">
          <span>جست‌وجو در {nombre(articles.length)} مقاله تخصصی فرمولاسیون و مواد اولیه INCI</span>
          <input
            value={recherche}
            onChange={(e) => {
              setRecherche(e.target.value);
              setLimite(24);
            }}
            placeholder="برای مثال: نیاسینامید، امولسیون، ضدآفتاب، سرامید، شامپو بدون سولفات، HLB یا pH..."
            type="search"
          />
        </label>

        <div className="blog-filter-block">
          <strong>دسته‌بندی علمی</strong>
          <div className="blog-chips">
            {categories.map((cat) => {
              const count =
                cat === "همه"
                  ? articles.length
                  : articles.filter((x) => x.categorie === cat).length;
              return (
                <button
                  key={cat}
                  type="button"
                  aria-pressed={categorie === cat}
                  className={categorie === cat ? "is-active" : ""}
                  onClick={() => {
                    setCategorie(cat);
                    setLimite(24);
                  }}
                >
                  {cat === "همه" ? `همه مقالات (${nombre(count)})` : `${cat} (${nombre(count)})`}
                </button>
              );
            })}
          </div>
        </div>
      </div>

      <div className="blog-results">
        <p>
          نمایش <strong>{nombre(affiches.length)}</strong> از <strong>{nombre(visibles.length)}</strong> مقاله تخصصی
        </p>
        {(categorie !== "همه" || recherche) && (
          <button
            type="button"
            onClick={() => {
              setCategorie("همه");
              setRecherche("");
              setLimite(LIMITE_INITIALE);
            }}
          >
            پاک‌کردن فیلترها
          </button>
        )}
      </div>

      {affiches.length > 0 ? (
        <>
          <div className="grid grid--3">
            {affiches.map((a) => (
              <Link
                key={a.slug}
                href={"/blog/" + a.slug}
                className="card blog-card"
              >
                <div className="blog-card-media">
                  {a.image ? (
                    <img
                      src={a.image}
                      alt={a.titre}
                      loading="lazy"
                      className="blog-card-img"
                    />
                  ) : (
                    <div className="blog-card-fallback">
                      <Icon name="file-text" size={36} style={{ color: "var(--pine-d)" }} />
                    </div>
                  )}
                </div>
                <div className="card-body">
                  <div className="blog-badges">
                    <span className="badge badge--pine">{a.categorie}</span>
                    <span className="badge badge--line">{dateFaClient(a.date)}</span>
                    {a.tempsLecture && (
                      <span className="badge badge--line">{nombre(a.tempsLecture)} دقیقه مطالعه</span>
                    )}
                  </div>
                  <h2 className="card-title">{a.titre}</h2>
                  <p className="card-text">{a.extrait}</p>
                  <span className="blog-readmore">مطالعه کامل مقاله ←</span>
                </div>
              </Link>
            ))}
          </div>

          {visibles.length > limite && (
            <div style={{ textAlign: "center", marginTop: 32 }}>
              <button
                type="button"
                className="btn btn--primary"
                onClick={() => setLimite((prev) => prev + 24)}
              >
                نمایش مقالات بیشتر ({nombre(visibles.length - limite)} مقاله باقی‌مانده)
              </button>
            </div>
          )}
        </>
      ) : (
        <div className="blog-empty">
          <strong>مقاله‌ای با این عبارت پیدا نشد.</strong>
          <p>واژه دیگری را امتحان کنید یا فیلتر دسته‌بندی را تغییر دهید.</p>
        </div>
      )}

      <style jsx>{`
        .blog-filters {
          background: var(--white);
          border: 1px solid var(--line);
          border-radius: var(--radius);
          padding: 22px;
          margin-bottom: 24px;
          box-shadow: var(--shadow);
        }
        .blog-search span,
        .blog-filter-block > strong {
          display: block;
          font-size: 0.82rem;
          color: var(--mut);
          margin-bottom: 8px;
        }
        .blog-search input {
          width: 100%;
          border: 1px solid var(--line);
          border-radius: var(--radius-s);
          padding: 13px 15px;
          font: inherit;
          color: var(--ink);
          background: var(--paper);
        }
        .blog-search input:focus {
          outline: none;
          border-color: var(--pine);
        }
        .blog-filter-block {
          margin-top: 18px;
        }
        .blog-chips {
          display: flex;
          gap: 8px;
          flex-wrap: wrap;
        }
        .blog-chips button,
        .blog-results button {
          white-space: nowrap;
          border: 1px solid var(--line);
          background: var(--paper);
          color: var(--ink);
          border-radius: 999px;
          min-height: 40px;
          padding: 8px 15px;
          font: 700 0.83rem var(--sans);
          cursor: pointer;
          transition: background 0.15s var(--ease-out-cubic), color 0.15s var(--ease-out-cubic), border-color 0.15s var(--ease-out-cubic), transform 0.12s var(--ease-out-cubic);
        }
        .blog-chips button:active,
        .blog-results button:active {
          transform: scale(0.96);
        }
        .blog-chips button.is-active {
          background: var(--pine);
          border-color: var(--pine);
          color: var(--white);
        }
        .blog-results {
          display: flex;
          justify-content: space-between;
          align-items: center;
          margin: 0 0 18px;
          color: var(--mut);
        }
        .blog-results p {
          margin: 0;
        }
        .blog-results button {
          color: var(--pine);
          background: transparent;
        }
        .blog-card {
          text-decoration: none;
          color: inherit;
          overflow: hidden;
        }
        .blog-card-media {
          height: 185px;
          background: linear-gradient(135deg, var(--pine-l), var(--cream));
          overflow: hidden;
          position: relative;
        }
        .blog-card-img {
          width: 100%;
          height: 100%;
          object-fit: cover;
          display: block;
          transition: transform 0.28s var(--ease-out-quint);
        }
        .blog-card:hover .blog-card-img {
          transform: scale(1.03);
        }
        .blog-card-fallback {
          width: 100%;
          height: 100%;
          display: grid;
          place-items: center;
        }
        .blog-badges {
          display: flex;
          gap: 8px;
          margin-bottom: 10px;
          flex-wrap: wrap;
        }
        .blog-readmore {
          color: var(--pine);
          font-weight: 800;
          font-size: 0.9rem;
          margin-top: auto;
        }
        .blog-empty {
          padding: 50px 22px;
          border: 1px dashed var(--line);
          border-radius: var(--radius);
          text-align: center;
          background: var(--white);
        }
        .blog-empty p {
          margin: 8px 0 0;
          color: var(--mut);
        }
      `}</style>
    </>
  );
}
