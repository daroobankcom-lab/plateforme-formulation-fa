// lib/files.ts — فایل‌های فروشی کتاب‌ها : خارج از public/ ، فقط از مسیر محافظت‌شده
import fs from "node:fs";
import path from "node:path";

export function racineFichiers(): string {
  // Chemin statiquement scopé (conseillé Turbopack pour le traçage standalone)
  return path.join(process.cwd(), "content", "books");
}

function extAutorisee(nom: string): boolean {
  return /\.(pdf|epub|zip)$/i.test(nom);
}

/** مسیر مطلق فایل کتاب یا null */
export function cheminFichier(slug: string, fichier: string | null): string | null {
  if (!fichier || !/^[a-z0-9-]+$/.test(slug) || !extAutorisee(fichier)) return null;
  const base = path.join(racineFichiers(), slug);
  const cible = path.join(base, fichier);
  if (!cible.startsWith(base + path.sep)) return null; // مسدودسازی خروج از پوشه
  return fs.existsSync(/*turbopackIgnore: true*/ cible) ? cible : null;
}

export function typeMime(fichier: string): string {
  if (/\.pdf$/i.test(fichier)) return "application/pdf";
  if (/\.epub$/i.test(fichier)) return "application/epub+zip";
  return "application/zip";
}

export function enregistrerFichier(slug: string, nomOriginal: string, contenu: Buffer): string {
  const propre = slug.trim().toLowerCase().replace(/[^a-z0-9-]/g, "");
  if (!propre) throw new Error("Invalid slug");
  const ext = (nomOriginal.match(/\.(pdf|epub|zip)$/i) || [".pdf"])[0].toLowerCase();
  const nom = propre + ext;
  const dossier = path.join(racineFichiers(), propre);
  fs.mkdirSync(dossier, { recursive: true });
  fs.writeFileSync(path.join(dossier, nom), contenu);
  return nom;
}
