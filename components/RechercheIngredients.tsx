"use client";

/* کاوشگر بصری دایرة‌المعارف مواد اولیه (بازطراحی ۱۴۰۵/۰۸).
 *
 * تمام داده‌ها از سرور به‌صورت خلاصۀ از پیش‌فیلترشده پاس داده می‌شود
 * (فقط فیلدهای عمومی — بدون متن کامل بخش‌ها) و فیلتر در مرورگر
 * انجام می‌شود : نام INCI، شمارۀ CAS، نام فارسی/مترادف‌ها و نقش‌ها،
 * هر دو با حروف بزرگ/کوچک و فارسی/لاتین.
 *
 * چیدمان جدید : کارت‌های تصویری دسته‌ها (فیلتر با یک کلیک) + نوار
 * جست‌وجوی بزرگ + تراشۀ دسته + کارت‌های نتیجۀ تصویری و نمایش تدریجی.
 */

import { useMemo, useState } from "react";
import Link from "next/link";
import Icon from "@/components/Icon";

export type IngredientResume = {
  slug: string;
  titre: string;
  inci: string;
  cas: string;
  resume: string;
  fonctions: string[];
  categories: string[];
  champRecherche: string; // همهٔ فیلدهای قابل‌جست‌وجو، از پیش چسبیده (کوچک‌شده)
};

export type CategorieVisuelle = {
  slug: string;
  titre: string;
  titreEn?: string;
  description: string;
  image: string | null; // مسیر تصویر ثابت؛ null → کاشی جایگزین
  nombre: number; // شمار مواد منتشرشدۀ این دسته
};

const AFFICHAGE_INITIAL = 24;
const PAS_AFFICHAGE = 24;

const fa = (n: number) => n.toLocaleString("fa-IR");

export default function RechercheIngredients({
  ingredients,
  categorieInitiale,
  categories,
}: {
  ingredients: IngredientResume[];
  categorieInitiale?: string;
  categories: CategorieVisuelle[];
}) {
  const [q, setQ] = useState("");
  const [categorie, setCategorie] = useState(categorieInitiale ?? "");
  const [limite, setLimite] = useState(AFFICHAGE_INITIAL);

  const resultats = useMemo(() => {
    const terme = q.trim().toLowerCase();
    return ingredients.filter((i) => {
      if (categorie && !i.categories.includes(categorie)) return false;
      if (!terme) return true;
      return i.champRecherche.includes(terme);
    });
  }, [ingredients, q, categorie]);

  const visibles = resultats.slice(0, limite);

  /** تصویر مرتبط با هر نتیجه : تصویر دستۀ منتخب (یا نخستین دستۀ ماده). */
  const imageDe = (cats: string[]): { src: string | null; alt: string } => {
    const slug =
      (categorie && cats.includes(categorie) ? categorie : undefined) ??
      cats.find((c) => categories.some((v) => v.slug === c)) ??
      cats[0];
    const cat = categories.find((c) => c.slug === slug);
    return { src: cat?.image ?? null, alt: cat ? `دستهٔ ${cat.titre}` : "" };
  };

  const choisirCategorie = (slug: string) => {
    setCategorie((prec) => (prec === slug ? "" : slug));
    setLimite(AFFICHAGE_INITIAL);
    defilerVers("kgb-resultats");
  };

  const reinitialiser = () => {
    setQ("");
    setCategorie("");
    setLimite(AFFICHAGE_INITIAL);
  };

  return (
    <div>
      {/* ---------------- کارت‌های تصویری دسته‌ها (فیلتر یک‌کلیکی) ---------------- */}
      <div className="grid grid--3">
        {categories.map((c) => (
          <button
            key={c.slug}
            type="button"
            onClick={() => choisirCategorie(c.slug)}
            className={`kgb-cat card kgb-tile${categorie === c.slug ? " kgb-cat--actif" : ""}`}
            aria-pressed={categorie === c.slug}
          >
            <span className="kgb-cat__media">
              {c.image ? (
                <img src={c.image} alt="" aria-hidden="true" loading="lazy" decoding="async" width={720} height={400} />
              ) : (
                <span className="kgb-ph" aria-hidden="true">
                  <Icon name="flask" size={34} />
                </span>
              )}
              <span className="kgb-cat__count">{c.nombre > 0 ? `${fa(c.nombre)} ماده` : "به‌زودی"}</span>
            </span>
            <span className="kgb-cat__body">
              <span className="kgb-cat__title">{c.titre}</span>
              {c.titreEn ? <span className="kgb-cat__en" dir="ltr">{c.titreEn}</span> : null}
              <span className="kgb-cat__desc">{c.description}</span>
              <span className="kgb-cat__foot">
                <span className="badge badge--line">
                  {categorie === c.slug ? "در حال نمایش" : c.nombre > 0 ? "مشاهدهٔ مواد دسته" : "در حال توسعه"}
                </span>
                <span className="kgb-cat__arrow" aria-hidden="true">←</span>
              </span>
            </span>
          </button>
        ))}
      </div>

      {/* ------------------------- نوار جست‌وجوی بزرگ ------------------------- */}
      <div className="kgb-find card" id="kgb-resultats">
        <div className="kgb-find__field">
          <span className="kgb-find__icon" aria-hidden="true">
            <Icon name="search" size={20} />
          </span>
          <input
            value={q}
            onChange={(e) => {
              setQ(e.target.value);
              setLimite(AFFICHAGE_INITIAL);
            }}
            placeholder="جست‌وجو : نام فارسی، INCI، شمارۀ CAS یا نقش — مثلاً Avobenzone یا 122-99-6 یا گلیسیرین"
            dir="auto"
            type="search"
            aria-label="جست‌وجوی مواد اولیه (نام فارسی، INCI، CAS، مترادف یا نقش)"
          />
          {q ? (
            <button type="button" className="kgb-find__clear" onClick={() => setQ("")} aria-label="پاک‌کردن عبارت جست‌وجو">
              <Icon name="close" size={16} />
            </button>
          ) : null}
        </div>
      </div>

      {/* --------------------------- تراشه‌های دسته --------------------------- */}
      <div className="kgb-chips" role="group" aria-label="فیلتر سریع دستهٔ مواد اولیه">
        <button
          type="button"
          className={`kgb-chip${categorie === "" ? " is-actif" : ""}`}
          onClick={() => {
            setCategorie("");
            setLimite(AFFICHAGE_INITIAL);
          }}
          aria-pressed={categorie === ""}
        >
          همهٔ دسته‌ها <span className="kgb-chip__n">{fa(ingredients.length)}</span>
        </button>
        {categories.map((c) => (
          <button
            key={c.slug}
            type="button"
            className={`kgb-chip${categorie === c.slug ? " is-actif" : ""}`}
            onClick={() => choisirCategorie(c.slug)}
            aria-pressed={categorie === c.slug}
          >
            {c.titre} <span className="kgb-chip__n">{fa(c.nombre)}</span>
          </button>
        ))}
      </div>

      {/* ------------------------------ شمار نتایج ------------------------------ */}
      <div className="kgb-resultmeta">
        <p className="muted" style={{ margin: 0, fontSize: "0.88rem" }}>
          {fa(resultats.length)} مادۀ مطابق
          {resultats.length > visibles.length ? (
            <span className="muted"> — {fa(visibles.length)} مورد نمایش داده می‌شود</span>
          ) : null}
        </p>
        {q || categorie ? (
          <button type="button" className="kgb-reset" onClick={reinitialiser}>
            <Icon name="close" size={14} /> پاک‌کردن فیلترها
          </button>
        ) : null}
      </div>

      {/* -------------------------------- نتایج -------------------------------- */}
      {resultats.length === 0 ? (
        <div className="card kgb-vide">
          <div className="center">
            <span className="kgb-vide__icon" aria-hidden="true">
              <Icon name="search" size={30} />
            </span>
            <p className="muted" style={{ margin: "10px 0 0" }}>
              ماده‌ای با این عبارت یافت نشد. نام INCI یا شمارۀ CAS را امتحان کنید؛ مادۀ موردنظر
              شاید هنوز در صف انتشار است.
            </p>
            <button type="button" className="kgb-reset" style={{ margin: "14px auto 0" }} onClick={reinitialiser}>
              پاک‌کردن جست‌وجو
            </button>
          </div>
        </div>
      ) : (
        <>
          <div className="grid grid--3 kgb-cards">
            {visibles.map((i) => {
              const { src, alt } = imageDe(i.categories);
              return (
                <Link key={i.slug} href={`/knowledge-base/ingredients/${i.slug}`} className="kgb-card card kgb-tile">
                  <span className="kgb-card__media">
                    {src ? (
                      <img src={src} alt={alt} loading="lazy" decoding="async" width={720} height={400} />
                    ) : (
                      <span className="kgb-ph" aria-hidden="true">
                        <Icon name="flask" size={24} />
                      </span>
                    )}
                  </span>
                  <span className="kgb-card__body">
                    <span className="kgb-card__title">{i.titre}</span>
                    <span className="kgb-card__inci" dir="ltr">{i.inci}</span>
                    <span className="kgb-card__cas" dir="ltr">CAS {i.cas}</span>
                    <span className="kgb-card__txt">{i.resume}</span>
                    {i.fonctions.length > 0 ? (
                      <span className="kgb-card__tags">
                        {i.fonctions.slice(0, 2).map((f) => (
                          <span key={f} className="badge badge--line">{f}</span>
                        ))}
                      </span>
                    ) : null}
                  </span>
                </Link>
              );
            })}
          </div>
          {resultats.length > visibles.length ? (
            <div className="center" style={{ marginTop: 26 }}>
              <button
                type="button"
                className="btn btn--primary"
                onClick={() => setLimite((l) => l + PAS_AFFICHAGE)}
              >
                نمایش موارد بیشتر ({fa(resultats.length - visibles.length)} باقی‌مانده)
              </button>
            </div>
          ) : null}
        </>
      )}
    </div>
  );
}

/** اسکرول نرم به نتایج (با احترام به prefers-reduced-motion). */
function defilerVers(id: string) {
  if (typeof document === "undefined") return;
  const el = document.getElementById(id);
  if (!el) return;
  const doux = typeof window.matchMedia === "function" && !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  el.scrollIntoView({ behavior: doux ? "smooth" : "auto", block: "start" });
}
