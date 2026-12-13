// lib/files.ts — فایل‌های فروشی کتاب‌ها : خارج از public/ ، فقط از مسیر محافظت‌شده
import fs from "node:fs";
import path from "node:path";

export function racineFichiers(): string {
  // Chemin statiquement scopé (conseillé Turbopack pour le traçage standalone)
  return path.join(process.cwd(), "content", "books");
}

/**
 * Racine de repli : les PDF publiés (versionnés) de chaque livre.
 *
 * `content/books` reçoit les fichiers déposés depuis l'admin et les sorties du
 * générateur ; il n'est plus versionné (258 Mo de doublons). Un déploiement
 * issu de git ne contient donc que `content/livres`, où vit le PDF publié de
 * chaque livre : sans ce repli, aucun téléchargement ne fonctionnerait.
 */
export function racineFichiersPublies(): string {
  return path.join(process.cwd(), "content", "livres");
}

function extAutorisee(nom: string): boolean {
  return /\.(pdf|epub|zip)$/i.test(nom);
}

/** The Persian scientific edition has a public alias but only one file source. */
export function slugContenuLivre(slug: string): string {
  if (slug === "cold-process-and-traditional-soapmaking") return "saboon-sard-sonati-fa";
  if (slug === "mens-grooming-and-skincare") return "grooming-mardane-fa";
  if (slug === "retinol-and-retinoids-safety-guide") return "retinol-fa";
  if (slug === "aha-bha-acid-peels") return "piling-asidi-fa";
  return slug;
}

/** مسیر مطلق فایل کتاب یا null */
export function cheminFichier(slug: string, fichier: string | null): string | null {
  slug = slugContenuLivre(slug);
  if (!fichier || !/^[a-z0-9-]+$/.test(slug) || !extAutorisee(fichier)) return null;

  // This title has one canonical, versioned release. Never let an uploaded or
  // stale generated copy in content/books shadow the approved published PDF.
  if (slug === "handmade-soap-making" || slug === "retinol-fa" || slug === "piling-asidi-fa") {
    if (fichier !== `${slug}.pdf`) return null;
    const officiel = path.join(/*turbopackIgnore: true*/ process.cwd(), "content", "livres", slug, `${slug}.pdf`);
    return fs.existsSync(officiel) ? officiel : null;
  }

  // The grooming monograph is a versioned release. Never let an older PDF
  // uploaded or generated under content/books shadow the approved edition.
  if (slug === "grooming-mardane-fa") {
    if (fichier !== "grooming-mardane-fa.pdf") return null;
    const officiel = path.join(/*turbopackIgnore: true*/ process.cwd(), "content", "livres", "grooming-mardane-fa", "grooming-mardane-fa.pdf");
    return fs.existsSync(officiel) ? officiel : null;
  }

  // The Persian scientific edition is versioned and never uses an upload/demo fallback.
  if (slug === "saboon-sard-sonati-fa") {
    if (fichier !== "saboon-sard-sonati-fa.pdf") return null;
    const officiel = path.join(/*turbopackIgnore: true*/ process.cwd(), "content", "livres", "saboon-sard-sonati-fa", "saboon-sard-sonati-fa.pdf");
    return fs.existsSync(officiel) ? officiel : null;
  }

  // The anti-dandruff shampoo monograph is a controlled scientific release
  // (310-page edition, Dec 2026). Never let an uploaded or stale generated
  // copy in content/books shadow the approved published PDF.
  if (slug === "shampoo-zed-shure-fa") {
    if (fichier !== "shampoo-zed-shure-fa.pdf") return null;
    const officiel = path.join(/*turbopackIgnore: true*/ process.cwd(), "content", "livres", "shampoo-zed-shure-fa", "shampoo-zed-shure-fa.pdf");
    return fs.existsSync(officiel) ? officiel : null;
  }

  // The night-cream monograph is a versioned release (250-page edition, Dec
  // 2026). Never let an uploaded or stale generated copy in content/books
  // shadow the approved published PDF.
  if (slug === "krem-shab-fa") {
    if (fichier !== "krem-shab-fa.pdf") return null;
    const officiel = path.join(/*turbopackIgnore: true*/ process.cwd(), "content", "livres", "krem-shab-fa", "krem-shab-fa.pdf");
    return fs.existsSync(officiel) ? officiel : null;
  }

  for (const racine of [racineFichiers(), racineFichiersPublies()]) {
    const base = path.join(racine, slug);
    const cible = path.join(base, fichier);
    if (!cible.startsWith(base + path.sep)) continue; // مسدودسازی خروج از پوشه
    if (fs.existsSync(/*turbopackIgnore: true*/ cible)) return cible;
  }
  return null;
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
