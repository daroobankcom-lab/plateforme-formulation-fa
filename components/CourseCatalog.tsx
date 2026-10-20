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
            <Link key={course.slug} href={`/courses/${course.slug}`} className="card course-card">
              <div className="course-visual" style={{ background: TEINTES[course.couleur] || TEINTES.pin }}>
                <span aria-hidden="true">⚗️</span>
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
        .course-filters { background: var(--white); border: 1px solid var(--line); border-radius: 16px; padding: 22px; margin-bottom: 24px; box-shadow: var(--shadow); }
        .course-search span, .course-filter-block > strong { display: block; font-size: .78rem; color: var(--mut); margin-bottom: 8px; }
        .course-search input { width: 100%; border: 1px solid var(--line); border-radius: 11px; padding: 13px 15px; font: inherit; color: var(--ink); background: var(--paper); }
        .course-search input:focus { outline: 3px solid rgba(30,92,79,.13); border-color: var(--pine); }
        .course-filter-block { margin-top: 18px; }
        .course-chips { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 4px; scrollbar-width: thin; }
        .course-chips button, .course-results button { white-space: nowrap; border: 1px solid var(--line); background: var(--paper); color: var(--ink); border-radius: 999px; padding: 7px 13px; font: 700 .78rem var(--sans); cursor: pointer; }
        .course-chips button.is-active { background: var(--pine); border-color: var(--pine); color: white; }
        .course-levels .course-chips { flex-wrap: wrap; }
        .course-results { display: flex; justify-content: space-between; align-items: center; margin: 0 0 18px; color: var(--mut); }
        .course-results p { margin: 0; }
        .course-results button { color: var(--pine); background: transparent; }
        .course-card { text-decoration: none; color: inherit; }
        .course-visual { height: 160px; display: grid; place-items: center; align-content: center; gap: 8px; padding: 16px; text-align: center; }
        .course-visual span { font-size: 2.5rem; }
        .course-visual small { color: var(--pine-d); font-weight: 800; }
        .course-badges { display: flex; gap: 8px; margin-bottom: 12px; flex-wrap: wrap; }
        .course-price-row { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-top: auto; }
        .course-price-row .btn { pointer-events: none; }
        .course-empty { padding: 50px 22px; border: 1px dashed var(--line); border-radius: 14px; text-align: center; background: var(--white); }
        .course-empty p { margin: 8px 0 0; color: var(--mut); }
        @media (max-width: 520px) { .course-price-row { align-items: stretch; flex-direction: column; } .course-price-row .btn { width: 100%; } }
      `}</style>
    </>
  );
}
