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
import { lireJson } from "./store";
import { query } from "./db";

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

const MAX_DEMANDES = 500;

/**فهرست درخواست‌های دانلود (تازه‌ها اول، سقف ۵۰۰) — از PostgreSQL. */
export async function lireDemandes(): Promise<DemandeTelechargement[]> {
  const lignes = await query<{ doc: DemandeTelechargement }>(
    "SELECT doc FROM demandes_gratuites ORDER BY instant DESC LIMIT $1",
    [MAX_DEMANDES],
  );
  return lignes.map((l) => l.doc).filter((d) => d && typeof d.telephone === "string");
}

/**
 * ثبت یک درخواست دانلود موفق در PostgreSQL. چرا DB و نه فایل JSON؟
 * در تولید، کانتینر با کاربر غیر root اجرا می‌شود ولی data/ روی میزبان
 * متعلق به root است — نوشتن فایل با EACCES رد می‌شد و خودِ دانلودِ موفق
 * را با خطای ۵۰۰ می‌شکست (رفع 2026-11). ثبت درخواست هرگز نباید دانلود
 * را بشکند: فراخواننده آن را در try/catch صدا می‌زند.
 */
export async function enregistrerDemande(telephone: string, ressource: string, titre: string): Promise<void> {
  const doc: DemandeTelechargement = { telephone, ressource, titre, date: new Date().toISOString() };
  await query(
    "INSERT INTO demandes_gratuites (id, telephone, ressource, instant, doc) VALUES ($1, $2, $3, $4, $5) " +
      "ON CONFLICT (id) DO NOTHING",
    [
      "dem_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8),
      telephone,
      ressource,
      Date.now(),
      doc,
    ],
  );
}
