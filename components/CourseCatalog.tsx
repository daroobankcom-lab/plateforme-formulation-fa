"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import Icon from "@/components/Icon";
import type { Cours } from "@/lib/catalog";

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
              <button key={item} type="button" aria-pressed={pole === item} className={pole === item ? "is-active" : ""} onClick={() => setPole(item)}>
                {item === "همه" ? `همه حوزه‌ها (${nombre(courses.length)})` : item}
              </button>
            ))}
          </div>
        </div>

        <div className="course-filter-block course-levels">
          <strong>سطح</strong>
          <div className="course-chips">
            {NIVEAUX.map((item) => (
              <button key={item} type="button" aria-pressed={niveau === item} className={niveau === item ? "is-active" : ""} onClick={() => setNiveau(item)}>
                {item}
              </button>
            ))}
          </div>
        </div>
      </div>

      <div className="course-results" role="status" aria-live="polite">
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
              <div className={`course-visual course-visual--${course.couleur}`}>
                <span className="course-visual__index">ویدیویی / {course.niveau}</span>
                <Icon name="flask" size={44} />
                <small className="course-visual__label">{course.pole.replace(/^قطب [۰-۹0-9]+ — /, "")}</small>
              </div>
              <div className="card-body">
                <div className="course-badges">
                  <span className="badge">{course.niveau}</span>
                  <span className="badge badge--line">{nombre(course.seances)} بخش · {nombre(course.dureeHeures)} ساعت</span>
                </div>
                <h2 className="card-title">{course.titre}</h2>
                <p className="card-sub">{course.sousTitre}</p>
                <p className="card-text">{course.resume}</p>
                <div className="course-price-row">
                  <span className="price">{toman(course.prix)}</span>
                  <span className="card-end__arrow" aria-hidden="true">↗</span>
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


    </>
  );
}
