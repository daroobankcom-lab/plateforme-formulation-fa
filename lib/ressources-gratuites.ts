// lib/ressources-gratuites.ts — منابع رایگان (فرمول‌های نمونهٔ PDF)
//
// کمپین‌های بازاریابی: صفحهٔ /free-cosmetic-formulations فهرست منابعِ
// «publie: true» را از data/ressources-gratuites.json نمایش می‌دهد. دانلود
// هر فایل فقط پس از تأیید شمارهٔ موبایل با کد پیامکی ممکن است (کوکی کوتاه‌مدت
// otp_dl که در /api/otp/verify صادر می‌شود).
//
// فایل‌های PDF در content/gratuit/ قرار می‌گیرند — هرگز در public/، چون
// دانلودشان باید پشت دروازهٔ OTP بماند.

import path from "node:path";
import { lireJson, modifierJson } from "./store";

export type RessourceGratuite = {
  /** شناسهٔ URL (انگلیسی، پایدار). */
  slug: string;
  titre: string;
  description: string;
  /** نام فایل داخل content/gratuit/ (مثلاً "formule-creme.pdf"). */
  fichier: string;
  publie: boolean;
  maj?: string;
};

/**پوشهٔ فایل‌های منابع رایگان — تنها مسیر مجاز برای دانلود. */
export function racineGratuits(): string {
  return path.join(process.cwd(), "content", "gratuit");
}

/**
 * مسیر امنِ یک فایل منبع: نام فایل باید داخل content/gratuit/ بماند
 * (حفاظت در برابر پیمایش مسیر مثل ../books/…).
 */
export function cheminFichierGratuit(fichier: string): string | null {
  const racine = racineGratuits();
  const p = path.normalize(path.join(racine, fichier));
  if (!p.startsWith(racine + path.sep)) return null;
  return p;
}

export function lireRessources(): RessourceGratuite[] {
  const l = lireJson<RessourceGratuite[]>("ressources-gratuites.json", []);
  return Array.isArray(l) ? l.filter((r) => r && typeof r.slug === "string") : [];
}

export function lireRessourcesPubliees(): RessourceGratuite[] {
  return lireRessources().filter((r) => r.publie);
}

export function trouverRessource(slug: string): RessourceGratuite | null {
  return lireRessources().find((r) => r.slug === slug) || null;
}

/* ---------------- ثبت درخواست‌های دانلود (پنل مدیریت) ---------------- */

/**یک درخواست دانلود موفق: شمارهٔ تأییدشده + منبع + تاریخ. */
export type DemandeTelechargement = {
  telephone: string;
  /** شناسهٔ منبع (مثلاً dossier-online-cream-and-emulsion-formulation). */
  ressource: string;
  titre: string;
  date: string;
};

const FICHIER_DEMANDES = "demandes-gratuites.json";
const MAX_DEMANDES = 500;

export function lireDemandes(): DemandeTelechargement[] {
  const l = lireJson<DemandeTelechargement[]>(FICHIER_DEMANDES, []);
  return Array.isArray(l) ? l : [];
}

/**ثبت یک درخواست دانلود موفق (تازه‌ها در ابتدای فهرست، سقف ۵۰۰ رکورد). */
export function enregistrerDemande(telephone: string, ressource: string, titre: string): void {
  modifierJson<DemandeTelechargement[]>(FICHIER_DEMANDES, [], (liste) => {
    const actuel = Array.isArray(liste) ? liste : [];
    return [{ telephone, ressource, titre, date: new Date().toISOString() }, ...actuel].slice(0, MAX_DEMANDES);
  });
}
