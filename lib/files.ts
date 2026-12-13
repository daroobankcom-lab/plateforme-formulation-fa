// lib/files.ts — فایل رسمی کتاب‌ها و فایل‌های بارگذاری‌شدهٔ پنل مدیریت
import fs from "node:fs";
import path from "node:path";

export function racineFichiers(): string {
  // Fichiers chargés depuis le panneau d'administration (volume persistant).
  return path.join(process.cwd(), "content", "books");
}

/** Dossier versionné contenant les sources et PDF éditoriaux officiels. */
export function racineFichiersPublies(): string {
  return path.join(process.cwd(), "content", "livres");
}

/** The Persian scientific edition has a public alias but one stable purchase key. */
export function slugContenuLivre(slug: string): string {
  if (slug === "cold-process-and-traditional-soapmaking") return "saboon-sard-sonati-fa";
  if (slug === "mens-grooming-and-skincare") return "grooming-mardane-fa";
  if (slug === "retinol-and-retinoids-safety-guide") return "retinol-fa";
  if (slug === "aha-bha-acid-peels") return "piling-asidi-fa";
  return slug;
}

/**
 * Resolve the one file that may be delivered to a customer.
 *
 * Policy:
 * 1. If a versioned editorial directory exists in content/livres, it is the
 *    source of truth. Serve only its canonical file. If that file is missing,
 *    fail closed; do NOT fall back to a possibly stale file in content/books.
 * 2. content/books is a fallback only for admin-created products that do not
 *    yet have a versioned content/livres directory.
 *
 * This preserves both storage systems while preventing old persistent-volume
 * uploads from shadowing a newer release shipped with the application.
 */
export function cheminFichier(slug: string, fichier: string | null): string | null {
  slug = slugContenuLivre(slug);

  // Slugs and filenames are data, not paths. Reject separators and traversal.
  if (!/^[a-z0-9-]+$/.test(slug)) return null;
  if (!fichier || path.basename(fichier) !== fichier || !/^[a-z0-9][a-z0-9._-]*\.(pdf|epub|zip)$/i.test(fichier)) {
    return null;
  }

  const livresRoot = path.resolve(racineFichiersPublies());
  const dossierEditorial = path.resolve(livresRoot, slug);
  if (!dossierEditorial.startsWith(livresRoot + path.sep)) return null;

  // A tracked editorial folder declares that this title is version-controlled.
  // Never let an admin upload replace or mask its approved publication.
  if (fs.existsSync(dossierEditorial) && fs.statSync(dossierEditorial).isDirectory()) {
    const officiel = path.resolve(dossierEditorial, fichier);
    if (!officiel.startsWith(dossierEditorial + path.sep)) return null;
    return fs.existsSync(officiel) && fs.statSync(officiel).isFile() ? officiel : null;
  }

  // Admin-upload fallback for products without a versioned editorial folder.
  const uploadsRoot = path.resolve(racineFichiers());
  const dossierUpload = path.resolve(uploadsRoot, slug);
  const upload = path.resolve(dossierUpload, fichier);
  if (!dossierUpload.startsWith(uploadsRoot + path.sep)) return null;
  if (!upload.startsWith(dossierUpload + path.sep)) return null;
  return fs.existsSync(upload) && fs.statSync(upload).isFile() ? upload : null;
}

/**
 * مسیر امنِ PDF صفحه‌های دانشنامه: content/encyclopedie/<type>/<slug>.pdf
 *
 * نوع و اسلاگ از URL می‌آیند، نه از دادهٔ اعتمادشده؛ هر دو باید سفت‌وسخت
 * اعتبارسنجی شوند تا path.resolve هرگز اجازهٔ خروج از ریشهٔ دانشنامه را
 * ندهد («..»، «/»، نام مطلق و نوع ناشناس).
 */
export function cheminPdfEncyclopedie(type: string, slug: string): string | null {
  if (type !== "formulation" && type !== "ingredient") return null;
  if (!/^[a-z0-9-]{1,80}$/.test(slug)) return null;
  const racine = path.resolve(process.cwd(), "content", "encyclopedie");
  const cible = path.resolve(racine, type, `${slug}.pdf`);
  if (!cible.startsWith(racine + path.sep)) return null;
  return cible;
}

export function typeMime(fichier: string): string {
  if (/\.pdf$/i.test(fichier)) return "application/pdf";
  if (/\.epub$/i.test(fichier)) return "application/epub+zip";
  return "application/zip";
}

/** Store an admin upload outside public/. The published resolver still controls delivery. */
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
