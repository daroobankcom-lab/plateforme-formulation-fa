"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import type { Cours } from "@/lib/catalog";
import { resumeComplet } from "@/lib/seo";

const TEINTES: Record<string, string> = {
  pin: "var(--mint-l)",
  laiton: "var(--brass-l)",
  argile: "var(--blush-l)",
  prune: "var(--orchid-l)",
  sauge: "var(--mint)",
  encre: "var(--mist)",
};

const NIVEAUX = ["همه", "مبتدی", "متوسط", "پیشرفته", "همه سطوح"];
const nombre = (n: number) => new Intl.NumberFormat("fa-IR").format(n);
const toman = (n: number) => `${nombre(n)} تومان`;

export default function CourseCatalog({ courses }: { courses: Cours[] }) {
  const [recherche, setRecherche] = useState("");
  const [pole, setPole] = useState("همه");
  const [niveau, setNiveau] = useState("همه");
  const poles = useMemo(() => ["همه", ...Array.from(new Set(courses.map((c) => c.pole)))], [courses]);

  const visibles = useMemo(() => {
    const q = recherche.trim().toLocaleLowerCase("fa");
    return courses.filter((course) => {
      const dansPole = pole === "همه" || course.pole === pole;
      const dansNiveau = niveau === "همه" || course.niveau === niveau;
      const texte = [course.titre, course.sousTitre, course.resume, course.pole, ...course.matieres].join(" ").toLocaleLowerCase("fa");
      return dansPole && dansNiveau && (!q || texte.includes(q));
    });
  }, [courses, niveau, pole, recherche]);

  return (
    <>
      <div className="course-filters" aria-label="فیلتر دوره‌ها">
        <label className="course-search">
          <span>جست‌وجو در دوره‌ها و مواد INCI</span>
          <input
            value={recherche}
            onChange={(event) => setRecherche(event.target.value)}
            placeholder="برای مثال: امولسیون، پوست، شامپو یا Ceramide"
            type="search"
          />
        </label>

        <div className="course-filter-block">
          <strong>حوزه تخصصی</strong>
          <div className="course-chips">
            {poles.map((item) => (
              <button key={item} type="button" className={pole === item ? "is-active" : ""} onClick={() => setPole(item)}>
                {item === "همه" ? `همه حوزه‌ها (${nombre(courses.length)})` : item}
              </button>
            ))}
          </div>
        </div>

        <div className="course-filter-block course-levels">
          <strong>سطح</strong>
          <div className="course-chips">
            {NIVEAUX.map((item) => (
              <button key={item} type="button" className={niveau === item ? "is-active" : ""} onClick={() => setNiveau(item)}>
                {item}
              </button>
            ))}
          </div>
        </div>
      </div>

      <div className="course-results">
        <p><strong>{nombre(visibles.length)}</strong> دوره نمایش داده می‌شود</p>
        {(pole !== "همه" || niveau !== "همه" || recherche) && (
          <button type="button" onClick={() => { setPole("همه"); setNiveau("همه"); setRecherche(""); }}>
            پاک‌کردن فیلترها
          </button>
        )}
      </div>

      {visibles.length ? (
        <div className="grid grid--3">
          {visibles.map((course) => (
            <Link key={course.slug} href={`/courses/${course.urlSlug || course.slug}`} className="card course-card">
              <div className="course-visual" style={{ background: TEINTES[course.couleur] || TEINTES.pin }}>
                <span aria-hidden="true" className="course-visual__icon">
                  <svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round">
                    <path d="M10 2v7.527a2 2 0 0 1-.211.896L4.72 20.55a1 1 0 0 0 .9 1.45h12.76a1 1 0 0 0 .9-1.45l-5.069-10.127A2 2 0 0 1 14 9.527V2" />
                    <path d="M8.5 2h7" />
                    <path d="M7 16h10" />
                  </svg>
                </span>
                <small>{course.pole.replace(/^قطب [۰-۹0-9]+ — /, "")}</small>
              </div>
              <div className="card-body">
                <div className="course-badges">
                  <span className="badge">{course.niveau}</span>
                  <span className="badge badge--line">{nombre(course.seances)} بخش · {nombre(course.dureeHeures)} ساعت</span>
                </div>
                <h2 className="card-title">{course.titre}</h2>
                <p className="card-sub">{course.sousTitre}</p>
                <p className="card-text">{resumeComplet(course.resume, course.description)}</p>
                <div className="course-price-row">
                  <span className="price">{toman(course.prix)}</span>
                  <span className="btn btn--ghost btn--sm">مشاهده جزئیات ←</span>
                </div>
              </div>
            </Link>
          ))}
        </div>
      ) : (
        <div className="course-empty">
          <strong>دوره‌ای با این فیلتر پیدا نشد.</strong>
          <p>عبارت جست‌وجو یا فیلترهای انتخابی را تغییر دهید.</p>
        </div>
      )}

      <style jsx>{`
        .course-filters { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 22px 24px; margin-block-end: 26px; box-shadow: var(--shadow); }
        .course-search span, .course-filter-block > strong { display: block; font-size: .79rem; font-weight: 700; color: var(--text-muted); margin-block-end: 9px; }
        .course-search input { width: 100%; border: 1px solid var(--border-strong); border-radius: var(--radius-s); padding: 13px 16px; font: inherit; color: var(--text); background: var(--bg-raised); min-height: 48px; transition: border-color .15s var(--ease-standard), box-shadow .15s var(--ease-standard); }
        .course-search input:hover { border-color: var(--forest-300); }
        .course-search input:focus { outline: none; border-color: var(--primary); box-shadow: 0 0 0 3px rgba(42,107,87,.16); }
        .course-filter-block { margin-top: 18px; }
        .course-chips { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 4px; scrollbar-width: thin; }
        .course-chips button, .course-results button { white-space: nowrap; border: 1px solid var(--border-strong); background: var(--surface); color: var(--text); border-radius: var(--radius-xs); min-height: 40px; padding: 8px 14px; font: 700 .79rem var(--sans); cursor: pointer; transition: background .15s var(--ease-standard), color .15s, border-color .15s, transform .12s var(--ease-out-cubic); }
        .course-chips button:hover { background: var(--forest-50); border-color: var(--forest-300); }
        .course-chips button:active { transform: scale(.96); }
        .course-chips button.is-active { background: var(--forest-900); border-color: var(--forest-900); color: #f2efe4; }
        .course-levels .course-chips { flex-wrap: wrap; }
        .course-results { display: flex; justify-content: space-between; align-items: center; margin: 0 0 18px; color: var(--text-muted); }
        .course-results p { margin: 0; }
        .course-results button { color: var(--link); background: transparent; border-color: transparent; }
        .course-results button:hover { border-color: transparent; background: var(--forest-50); color: var(--link-hover); }
        .course-card { text-decoration: none; color: inherit; }
        .course-visual { height: 152px; display: grid; place-items: center; align-content: center; gap: 8px; padding: 16px; text-align: center; position: relative; overflow: hidden; }
        .course-visual::after { content: ""; position: absolute; inset: 0; background-image: var(--grain); opacity: .05; pointer-events: none; }
        .course-visual__icon { color: var(--forest-700); opacity: .9; display: grid; place-items: center; }
        .course-visual small { color: var(--forest-700); font-weight: 800; position: relative; }
        .course-badges { display: flex; gap: 8px; margin-block-end: 12px; flex-wrap: wrap; }
        .course-price-row { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-top: auto; }
        .course-price-row .btn { pointer-events: none; }
        .course-empty { padding: 50px 22px; border: 1px dashed var(--border-strong); border-radius: var(--radius); text-align: center; background: var(--surface); }
        .course-empty p { margin: 8px 0 0; color: var(--text-muted); }
        @media (max-width: 520px) { .course-price-row { align-items: stretch; flex-direction: column; } .course-price-row .btn { width: 100%; } }
      `}</style>
    </>
  );
}
