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
import { query, avecTransaction } from "./db";
import { cheminFormation, FORMATIONS_EN_LIGNE } from "./formations-en-ligne";
import { ATELIERS } from "./ateliers";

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

/* تصاویر بصری دسته‌ها (بازطراحی ۱۴۰۵/۰۸) — فایل‌های ثابتِ
 * public/images/encyclopedie/ . وجود فایل در زمان رندر بررسی می‌شود
 * تا هیچ <img> شکسته‌ای منتشر نشود؛ برای دسته‌های هنوز بدون تصویر،
 * صفحات کاشی جایگزین (آیکون روی طیف رنگی) رندر می‌کنند و با گذاشتن
 * فایل تصویر، بدون تغییر کد به‌روز می‌شوند. */
const DOSSIER_IMAGES_KGB = path.join(process.cwd(), "public", "images", "encyclopedie");

function imageStatiqueKgb(nomFichier: string): string | null {
  try {
    return fs.existsSync(path.join(DOSSIER_IMAGES_KGB, nomFichier))
      ? `/images/encyclopedie/${nomFichier}`
      : null;
  } catch {
    return null;
  }
}

/** تصویر دستۀ مواد اولیه (ing-<slug>.jpg) — یا null اگر هنوز ساخته نشده. */
export function imageCategorieIngredient(slug: string): string | null {
  return imageStatiqueKgb(`ing-${slug}.jpg`);
}

/** تصویر دستۀ فرمولاسیون (form-<slug>.jpg) — یا null اگر هنوز ساخته نشده. */
export function imageCategorieFormulation(slug: string): string | null {
  return imageStatiqueKgb(`form-${slug}.jpg`);
}

/** تصویر پورتال‌های صفحۀ هاب دانشنامه (hero-ingredients / hero-formulations). */
export function imagePortailDaneshnameh(portail: "ingredients" | "formulations"): string | null {
  return imageStatiqueKgb(`hero-${portail}.jpg`);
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

export type TypeLiaison = "video" | "en-ligne" | "livre" | "presentiel";

/** کارت «دوره/کتاب مرتبط» — همیشه با مسیر واقعیِ موجود در سایت. */
export type LiaisonCours = {
  slug: string; // شناسهٔ عمومی همان کاتالوگ
  url: string; // مسیر واقعی صفحه — هرگز لینک 404 ساخته نمی‌شود
  titre: string;
  resume: string;
  type: TypeLiaison;
};

/** نام قبلی نوع — برای سازگاری. */
export type CoursResume = LiaisonCours;

/* کاتالوگ‌های واقعی سایت (هیچ آیتمی «ساخته» نمی‌شود، فقط رزولو می‌شود) :
 *  • ویدئویی : data/courses.json → /video-cosmetic-formulation-courses/[urlSlug]
 *  • آنلاین : lib/formations-en-ligne → /online-cosmetic-formulation-courses/[slug]
 *  • کتاب : data/books.json → /books/[urlSlug]
 *  دوره‌های حضوری صفحۀ واحد دارند و در courslies ارجاعی به آن‌ها نیست. */
type EntreeCatalogue = {
  slug?: string;
  urlSlug?: string;
  titre?: string;
  title?: string;
  sousTitre?: string;
  pole?: string;
  resume?: string;
  description?: string;
  matieres?: string[];
  applications?: string[];
  coursAssocies?: string[];
  publie?: boolean;
};

function lireCatalogueKgb(nomFichier: string): EntreeCatalogue[] {
  try {
    const brut = fs.readFileSync(path.join(process.cwd(), "data", nomFichier), "utf8");
    const c: unknown = JSON.parse(brut);
    const liste = Array.isArray(c)
      ? c
      : ((c as { courses?: unknown })?.courses ?? Object.values(c as Record<string, unknown>)[0]);
    return Array.isArray(liste) ? (liste as EntreeCatalogue[]) : [];
  } catch {
    return [];
  }
}

function couperResume(texte: unknown, max = 190): string {
  const t = String(texte ?? "")
    .trim()
    .replace(/\s+/g, " ");
  return t.length <= max ? t : `${t.slice(0, max - 1).trimEnd()}…`;
}

/** رزولوی شناسه‌های «دوره‌های مرتبط» به صفحات واقعی سایت :
 *  ویدئویی و آنلاین و کتاب — شناسهٔ بی‌مرجع حذف می‌شود (بدون لینک 404).
 *  باگ قبلی : اعتبارسنجی با کاتالوگ ویدئویی اما لینک با مسیر دوره‌های
 *  آنلاین ساخته می‌شد → همهٔ لینک‌ها 404 می‌شدند. */
export function coursResumes(slugs: string[]): LiaisonCours[] {
  const video = new Map<string, EntreeCatalogue>();
  for (const x of lireCatalogueKgb("courses.json")) {
    if (!x.slug || x.publie === false) continue;
    video.set(String(x.slug), x);
    if (x.urlSlug) video.set(String(x.urlSlug), x);
  }
  const livres = new Map<string, EntreeCatalogue>();
  for (const x of lireCatalogueKgb("books.json")) {
    if (!x.slug || x.publie === false) continue;
    livres.set(String(x.slug), x);
    if (x.urlSlug) livres.set(String(x.urlSlug), x);
  }

  const liaisons: LiaisonCours[] = [];
  const vus = new Set<string>();
  for (const s of slugs) {
    if (typeof s !== "string" || vus.has(s)) continue;
    vus.add(s);
    const v = video.get(s);
    if (v) {
      const publicSlug = String(v.urlSlug || v.slug);
      liaisons.push({
        slug: publicSlug,
        url: `/video-cosmetic-formulation-courses/${publicSlug}`,
        titre: String(v.titre ?? v.title ?? publicSlug),
        resume: couperResume(v.resume ?? v.description),
        type: "video",
      });
      continue;
    }
    const f = FORMATIONS_EN_LIGNE.find((x) => x.slug === s);
    if (f) {
      liaisons.push({
        slug: f.slug,
        url: cheminFormation(f.slug),
        titre: f.titre,
        resume: couperResume(f.resume),
        type: "en-ligne",
      });
      continue;
    }
    const l = livres.get(s);
    if (l) {
      const publicSlug = String(l.urlSlug || l.slug);
      liaisons.push({
        slug: publicSlug,
        url: `/books/${publicSlug}`,
        titre: String(l.titre ?? l.title ?? publicSlug),
        resume: couperResume(l.resume ?? l.description),
        type: "livre",
      });
    }
  }
  return liaisons;
}

/* ------------- مطابقت موضوعی : دوره‌ها و کتاب‌های مرتبط از همهٔ کاتالوگ‌ها -------------
 * علاوه بر courslies منتخب، هر صفحۀ دانشنامه با «موضوع» خودش در چهار کاتالوگ
 * واقعی سایت رزولو می‌شود : ویدئویی، آنلاین، کتاب، کارگاه حضوری. سیگنال‌ها :
 *   • واژه‌های موضوعی صفحه (عنوان، خلاصۀ، دسته، زیرمجموعه، مواد فازها/INCI)؛
 *   • پیوندهای ساختاری واقعی — کتاب‌هایی که coursAssocies مشترک با courslies
 *     دارند و دوره‌های آنلاینی که همان کتاب‌ها را ارجاع می‌دهند.
 * هیچ آیتمی «ساخته» نمی‌شود؛ فقط تطبیق واقعی، و آستانه‌ها تضمین می‌کنند
 * مورد نامرتبط نمایش داده نشود. */

const STOP_KGB = new Set([
  "و", "در", "به", "با", "از", "برای", "که", "تا", "بر", "یا", "هر", "این", "آن", "های", "هم", "نیز",
  "ای", "هایت", "است", "می", "شد", "شده", "شوند", "می‌شود", "خود", "آن‌ها",
  "فرمولاسیون", "فرمول", "فرموله", "محصولات", "محصول", "آرایشی", "بهداشتی", "مراقبت",
  "دوره", "آموزش", "حرفه", "کارگاه", "علمی", "فنی", "کامل", "مرجع", "ساخت", "طراحی",
  "تخصصی", "واقعی", "توسعه", "اصول", "مبانی", "کاربرد", "معرفی", "نسخه", "پایه", "مقدمه",
  "کننده", "کنندگان", "نقش", "سیستم", "سامانه", "کاربردی",
]);

/** واژه‌های موضوعی — نرمال‌سازی فارسی/لاتین + حذف واژه‌های عمومی. */
function jetonsKgb(texte: string): string[] {
  const t = String(texte ?? "")
    .toLowerCase()
    .replace(/[\u200c\u200e\u200f]/g, " ")
    .replace(/ي/g, "ی")
    .replace(/ك/g, "ک")
    .replace(/[^a-z0-9\u0600-\u06ff\s]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
  return t.split(" ").filter((m) => m.length >= 2 && !STOP_KGB.has(m));
}

type EntreeNotée = {
  slug: string; // اسلاگ عمومی همان کاتالوگ
  url: string; // مسیر واقعی صفحه
  titre: string;
  resume: string;
  type: TypeLiaison;
  titreSet: Set<string>;
  corpusSet: Set<string>;
  slugsCatalogue: string[]; // شناسه‌های داخلی + عمومی (برای پیوندهای ساختاری)
  associes: string[]; // coursAssocies (کتاب) یا livres (آنلاین)
};

let CACHE_NOTES: {
  video: EntreeNotée[];
  livres: EntreeNotée[];
  enLigne: EntreeNotée[];
  ateliers: EntreeNotée[];
} | null = null;

function entréesNotées() {
  if (CACHE_NOTES) return CACHE_NOTES;

  const video: EntreeNotée[] = lireCatalogueKgb("courses.json")
    .filter((x) => x.slug && x.publie !== false)
    .map((x) => {
      const publicSlug = String(x.urlSlug || x.slug);
      return {
        slug: publicSlug,
        url: `/video-cosmetic-formulation-courses/${publicSlug}`,
        titre: String(x.titre ?? publicSlug),
        resume: couperResume(x.resume ?? x.description),
        type: "video" as const,
        titreSet: new Set(jetonsKgb(String(x.titre ?? ""))),
        corpusSet: new Set(
          jetonsKgb(
            [x.sousTitre ?? "", x.pole ?? "", x.resume ?? "", x.description ?? "",
              ...(Array.isArray(x.matieres) ? x.matieres.map((m) => String(m)) : [])].join(" "),
          ),
        ),
        slugsCatalogue: [String(x.slug), publicSlug],
        associes: [],
      };
    });

  const livres: EntreeNotée[] = lireCatalogueKgb("books.json")
    .filter((x) => x.slug && x.publie !== false)
    .map((x) => {
      const publicSlug = String(x.urlSlug || x.slug);
      return {
        slug: publicSlug,
        url: `/books/${publicSlug}`,
        titre: String(x.titre ?? publicSlug),
        resume: couperResume(x.resume ?? x.description),
        type: "livre" as const,
        titreSet: new Set(jetonsKgb(String(x.titre ?? ""))),
        corpusSet: new Set(
          jetonsKgb(
            [x.sousTitre ?? "", x.resume ?? "", x.description ?? "",
              ...(Array.isArray(x.applications) ? x.applications.map((a) => String(a)) : [])].join(" "),
          ),
        ),
        slugsCatalogue: [String(x.slug), publicSlug],
        associes: (Array.isArray(x.coursAssocies) ? x.coursAssocies.map(String) : []),
      };
    });

  const enLigne: EntreeNotée[] = FORMATIONS_EN_LIGNE.map((f) => ({
    slug: f.slug,
    url: cheminFormation(f.slug),
    titre: f.titre,
    resume: couperResume(f.resume),
    type: "en-ligne" as const,
    titreSet: new Set(jetonsKgb(f.titre)),
    corpusSet: new Set(
      jetonsKgb(
        [f.sousTitre ?? "", f.resume ?? "", ...(f.axes ?? []), ...(f.matieres ?? []).map((m) => m.nom)].join(" "),
      ),
    ),
    slugsCatalogue: [f.slug],
    associes: [...(f.livres ?? [])],
  }));

  const ateliers: EntreeNotée[] = ATELIERS.map((a, i) => ({
    slug: `atelier-${i + 1}`,
    url: "/in-person-cosmetic-formulation-workshops#themes",
    titre: a.titre,
    resume: couperResume(a.resume),
    type: "presentiel" as const,
    titreSet: new Set(jetonsKgb(a.titre)),
    corpusSet: new Set(jetonsKgb([a.resume, a.objectif, a.science, a.pratique].join(" "))),
    slugsCatalogue: [],
    associes: [],
  }));

  CACHE_NOTES = { video, livres, enLigne, ateliers };
  return CACHE_NOTES;
}

/** امتیاز تطبیق : عنوان ۴، متن ۱ (لاتین خاص ۲). */
function scorerKgb(pageTokens: string[], e: EntreeNotée): number {
  let s = 0;
  for (const t of pageTokens) {
    if (e.titreSet.has(t)) s += 4;
    else if (e.corpusSet.has(t)) s += /^[a-z]{4,}$/.test(t) ? 2 : 1;
  }
  return s;
}

/** رزولوی کامل «دوره‌ها و کتاب‌های مرتبط» یک موضوع. */
function liaisonsSujet(texte: string, coursLies: string[]): LiaisonCours[] {
  const { video, livres, enLigne, ateliers } = entréesNotées();
  const pageTokens = [...new Set(jetonsKgb(texte))];
  const lies = new Set(coursLies);

  // ۱) ویدئویی : courslies منتخب + کشف موضوعی (تا ۴)
  const curated = coursLies
    .map((sl) => video.find((v) => v.slugsCatalogue.includes(sl)))
    .filter((v): v is EntreeNotée => Boolean(v));
  const extrasVideo = video
    .filter((v) => !curated.includes(v))
    .map((v) => ({ v, s: scorerKgb(pageTokens, v) }))
    .filter((x) => x.s >= 6)
    .sort((a, b) => b.s - a.s)
    .slice(0, Math.max(0, 4 - curated.length))
    .map((x) => x.v);

  // ۲) کتاب‌ها : پیوند ساختاری (coursAssocies مشترک) + مطابقت موضوعی (تا ۳)
  const livresChoisis = livres
    .map((l) => {
      let s = scorerKgb(pageTokens, l);
      if ((l.associes ?? []).some((a) => lies.has(a))) s += 50;
      return { l, s };
    })
    .filter((x) => x.s >= 5)
    .sort((a, b) => b.s - a.s)
    .slice(0, 3);

  // ۳) آنلاین : مطابقت + پیوند به کتاب‌های منتخب (تا ۳)
  const slugsLivresChoisis = new Set(livresChoisis.flatMap((x) => x.l.slugsCatalogue));
  const enLigneChoisis = enLigne
    .map((f) => {
      let s = scorerKgb(pageTokens, f);
      if ((f.associes ?? []).some((a) => slugsLivresChoisis.has(a))) s += 30;
      return { f, s };
    })
    .filter((x) => x.s >= 4)
    .sort((a, b) => b.s - a.s)
    .slice(0, 3);

  // ۴) کارگاه حضوری : مطابقت موضوعی (تا ۲)
  const ateliersChoisis = ateliers
    .map((a) => ({ a, s: scorerKgb(pageTokens, a) }))
    .filter((x) => x.s >= 6)
    .sort((a, b) => b.s - a.s)
    .slice(0, 2)
    .map((x) => x.a);

  return [...curated, ...extrasVideo, ...enLigneChoisis.map((x) => x.f), ...livresChoisis.map((x) => x.l), ...ateliersChoisis].map(
    ({ slug, url, titre, resume, type }) => ({ slug, url, titre, resume, type }),
  );
}

/** «دوره‌ها و کتاب‌های مرتبط» برای یک فرمول — از موضوع فرمول. */
export function liaisonsFormulation(f: FormulationKgb): LiaisonCours[] {
  const cats = lireCategoriesFormulations();
  const cat = cats.find((c) => c.slug === f.categorie);
  const sous = cat?.sousCategories?.find((sc) => sc.slug === f.sousCategorie);
  const texte = [
    f.titre,
    f.sousTitre ?? "",
    f.resume ?? "",
    cat?.titre ?? "",
    cat?.titreEn ?? "",
    sous?.titre ?? "",
    ...f.phases.flatMap((p) => p.ingredients.map((ing) => `${ing.nom} ${ing.role ?? ""}`)),
  ].join(" ");
  return liaisonsSujet(texte, f.coursLies ?? []);
}

/** «دوره‌ها و کتاب‌های مرتبط» برای یک مادۀ اولیه — از موضوع ماده. */
export function liaisonsIngredient(m: IngredientKgb): LiaisonCours[] {
  const cats = lireCategoriesIngredients().filter((c) => m.categories.includes(c.slug));
  const texte = [
    m.inci,
    m.nomSystematique ?? "",
    (m.synonymes ?? []).join(" "),
    (m.fonctions ?? []).join(" "),
    cats.map((c) => `${c.titre} ${c.titreEn ?? ""}`).join(" "),
    m.seo?.description ?? "",
  ].join(" ");
  return liaisonsSujet(texte, m.coursLies ?? []);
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

/**
 * خواندن سخت‌گیر برای همگام‌سازی : برخلاف خوانندهٔ صفحه‌ها (که در خطا به
 * مقدار پیش‌فرض برمی‌گردد)، خطای خواندن/تجزیه این‌جا همگام‌سازی را متوقف
 * می‌کند — تا فایلِ خراب هرگز باعث پاک‌شدن ردیف‌های سالم نشود.
 */
function lireJsonKgbStrict<T>(nom: string): T {
  const brut = fs.readFileSync(path.join(RACINE, nom), "utf8").replace(/^\uFEFF/, "").trim();
  if (!brut) throw new Error(`${nom} خالی است — همگام‌سازی لغو شد.`);
  return JSON.parse(brut) as T;
}

/**
 * idempotent — اجرای مجدد هیچ داده‌ای را تکراری نمی‌کند و ردیف‌های حذف‌شدهٔ
 * منبع را پاک می‌کند تا دیتابیس همیشه آینۀ دقیق منبع باشد.
 *
 * قرارداد (مطابق scripts/charger-encyclopedie.mjs) :
 *  • کل همگام‌سازی در «یک» تراکنش — شکست در هر نقطه، همه‌چیز را برمی‌گرداند
 *    (نیمه‌همگام‌شده وجود ندارد) ;
 *  • خواندن فایل‌ها سخت‌گیر است : فایل خراب/خالی = توقف، نه پاک‌سازی ; 
 *  • پاکسازی فقط kgb_* محتوایی را می‌گیرد — آمار دانلود
 *    (kgb_telechargements) تاریخی است و دست‌نخورده می‌ماند.
 */
export async function chargerEncyclopedieEnPg(): Promise<{
  categories: number;
  formulations: number;
  ingredients: number;
  liens: number;
  references: number;
  purges: { formulations: number; ingredients: number; categories: number; references: number; liens: number };
}> {
  const cats = lireJsonKgbStrict<CategorieFormulationKgb[]>("categories-formulations.json");
  const formulations = lireJsonKgbStrict<FormulationKgb[]>("formulations.json");
  const ingredients = lireJsonKgbStrict<IngredientKgb[]>("ingredients.json");

  const slugsFormulations = formulations.map((f) => f.slug);
  const slugsIngredients = ingredients.map((i) => i.slug);
  const slugsCategories = cats.flatMap((c) => [c.slug, ...(c.sousCategories ?? []).map((sc) => `${c.slug}/${sc.slug}`)]);
  const idsReferences = [
    ...formulations.flatMap((f) => (f.references ?? []).map((_, idx) => `f:${f.slug}:${idx}`)),
    ...ingredients.flatMap((i) => (i.references ?? []).map((_, idx) => `i:${i.slug}:${idx}`)),
  ];
  const ensembleFormulations = new Set(slugsFormulations);
  const ensembleIngredients = new Set(slugsIngredients);

  return avecTransaction(async (client) => {
    let categories = 0;
    for (const c of cats) {
      await client.query(
        "INSERT INTO kgb_categories (slug, parent, titre, doc) VALUES ($1, NULL, $2, $3) " +
          "ON CONFLICT (slug) DO UPDATE SET titre = $2, doc = $3",
        [c.slug, c.titre, c as unknown as LigneKgb],
      );
      categories++;
      for (const sc of c.sousCategories ?? []) {
        await client.query(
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
      await client.query(
        "INSERT INTO kgb_formulations (slug, categorie, publie, modifie_le, doc) VALUES ($1, $2, $3, $4, $5) " +
          "ON CONFLICT (slug) DO UPDATE SET categorie = $2, publie = $3, modifie_le = $4, doc = $5",
        [f.slug, f.categorie, Boolean(f.publie), Number.isFinite(modifie) ? modifie : Date.now(), f as unknown as LigneKgb],
      );
      for (const phase of f.phases ?? []) {
        for (const ing of phase.ingredients ?? []) {
          if (!ing.slug || !ensembleIngredients.has(ing.slug)) continue;
          await client.query(
            "INSERT INTO kgb_formulation_ingredients (formulation, ingredient, pourcentage, phase, role) VALUES ($1, $2, $3, $4, $5) " +
              "ON CONFLICT (formulation, ingredient) DO UPDATE SET pourcentage = $3, phase = $4, role = $5",
            [f.slug, ing.slug, String(ing.pourcentage ?? ""), String(phase.nom ?? ""), String(ing.role ?? "")],
          );
          liens++;
        }
      }
      for (const [idx, r] of (f.references ?? []).entries()) {
        await client.query(
          "INSERT INTO kgb_references (id, entite, source, titre, url, annee, ordre) VALUES ($1, $2, $3, $4, $5, $6, $7) " +
            "ON CONFLICT (id) DO UPDATE SET source = $3, titre = $4, url = $5, annee = $6, ordre = $7",
          [`f:${f.slug}:${idx}`, `formulation:${f.slug}`, r.source, r.titre, r.url ?? null, r.annee ?? null, idx],
        );
        refs++;
      }
    }

    for (const ing of ingredients) {
      const modifie = Date.parse(ing.revision?.derniereRevision ?? "") || Date.now();
      await client.query(
        "INSERT INTO kgb_ingredients (slug, inci, cas, publie, modifie_le, doc) VALUES ($1, $2, $3, $4, $5, $6) " +
          "ON CONFLICT (slug) DO UPDATE SET inci = $2, cas = $3, publie = $4, modifie_le = $5, doc = $6",
        [ing.slug, ing.inci ?? null, ing.cas ?? null, Boolean(ing.publie), Number.isFinite(modifie) ? modifie : Date.now(), ing as unknown as LigneKgb],
      );
      for (const [idx, r] of (ing.references ?? []).entries()) {
        await client.query(
          "INSERT INTO kgb_references (id, entite, source, titre, url, annee, ordre) VALUES ($1, $2, $3, $4, $5, $6, $7) " +
            "ON CONFLICT (id) DO UPDATE SET source = $3, titre = $4, url = $5, annee = $6, ordre = $7",
          [`i:${ing.slug}:${idx}`, `ingredient:${ing.slug}`, r.source, r.titre, r.url ?? null, r.annee ?? null, idx],
        );
        refs++;
      }
    }

    /* پاکسازی ردیف‌های منبعِ حذف‌شده — قرارداد «آینۀ دقیق منبع» :
       هر ردیف kgb_* که در JSON نیست حذف می‌شود (فرمول، ماده، دسته، مرجع و
       پیوندِ هر دو طرف). kgb_telechargements تاریخی است و دست نمی‌خورد. */
    const purges = { formulations: 0, ingredients: 0, categories: 0, references: 0, liens: 0 };
    const dL = await client.query(
      "DELETE FROM kgb_formulation_ingredients WHERE NOT (formulation = ANY($1)) OR NOT (ingredient = ANY($2))",
      [slugsFormulations, slugsIngredients],
    );
    purges.liens = dL.rowCount ?? 0;
    const dF = await client.query("DELETE FROM kgb_formulations WHERE NOT (slug = ANY($1))", [slugsFormulations]);
    purges.formulations = dF.rowCount ?? 0;
    const dI = await client.query("DELETE FROM kgb_ingredients WHERE NOT (slug = ANY($1))", [slugsIngredients]);
    purges.ingredients = dI.rowCount ?? 0;
    const dC = await client.query("DELETE FROM kgb_categories WHERE NOT (slug = ANY($1))", [slugsCategories]);
    purges.categories = dC.rowCount ?? 0;
    const dR = await client.query("DELETE FROM kgb_references WHERE NOT (id = ANY($1))", [idsReferences]);
    purges.references = dR.rowCount ?? 0;

    return { categories, formulations: formulations.length, ingredients: ingredients.length, liens, references: refs, purges };
  });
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
