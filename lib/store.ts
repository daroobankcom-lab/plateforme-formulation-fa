// lib/store.ts — ذخیره‌سازی فایل‌محور + ابزارهای قالب‌بندی فارسی
import fs from "node:fs";
import path from "node:path";

export const DATA_DIR = path.join(process.cwd(), "data");

export function assurerData(): void {
  if (!fs.existsSync(/*turbopackIgnore: true*/ DATA_DIR)) fs.mkdirSync(DATA_DIR, { recursive: true });
}

export function lireJson<T>(nom: string, defaut: T): T {
  try {
    const p = path.join(DATA_DIR, nom);
    if (!fs.existsSync(/*turbopackIgnore: true*/ p)) return defaut;
    const brut = fs.readFileSync(p, "utf8").replace(/^\uFEFF/, "").trim();
    if (!brut) return defaut;
    return JSON.parse(brut) as T;
  } catch {
    return defaut;
  }
}

export function ecrireJson(nom: string, valeur: unknown): void {
  assurerData();
  fs.writeFileSync(path.join(DATA_DIR, nom), JSON.stringify(valeur, null, 2), "utf8");
}

/* ------------------------------- قالب‌بندی فارسی ------------------------------- */

const nf = new Intl.NumberFormat("fa-IR");
const nfToman = new Intl.NumberFormat("fa-IR");
const dfFa = new Intl.DateTimeFormat("fa-IR", { dateStyle: "long" });
const dfCourt = new Intl.DateTimeFormat("fa-IR", { dateStyle: "medium" });

/** ۱۲۳٬۴۵۶ */
export function num(v: number): string {
  return nf.format(v || 0);
}

/** ۲۹۰٬۰۰۰ تومان */
export function toman(v: number): string {
  return nfToman.format(v || 0) + " تومان";
}

export function dateFa(iso: string): string {
  try {
    return dfFa.format(new Date(iso));
  } catch {
    return iso;
  }
}

export function dateCourtFa(iso: string): string {
  try {
    return dfCourt.format(new Date(iso));
  } catch {
    return iso;
  }
}

/** اسلاگ مطمئن لاتین (برای URL) */
export function slugifier(texte: string): string {
  return String(texte || "")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 80);
}
