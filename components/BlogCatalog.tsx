"use client";

import { useMemo, useState, useEffect } from "react";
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

const PAR_PAGE = 10;

export default function BlogCatalog({ articles }: { articles: ArticleResume[] }) {
  const [recherche, setRecherche] = useState("");
  const [categorie, setCategorie] = useState("همه");
  const [page, setPage] = useState(1);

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

  const totalPages = Math.max(1, Math.ceil(visibles.length / PAR_PAGE));
  const pageSafe = Math.min(page, totalPages);
  const debut = (pageSafe - 1) * PAR_PAGE;
  const pagines = visibles.slice(debut, debut + PAR_PAGE);

  // Reset to page 1 when filter changes
  useEffect(() => {
    setPage(1);
  }, [recherche, categorie]);

  // Scroll to top of list on page change
  useEffect(() => {
    if (typeof window !== "undefined" && pageSafe > 1) {
      const el = document.querySelector(".blog-results");
      if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }, [pageSafe]);

  // Build page numbers with ellipsis
  const pages = useMemo(() => {
    const nums: (number | "...")[] = [];
    if (totalPages <= 7) {
      for (let i = 1; i <= totalPages; i++) nums.push(i);
    } else {
      nums.push(1);
      if (pageSafe > 3) nums.push("...");
      const start = Math.max(2, pageSafe - 1);
      const end = Math.min(totalPages - 1, pageSafe + 1);
      for (let i = start; i <= end; i++) nums.push(i);
      if (pageSafe < totalPages - 2) nums.push("...");
      nums.push(totalPages);
    }
    return nums;
  }, [totalPages, pageSafe]);

  return (
    <>
      <div className="blog-filters" aria-label="فیلتر مقالات وبلاگ">
        <label className="blog-search">
          <span>جست‌وجو در {nombre(articles.length)} مقاله تخصصی فرمولاسیون و مواد اولیه INCI</span>
          <input
            value={recherche}
            onChange={(e) => setRecherche(e.target.value)}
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
                  onClick={() => setCategorie(cat)}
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
          نمایش <strong>{nombre(pagines.length)}</strong> از <strong>{nombre(visibles.length)}</strong> مقاله تخصصی
          {totalPages > 1 && (
            <span style={{ marginInlineStart: 8 }}>
              — صفحه <strong>{nombre(pageSafe)}</strong> از <strong>{nombre(totalPages)}</strong>
            </span>
          )}
        </p>
        {(categorie !== "همه" || recherche) && (
          <button
            type="button"
            onClick={() => {
              setCategorie("همه");
              setRecherche("");
            }}
          >
            پاک‌کردن فیلترها
          </button>
        )}
      </div>

      {pagines.length > 0 ? (
        <>
          <div className="grid grid--3">
            {pagines.map((a) => (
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

          {totalPages > 1 && (
            <nav
              aria-label="صفحه‌بندی مقالات"
              className="blog-pagination"
            >
              <button
                type="button"
                className="blog-page-btn blog-page-nav"
                disabled={pageSafe <= 1}
                onClick={() => setPage((p) => Math.max(1, p - 1))}
                aria-label="صفحه قبلی"
              >
                → قبلی
              </button>

              <div className="blog-page-numbers">
                {pages.map((num, idx) =>
                  num === "..." ? (
                    <span key={`dots-${idx}`} className="blog-page-dots">
                      …
                    </span>
                  ) : (
                    <button
                      key={num}
                      type="button"
                      className={num === pageSafe ? "blog-page-btn is-active" : "blog-page-btn"}
                      aria-current={num === pageSafe ? "page" : undefined}
                      aria-label={`صفحه ${nombre(num as number)}`}
                      onClick={() => setPage(num as number)}
                    >
                      {nombre(num as number)}
                    </button>
                  )
                )}
              </div>

              <button
                type="button"
                className="blog-page-btn blog-page-nav"
                disabled={pageSafe >= totalPages}
                onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
                aria-label="صفحه بعدی"
              >
                بعدی ←
              </button>
            </nav>
          )}

          <p
            style={{
              textAlign: "center",
              marginTop: 16,
              fontSize: "0.84rem",
              color: "var(--mut)",
            }}
          >
            {nombre(visibles.length)} مقاله در {nombre(totalPages)} صفحه — هر صفحه {nombre(PAR_PAGE)} مقاله
          </p>
        </>
      ) : (
        <div className="blog-empty">
          <strong>مقاله‌ای با این عبارت پیدا نشد.</strong>
          <p>واژه دیگری را امتحان کنید یا فیلتر دسته‌بندی را تغییر دهید.</p>
        </div>
      )}

      <style jsx>{`
        .blog-filters {
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius);
          padding: 22px 24px;
          margin-bottom: 24px;
          box-shadow: var(--shadow);
        }
        .blog-search span,
        .blog-filter-block > strong {
          display: block;
          font-size: 0.81rem;
          font-weight: 700;
          color: var(--text-muted);
          margin-bottom: 9px;
        }
        .blog-search input {
          width: 100%;
          border: 1px solid var(--border-strong);
          border-radius: var(--radius-s);
          padding: 13px 16px;
          min-height: 48px;
          font: inherit;
          color: var(--text);
          background: var(--bg-raised);
          transition: border-color 0.15s var(--ease-standard), box-shadow 0.15s var(--ease-standard);
        }
        .blog-search input:hover { border-color: var(--forest-300); }
        .blog-search input:focus {
          outline: none;
          border-color: var(--primary);
          box-shadow: 0 0 0 3px rgba(42, 107, 87, 0.16);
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
          border: 1px solid var(--border-strong);
          background: var(--surface);
          color: var(--text);
          border-radius: var(--radius-xs);
          min-height: 40px;
          padding: 8px 15px;
          font: 700 0.81rem var(--sans);
          cursor: pointer;
          transition: background 0.15s var(--ease-standard), color 0.15s var(--ease-standard), border-color 0.15s var(--ease-standard), transform 0.12s var(--ease-out-cubic);
        }
        .blog-chips button:hover,
        .blog-results button:hover { background: var(--forest-50); border-color: var(--forest-300); }
        .blog-chips button:active,
        .blog-results button:active {
          transform: scale(0.96);
        }
        .blog-chips button.is-active,
        .blog-chips button[aria-pressed="true"] {
          background: var(--forest-900);
          border-color: var(--forest-900);
          color: var(--inverse-fg);
        }
        .blog-results {
          display: flex;
          justify-content: space-between;
          align-items: center;
          margin: 0 0 18px;
          color: var(--text-muted);
          flex-wrap: wrap;
          gap: 12px;
        }
        .blog-results p {
          margin: 0;
        }
        .blog-results button {
          color: var(--link);
          background: transparent;
          border-color: transparent;
        }
        .blog-results button:hover { background: var(--forest-50); border-color: transparent; color: var(--link-hover); }
        .blog-card {
          text-decoration: none;
          color: inherit;
          overflow: hidden;
        }
        .blog-card-media {
          height: 185px;
          background: linear-gradient(150deg, var(--forest-50), var(--sand-l));
          overflow: hidden;
          position: relative;
        }
        .blog-card-media::after {
          content: "";
          position: absolute;
          inset: 0;
          background-image: var(--grain);
          opacity: 0.05;
          pointer-events: none;
        }
        .blog-card-img {
          width: 100%;
          height: 100%;
          object-fit: cover;
          display: block;
          transition: transform 0.3s var(--ease-out-quint);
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
          color: var(--link);
          font-weight: 800;
          font-size: 0.9rem;
          margin-top: auto;
          display: inline-flex;
          align-items: center;
          gap: 6px;
          border-block-end: 2px solid var(--saffron-200);
          padding-block-end: 2px;
          transition: border-color 0.15s var(--ease-standard), color 0.15s var(--ease-standard);
        }
        .blog-card:hover .blog-readmore { border-block-end-color: var(--accent); color: var(--link-hover); }
        .blog-empty {
          padding: 50px 22px;
          border: 1px dashed var(--border-strong);
          border-radius: var(--radius);
          text-align: center;
          background: var(--surface);
        }
        .blog-empty p {
          margin: 8px 0 0;
          color: var(--text-muted);
        }
        .blog-pagination {
          display: flex;
          justify-content: center;
          align-items: center;
          gap: 12px;
          margin-top: 36px;
          flex-wrap: wrap;
          direction: rtl;
        }
        .blog-page-numbers {
          display: flex;
          gap: 6px;
          align-items: center;
          flex-wrap: wrap;
          justify-content: center;
        }
        .blog-page-btn {
          min-width: 42px;
          height: 42px;
          padding: 0 12px;
          border: 1px solid var(--border);
          background: var(--surface);
          color: var(--text);
          border-radius: var(--radius-s);
          font: 700 0.9rem var(--sans);
          cursor: pointer;
          transition: border-color 0.15s var(--ease-standard), color 0.15s, background 0.15s, box-shadow 0.2s var(--ease-out-quint);
          display: inline-flex;
          align-items: center;
          justify-content: center;
        }
        .blog-page-btn:hover:not(:disabled):not(.is-active) {
          border-color: var(--primary);
          color: var(--forest-700);
          background: var(--forest-50);
        }
        .blog-page-btn.is-active {
          background: var(--forest-900);
          border-color: var(--forest-900);
          color: var(--inverse-fg);
          box-shadow: var(--shadow);
        }
        .blog-page-btn:disabled {
          opacity: 0.4;
          cursor: not-allowed;
        }
        .blog-page-nav {
          min-width: 90px;
          background: var(--surface);
        }
        .blog-page-dots {
          padding: 0 6px;
          color: var(--text-muted);
          font-weight: 700;
        }
      `}</style>
    </>
  );
}
