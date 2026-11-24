// lib/encyclopedie.ts — دانشنامهٔ تخصصی زیبولوژی : فرمولاسیون + مواد اولیه
//
// معماری (۱۴۰۵/۰۹) :
//  • منبع حقیقت محتوا : data/encyclopedie/*.json در Git — همان الگوی
//    کتاب‌ها/دوره‌ها/مقالات سایت. صفحات مستقیماً از همین فایل‌ها رندر
//    می‌شوند (مستقل از DB؛ build بدون DATABASE_URL سالم می‌ماند).
//  • PostgreSQL (جدول‌های kgb_*) : ایندکس/پیوندها/آمار — با اسکریپت
//    idempotent «scripts/charger-encyclopedie.mjs» پر می‌شود؛ پنل مدیریت
//    و آمار دانلودها از همین‌جا می‌خوانند و برای مقیاس آینده (جست‌وجوی
//    متن کامل هزاران ماده) آماده است.
//  • امنیت دانلود PDF : همان دروازهٔ OTP موجود (کوکی otp_dl از
//    /api/otp/verify با but=download) + مسیر /api/knowledge/download.
//
// قواعد محتوایی (طبق دستور پروژه) :
//  • امتیاز EWG فقط با ذکر منبع و تاریخ آخرین بررسی نمایش داده می‌شود؛
//    برای مواد بدون امتیاز معتبر، هیچ امتیازی ساخته نمی‌شود.
//  • نتیجهٔ CIR عیناً با وضعیت گزارش (بررسی‌شده/بررسی‌نشده) و لینک مرجع
//    درج می‌شود؛ تفسیر شخصی با نتیجهٔ CIR مخلوط نمی‌شود.
//  • دوره‌های مرتبط فقط از data/courses.json واقعی اعتبارسنجی می‌شوند.

import fs from "node:fs";
import path from "node:path";
import { query } from "./db";

/* --------------------------------- انواع --------------------------------- */

export type SectionKgb = {
  id: string;
  titre: string;
  /** پاراگراف‌های این بخش — محتوای علمی اصلی. */
  paragraphes: string[];
};

export type ReferenceKgb = {
  source: string;
  titre: string;
  url?: string;
  annee?: number;
};

export type RevisionKgb = {
  publieLe: string;
  derniereRevision: string;
  /** brouillon | revu — وضعیت بازبینی علمی، نمایش‌داده‌شده در صفحه. */
  statut: "brouillon" | "revu";
  version: number;
};

export type IngredientDeFormulation = {
  /** نام نمایشی؛ slug اگر صفحهٔ دانشنامه دارد → لینک می‌شود. */
  nom: string;
  slug?: string;
  pourcentage: string;
  phase: string;
  role: string;
};

export type FormulationKgb = {
  slug: string;
  categorie: string;
  sousCategorie: string;
  titre: string;
  sousTitre: string;
  resume: string;
  sections: SectionKgb[];
  phases: { nom: string; note: string; ingredients: IngredientDeFormulation[] }[];
  procedure: { etape: number; titre: string; description: string }[];
  controles: string[];
  coursLies: string[];
  references: ReferenceKgb[];
  revision: RevisionKgb;
  seo: { title: string; description: string };
  publie: boolean;
};

export type IngredientKgb = {
  slug: string;
  inci: string;
  cas: string;
  ec?: string;
  nomSystematique?: string;
  formule?: string;
  poidsMolaire?: string;
  synonymes: string[];
  fonctions: string[];
  /** چند دسته‌بندی — یک ماده می‌تواند هم‌زمان در چند دسته باشد. */
  categories: string[];
  proprietes?: Record<string, string>;
  sections: SectionKgb[];
  concerns?: string[];
  cir: { statut: "revu" | "بررسی‌نشده"; conclusion?: string; url?: string; date?: string };
  ewg: { score?: string; url?: string; derniereVerification?: string };
  reglementation?: Record<string, string>;
  compatibilite?: string[];
  formulationsLies: string[];
  coursLies: string[];
  references: ReferenceKgb[];
  revision: RevisionKgb;
  seo: { title: string; description: string };
  publie: boolean;
};

export type CategorieFormulationKgb = {
  slug: string;
  titre: string;
  titreEn: string;
  description: string;
  sousCategories: { slug: string; titre: string; description: string }[];
};

export type CategorieIngredientKgb = {
  slug: string;
  titre: string;
  titreEn: string;
  description: string;
};

/* ------------------------------- خواندن منبع ------------------------------- */

const RACINE = path.join(process.cwd(), "data", "encyclopedie");

/* مسیرهای عمومی دانشنامۀ تخصصی — تنها مرجع ساخت نشانی صفحات. */
export const BASE_DANESHNAMEH = "/knowledge-base";
export const BASE_FORMULATIONS_KGB = `${BASE_DANESHNAMEH}/formulations`;
export const BASE_INGREDIENTS_KGB = `${BASE_DANESHNAMEH}/ingredients`;

export function urlCategorieFormulation(categorie: string): string {
  return `${BASE_FORMULATIONS_KGB}/${categorie}`;
}

export function urlFormulation(categorie: string, slug: string): string {
  return `${BASE_FORMULATIONS_KGB}/${categorie}/${slug}`;
}

export function urlIngredient(slug: string): string {
  return `${BASE_INGREDIENTS_KGB}/${slug}`;
}

function lireJsonKgb<T>(nom: string, defaut: T): T {
  try {
    const brut = fs.readFileSync(path.join(RACINE, nom), "utf8").replace(/^\uFEFF/, "").trim();
    return brut ? (JSON.parse(brut) as T) : defaut;
  } catch {
    return defaut;
  }
}

/** دسته‌بندی‌های فرمولاسیون (ساختار درختی: دسته ← زیرمجموعه). */
export function lireCategoriesFormulations(): CategorieFormulationKgb[] {
  return lireJsonKgb<CategorieFormulationKgb[]>("categories-formulations.json", []);
}

/** دسته‌بندی‌های مواد اولیه (یک ماده می‌تواند چندتایی باشد). */
export function lireCategoriesIngredients(): CategorieIngredientKgb[] {
  return lireJsonKgb<CategorieIngredientKgb[]>("categories-ingredients.json", []);
}

export function lireFormulations(): FormulationKgb[] {
  return lireJsonKgb<FormulationKgb[]>("formulations.json", []).filter((f) => f && typeof f.slug === "string");
}

export function lireIngredients(): IngredientKgb[] {
  return lireJsonKgb<IngredientKgb[]>("ingredients.json", []).filter((i) => i && typeof i.slug === "string");
}

export function trouverFormulation(categorie: string, slug: string): FormulationKgb | null {
  return (
    lireFormulations().find((f) => f.slug === slug && f.categorie === categorie && f.publie) || null
  );
}

export function trouverIngredient(slug: string): IngredientKgb | null {
  return lireIngredients().find((i) => i.slug === slug && i.publie) || null;
}

/** فرمولاسیون‌های منتشرشدهٔ یک دسته. */
export function formulationsParCategorie(categorie: string): FormulationKgb[] {
  return lireFormulations().filter((f) => f.categorie === categorie && f.publie);
}

/* ----------------------- دوره‌های مرتبط (فقط واقعی‌ها) ----------------------- */

/** فیلتر slugs دوره‌ها بر اساس کاتالوگ واقعی — هیچ دوره‌ای ساخته نمی‌شود. */
export function validerCoursLies(slugs: string[]): string[] {
  let catalogue: { slug?: string }[] = [];
  try {
    const brut = fs.readFileSync(path.join(process.cwd(), "data", "courses.json"), "utf8");
    const c = JSON.parse(brut);
    catalogue = Array.isArray(c) ? c : ((c.courses ?? Object.values(c)[0]) as { slug?: string }[]);
  } catch {
    return [];
  }
  const valides = new Set(catalogue.map((x) => x.slug).filter(Boolean) as string[]);
  return slugs.filter((s) => valides.has(s));
}

export type CoursResume = { slug: string; titre: string; resume: string };

/** خلاصهٔ دوره‌های واقعی برای کارت‌های «دوره‌های مرتبط». */
export function coursResumes(slugs: string[]): CoursResume[] {
  let catalogue: Record<string, unknown>[] = [];
  try {
    const brut = fs.readFileSync(path.join(process.cwd(), "data", "courses.json"), "utf8");
    const c = JSON.parse(brut);
    catalogue = (Array.isArray(c) ? c : ((c.courses ?? Object.values(c)[0]) as Record<string, unknown>[])) as Record<string, unknown>[];
  } catch {
    return [];
  }
  const parSlug = new Map<string, Record<string, unknown>>();
  for (const x of catalogue) if (typeof x.slug === "string") parSlug.set(x.slug, x);
  return slugs
    .map((s) => parSlug.get(s))
    .filter((x): x is Record<string, unknown> => Boolean(x))
    .map((x) => ({
      slug: String(x.slug),
      titre: String(x.titre ?? x.title ?? x.slug),
      resume: String(x.description ?? x.resume ?? ""),
    }));
}

/* ----------------------------- جست‌وجوی مواد ----------------------------- */

/**
 * جست‌وجوی مواد اولیه بر اساس نام INCI، شمارهٔ CAS، نام فارسی،
 * مترادف‌ها (synonyms) و نام slug — با فیلتر دسته‌بندی اختیاری.
 * فارسی و انگلیسی هر دو کار می‌کنند (مقایسهٔ بدون حساسیت به بزرگی).
 */
export function rechercherIngredients(q: string, categorie?: string): IngredientKgb[] {
  const tous = lireIngredients().filter((i) => i.publie);
  const liste = categorie ? tous.filter((i) => i.categories.includes(categorie)) : tous;
  const terme = q.trim().toLowerCase();
  if (!terme) return liste;
  return liste.filter((i) => {
    const champs = [
      i.slug,
      i.inci,
      i.cas,
      i.nomSystematique ?? "",
      ...(i.synonymes ?? []),
      ...(i.fonctions ?? []),
    ];
    return champs.some((c) => String(c).toLowerCase().includes(terme));
  });
}

/* --------------------------- بارگذاری در PostgreSQL --------------------------- */

type LigneKgb = Record<string, unknown>;

/** idempotent — اجرای مجدد هیچ داده‌ای را تکراری/حذف نمی‌کند. */
export async function chargerEncyclopedieEnPg(): Promise<{
  categories: number;
  formulations: number;
  ingredients: number;
  liens: number;
  references: number;
}> {
  const cats = lireCategoriesFormulations();
  const formulations = lireFormulations();
  const ingredients = lireIngredients();
  const slugsFormulations = new Set(formulations.map((f) => f.slug));
  const slugsIngredients = new Set(ingredients.map((i) => i.slug));

  let categories = 0;
  for (const c of cats) {
    await query(
      "INSERT INTO kgb_categories (slug, parent, titre, doc) VALUES ($1, NULL, $2, $3) " +
        "ON CONFLICT (slug) DO UPDATE SET titre = $2, doc = $3",
      [c.slug, c.titre, c as unknown as LigneKgb],
    );
    categories++;
    for (const sc of c.sousCategories ?? []) {
      await query(
        "INSERT INTO kgb_categories (slug, parent, titre, doc) VALUES ($1, $2, $3, $4) " +
          "ON CONFLICT (slug) DO UPDATE SET titre = $3, doc = $4",
        [`${c.slug}/${sc.slug}`, c.slug, sc.titre, sc as unknown as LigneKgb],
      );
      categories++;
    }
  }

  let liens = 0;
  let refs = 0;
  for (const f of formulations) {
    const modifie = Date.parse(f.revision?.derniereRevision ?? "") || Date.now();
    await query(
      "INSERT INTO kgb_formulations (slug, categorie, publie, modifie_le, doc) VALUES ($1, $2, $3, $4, $5) " +
        "ON CONFLICT (slug) DO UPDATE SET categorie = $2, publie = $3, modifie_le = $4, doc = $5",
      [f.slug, f.categorie, Boolean(f.publie), Number.isFinite(modifie) ? modifie : Date.now(), f as unknown as LigneKgb],
    );
    for (const phase of f.phases ?? []) {
      for (const ing of phase.ingredients ?? []) {
        if (!ing.slug || !slugsIngredients.has(ing.slug)) continue;
        await query(
          "INSERT INTO kgb_formulation_ingredients (formulation, ingredient, pourcentage, phase, role) VALUES ($1, $2, $3, $4, $5) " +
            "ON CONFLICT (formulation, ingredient) DO UPDATE SET pourcentage = $3, phase = $4, role = $5",
          [f.slug, ing.slug, String(ing.pourcentage ?? ""), String(phase.nom ?? ""), String(ing.role ?? "")],
        );
        liens++;
      }
    }
    for (const [idx, r] of (f.references ?? []).entries()) {
      await query(
        "INSERT INTO kgb_references (id, entite, source, titre, url, annee, ordre) VALUES ($1, $2, $3, $4, $5, $6, $7) " +
          "ON CONFLICT (id) DO UPDATE SET source = $3, titre = $4, url = $5, annee = $6, ordre = $7",
        [`f:${f.slug}:${idx}`, `formulation:${f.slug}`, r.source, r.titre, r.url ?? null, r.annee ?? null, idx],
      );
      refs++;
    }
  }

  for (const ing of ingredients) {
    const modifie = Date.parse(ing.revision?.derniereRevision ?? "") || Date.now();
    await query(
      "INSERT INTO kgb_ingredients (slug, inci, cas, publie, modifie_le, doc) VALUES ($1, $2, $3, $4, $5, $6) " +
        "ON CONFLICT (slug) DO UPDATE SET inci = $2, cas = $3, publie = $4, modifie_le = $5, doc = $6",
      [ing.slug, ing.inci ?? null, ing.cas ?? null, Boolean(ing.publie), Number.isFinite(modifie) ? modifie : Date.now(), ing as unknown as LigneKgb],
    );
    for (const [idx, r] of (ing.references ?? []).entries()) {
      await query(
        "INSERT INTO kgb_references (id, entite, source, titre, url, annee, ordre) VALUES ($1, $2, $3, $4, $5, $6, $7) " +
          "ON CONFLICT (id) DO UPDATE SET source = $3, titre = $4, url = $5, annee = $6, ordre = $7",
        [`i:${ing.slug}:${idx}`, `ingredient:${ing.slug}`, r.source, r.titre, r.url ?? null, r.annee ?? null, idx],
      );
      refs++;
    }
  }

  /* فقط پیوندهای معتبر باقی می‌مانند (اصلاح محتوا = اصلاح پیوند). */
  const tousLiens = await query<{ formulation: string }>("SELECT DISTINCT formulation FROM kgb_formulation_ingredients");
  for (const { formulation } of tousLiens) {
    if (!slugsFormulations.has(formulation)) {
      await query("DELETE FROM kgb_formulation_ingredients WHERE formulation = $1", [formulation]);
    }
  }

  return { categories, formulations: formulations.length, ingredients: ingredients.length, liens, references: refs };
}

/* ------------------------------ آمار دانلودها ------------------------------ */

/** ثبت یک دانلود موفق (پشت دروازهٔ OTP) — آمار پنل مدیریت. */
export async function enregistrerTelechargementKgb(
  type: "formulation" | "ingredient",
  slug: string,
  telephone: string,
): Promise<void> {
  await query(
    "INSERT INTO kgb_telechargements (id, type, slug, telephone, instant) VALUES ($1, $2, $3, $4, $5)",
    ["dl_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8), type, slug, telephone, Date.now()],
  );
}

export type StatistiquesKgb = {
  total: number;
  parType: { formulation: number; ingredient: number };
  top: { slug: string; type: string; total: number }[];
};

export async function statistiquesKgb(): Promise<StatistiquesKgb> {
  const total = await query<{ n: string }>("SELECT count(*)::text AS n FROM kgb_telechargements");
  const parType = await query<{ type: string; n: string }>(
    "SELECT type, count(*)::text AS n FROM kgb_telechargements GROUP BY type",
  );
  const top = await query<{ slug: string; type: string; total: string }>(
    "SELECT slug, type, count(*)::text AS total FROM kgb_telechargements GROUP BY slug, type ORDER BY count(*) DESC LIMIT 10",
  );
  const f = Number(parType.find((r) => r.type === "formulation")?.n ?? 0);
  const i = Number(parType.find((r) => r.type === "ingredient")?.n ?? 0);
  return {
    total: Number(total[0]?.n ?? 0),
    parType: { formulation: f, ingredient: i },
    top: top.map((t) => ({ slug: t.slug, type: t.type, total: Number(t.total) })),
  };
}

/* ------------------------- گزارش پنل مدیریت ------------------------- */

export type TelechargementKgb = {
  id: string;
  type: string;
  slug: string;
  telephone: string;
  instant: number;
};

/** فهرست دانلودهای اخیر (صفحۀ گزارش پنل مدیریت). */
export async function lireTelechargementsKgb(limit = 50): Promise<TelechargementKgb[]> {
  const lignes = await query<{ id: string; type: string; slug: string; telephone: string; instant: string }>(
    "SELECT id, type, slug, telephone, instant::text AS instant FROM kgb_telechargements " +
      "ORDER BY instant DESC LIMIT $1",
    [limit],
  );
  return lignes.map((l) => ({
    id: l.id,
    type: l.type,
    slug: l.slug,
    telephone: l.telephone,
    instant: Number(l.instant),
  }));
}

export type InventaireKgb = {
  categories: number;
  formulations: number;
  ingredients: number;
  liens: number;
};

/** شمارش ردیف‌های kgb_* برای مقایسهٔ «هم‌گامی دیتابیس با منبع JSON» در پنل. */
export async function inventaireKgb(): Promise<InventaireKgb> {
  const [cats, form, ings, liens] = await Promise.all([
    query<{ n: string }>("SELECT count(*)::text AS n FROM kgb_categories"),
    query<{ n: string }>("SELECT count(*)::text AS n FROM kgb_formulations"),
    query<{ n: string }>("SELECT count(*)::text AS n FROM kgb_ingredients"),
    query<{ n: string }>("SELECT count(*)::text AS n FROM kgb_formulation_ingredients"),
  ]);
  return {
    categories: Number(cats[0]?.n ?? 0),
    formulations: Number(form[0]?.n ?? 0),
    ingredients: Number(ings[0]?.n ?? 0),
    liens: Number(liens[0]?.n ?? 0),
  };
}
