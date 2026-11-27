import type { MetadataRoute } from "next";
import { lireCours, lireLivresPublies, lireArticlesResumes, urlSlugCours, urlSlugLivre } from "@/lib/catalog";
import { BASE_FORMATIONS_EN_LIGNE, FORMATIONS_EN_LIGNE } from "@/lib/formations-en-ligne";
import {
  BASE_DANESHNAMEH,
  BASE_FORMULATIONS_KGB,
  BASE_INGREDIENTS_KGB,
  lireCategoriesFormulations,
  lireFormulations,
  lireIngredients,
} from "@/lib/encyclopedie";

/**
 * نقشهٔ سایت — خودبه‌خود و بدون rebuild به‌روز می‌ماند.
 *
 * چگونه «همیشه به‌روز» است :
 *  ۱) `revalidate` (ISR) : صفحهٔ /sitemap.xml حداکثر یک‌بار در ساعت در
 *     پس‌زمینه بازسازی می‌شود — مقالهٔ تازه، کتابِ منتشرشده یا مادهٔ جدیدِ
 *     دانشنامه بدون rebuild/ری‌استارت ظرف یک ساعت به نقشه می‌رسد؛ تا آن
 *     لحظه نسخهٔ کش‌شده پاسخ می‌دهد (سبک و سریع برای خزنده‌ها).
 *  ۲) تاریخ «آخرین تغییر» هر URL از خودِ داده می‌آید (maj کتاب‌ها،
 *     date مقالات، revision.derniereRevision دانشنامه) — هرگز «الان».
 *     lastmodِ همیشه-امروز باعث می‌شود گوگل به آن بی‌اعتماد شود و
 *     بودجهٔ خزش را هدر دهد؛ تاریخ نامعلوم را هم راست‌گو حذف می‌کنیم.
 *  ۳) صفحات utilities (login/register/cart/account/checkout) و درس‌های
 *     پشت auth در نقشه جایی ندارند؛ مقالاتِ noindex (محتوای تکراری) و
 *     محتوای غیرمنتشر حذف می‌شوند.
 *  ۴) خروجی نهایی بدون URL تکراری است و تاریخ نامعتبر (Invalid Date)
 *     هرگز نمی‌تواند وارد شود.
 */
export const revalidate = 3600;

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL ?? "https://zibology.ir";

/** تاریخ معتبر یا هیچ — رشتهٔ خراب/خالی هرگز Invalid Date نمی‌سازد. */
function dateValide(v: unknown): Date | undefined {
  if (typeof v !== "string" || !v.trim()) return undefined;
  const d = new Date(v);
  return Number.isNaN(d.getTime()) ? undefined : d;
}

/** جدیدترین تاریخِ معتبرِ فهرست (برای هاب‌ها — بازتاب تازگیِ همان بخش). */
function plusRecente(dates: (Date | undefined)[]): Date | undefined {
  let max: Date | undefined;
  for (const d of dates) if (d && (!max || d > max)) max = d;
  return max;
}

export default function sitemap(): MetadataRoute.Sitemap {
  // ---- داده‌ها (همه از لایهٔ کش‌شدهٔ خوانده می‌شوند — سبک) ----
  const cours = lireCours();
  const livres = lireLivresPublies();
  const articles = lireArticlesResumes().filter((a) => !a.noindex);
  const formulations = lireFormulations().filter((f) => f.publie);
  const ingredients = lireIngredients().filter((i) => i.publie);
  const categories = lireCategoriesFormulations();

  // ---- تاریخ‌های واقعی هاب‌ها ----
  const majLivres = plusRecente(livres.map((l) => dateValide(l.maj)));
  const majArticles = plusRecente(articles.map((a) => dateValide(a.date)));
  const majFormulations = plusRecente(formulations.map((f) => dateValide(f.revision?.derniereRevision)));
  const majIngredients = plusRecente(ingredients.map((i) => dateValide(i.revision?.derniereRevision)));
  const majKgb = plusRecente([majFormulations, majIngredients]);
  const majAccueil = plusRecente([majArticles, majLivres, majKgb]);

  // ---- صفحات سراسری (تاریخ نامعلوم = بدون lastmod؛ دروغ نمی‌گوییم) ----
  const statiques: MetadataRoute.Sitemap = [
    { url: `${SITE_URL}/`, lastModified: majAccueil, changeFrequency: "daily", priority: 1 },
    { url: `${SITE_URL}/video-cosmetic-formulation-courses`, lastModified: majArticles, changeFrequency: "weekly", priority: 0.9 },
    { url: `${SITE_URL}/books`, lastModified: majLivres, changeFrequency: "weekly", priority: 0.9 },
    { url: `${SITE_URL}/blog`, lastModified: majArticles, changeFrequency: "daily", priority: 0.8 },
    { url: `${SITE_URL}/about`, changeFrequency: "monthly", priority: 0.6 },
    { url: `${SITE_URL}/contact`, changeFrequency: "monthly", priority: 0.5 },
    { url: `${SITE_URL}/faq`, changeFrequency: "monthly", priority: 0.6 },
    { url: `${SITE_URL}${BASE_FORMATIONS_EN_LIGNE}`, changeFrequency: "monthly", priority: 0.9 },
    { url: `${SITE_URL}/in-person-cosmetic-formulation-workshops`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${SITE_URL}/free-cosmetic-formulations`, changeFrequency: "weekly", priority: 0.7 },
    { url: `${SITE_URL}/privacy`, changeFrequency: "yearly", priority: 0.2 },
    { url: `${SITE_URL}/terms`, changeFrequency: "yearly", priority: 0.2 },
  ];

  // ---- دوره‌های ویدیویی (courses.json تاریخ ندارد → بدون lastmod) ----
  const pagesCours: MetadataRoute.Sitemap = cours.map((c) => ({
    url: `${SITE_URL}/video-cosmetic-formulation-courses/${urlSlugCours(c)}`,
    changeFrequency: "monthly" as const,
    priority: 0.8,
  }));

  // ---- کتاب‌ها (maj واقعی هر کتاب) ----
  const pagesLivres: MetadataRoute.Sitemap = livres.map((l) => ({
    url: `${SITE_URL}/books/${urlSlugLivre(l)}`,
    lastModified: dateValide(l.maj),
    changeFrequency: "monthly" as const,
    priority: 0.8,
  }));

  // ---- مقالات (date واقعی؛ مقالاتِ noindex حذف شده‌اند) ----
  const pagesArticles: MetadataRoute.Sitemap = articles.map((a) => ({
    url: `${SITE_URL}/blog/${a.slug}`,
    lastModified: dateValide(a.date),
    changeFrequency: "yearly" as const,
    priority: 0.6,
  }));

  // ---- آموزش‌های آنلاین (بیست صفحهٔ ورودی بخش؛ محتوای پایدار) ----
  const pagesFormations: MetadataRoute.Sitemap = FORMATIONS_EN_LIGNE.map((f) => ({
    url: `${SITE_URL}${BASE_FORMATIONS_EN_LIGNE}/${f.slug}`,
    changeFrequency: "monthly" as const,
    priority: 0.8,
  }));

  // ---- دانشنامه : هاب‌ها + دسته‌ها + فرمول‌ها + مواد ----
  const hubsKgb: MetadataRoute.Sitemap = [
    { url: `${SITE_URL}${BASE_DANESHNAMEH}`, lastModified: majKgb, changeFrequency: "weekly", priority: 0.8 },
    { url: `${SITE_URL}${BASE_FORMULATIONS_KGB}`, lastModified: majFormulations, changeFrequency: "weekly", priority: 0.8 },
    { url: `${SITE_URL}${BASE_INGREDIENTS_KGB}`, lastModified: majIngredients, changeFrequency: "weekly", priority: 0.8 },
  ];

  const pagesCategories: MetadataRoute.Sitemap = categories.map((c) => ({
    url: `${SITE_URL}${BASE_FORMULATIONS_KGB}/${c.slug}`,
    changeFrequency: "monthly" as const,
    priority: 0.7,
  }));

  const pagesFormulations: MetadataRoute.Sitemap = formulations.map((f) => ({
    url: `${SITE_URL}${BASE_FORMULATIONS_KGB}/${f.categorie}/${f.slug}`,
    lastModified: dateValide(f.revision?.derniereRevision),
    changeFrequency: "monthly" as const,
    priority: 0.8,
  }));

  const pagesIngredients: MetadataRoute.Sitemap = ingredients.map((i) => ({
    url: `${SITE_URL}${BASE_INGREDIENTS_KGB}/${i.slug}`,
    lastModified: dateValide(i.revision?.derniereRevision),
    changeFrequency: "monthly" as const,
    priority: 0.7,
  }));

  // ---- خروجی نهایی : بدون URL تکراری (اولین ورود برنده است) ----
  const toutes = [
    ...statiques,
    ...pagesCours,
    ...pagesLivres,
    ...pagesArticles,
    ...pagesFormations,
    ...hubsKgb,
    ...pagesCategories,
    ...pagesFormulations,
    ...pagesIngredients,
  ];
  const uniques = new Map<string, MetadataRoute.Sitemap[number]>();
  for (const entree of toutes) {
    if (!uniques.has(entree.url)) uniques.set(entree.url, entree);
  }
  return [...uniques.values()];
}
