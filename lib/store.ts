// lib/store.ts — ذخیره‌سازی فایل‌محور + ابزارهای قالب‌بندی فارسی
//
// Exigences de sûreté (audit 2026-10) :
//  1. ÉCRITURE ATOMIQUE — on écrit dans un fichier temporaire puis on le
//     renomme. Un `rename` est atomique sur un même système de fichiers :
//     le lecteur ne voit jamais un fichier à moitié écrit (plus de
//     « JSON invalide » après un arrêt brutal ou un conteneur tué).
//  2. LECTURE MISE EN CACHE — les catalogues (articles : 4,8 Mo) étaient
//     relus et re-parsés à chaque requête. On garde le résultat en mémoire
//     et on l'invalide dès que la date de modification du fichier change.
//  3. COPIE DÉFENSIVE — la valeur renvoyée est un clone : l'appelant peut la
//     modifier sans corrompre le cache ni les autres requêtes.
//  4. SAUVEGARDE EN CAS DE CORRUPTION — un fichier illisible est isolé dans
//     `data/corrompus/` au lieu d'être silencieusement remplacé par [] puis
//     écrasé à la prochaine écriture (perte de données définitive).
import fs from "node:fs";
import path from "node:path";

export const DATA_DIR = path.join(process.cwd(), "data");
const DOSSIER_CORROMPUS = path.join(DATA_DIR, "corrompus");

export function assurerData(): void {
  if (!fs.existsSync(/*turbopackIgnore: true*/ DATA_DIR)) fs.mkdirSync(DATA_DIR, { recursive: true });
}

/* --------------------------------- Cache --------------------------------- */

type EntreeCache = { mtimeMs: number; taille: number; valeur: unknown; majLe: number };

const cache = new Map<string, EntreeCache>();

// Filet de sécurité : même sans changement de mtime (horloge grossière,
// montage réseau), on revérifie le fichier au bout de 5 secondes.
const FRAICHEUR_MAX_MS = 5_000;

// On ne garde pas indéfiniment n'importe quoi en mémoire.
const TAILLE_CACHE_MAX = 32;

function lireStats(chemin: string): { mtimeMs: number; taille: number } | null {
  try {
    const st = fs.statSync(/*turbopackIgnore: true*/ chemin);
    return { mtimeMs: st.mtimeMs, taille: st.size };
  } catch {
    return null;
  }
}

function cloner<T>(valeur: T): T {
  // structuredClone est natif (Node 17+) et ~7× plus rapide que re-parser le JSON.
  if (valeur === null || typeof valeur !== "object") return valeur;
  try {
    return structuredClone(valeur);
  } catch {
    // Valeur non clonable (exotique) : on repasse par le JSON.
    return JSON.parse(JSON.stringify(valeur)) as T;
  }
}

function isolerFichierCorrompu(chemin: string, raison: string): void {
  try {
    fs.mkdirSync(DOSSIER_CORROMPUS, { recursive: true });
    const cible = path.join(
      DOSSIER_CORROMPUS,
      `${path.basename(chemin)}.${Date.now()}.bak`,
    );
    fs.copyFileSync(chemin, cible);
    console.error(
      `[store] Fichier illisible (${raison}) : ${chemin} — copie de sauvegarde dans ${cible}`,
    );
  } catch (e) {
    console.error(`[store] Fichier illisible (${raison}) : ${chemin} — copie impossible`, e);
  }
}

/**
 * Mettre `STORE_CACHE=0` pour désactiver la mise en cache (diagnostic,
 * comparaison de performances, ou déploiement multi-instances où le cache
 * mémoire d'un processus pourrait servir des données périmées).
 */
const CACHE_ACTIVE = process.env.STORE_CACHE !== "0";

/** Lecture d'un fichier JSON : mise en cache par mtime + copie défensive. */
export function lireJson<T>(nom: string, defaut: T): T {
  const chemin = path.join(DATA_DIR, nom);
  const stats = lireStats(chemin);
  if (!stats) return defaut;

  if (!CACHE_ACTIVE) {
    try {
      const brut = fs
        .readFileSync(/*turbopackIgnore: true*/ chemin, "utf8")
        .replace(/^\uFEFF/, "")
        .trim();
      return brut ? (JSON.parse(brut) as T) : defaut;
    } catch {
      return defaut;
    }
  }

  const entree = cache.get(nom);
  if (
    entree &&
    entree.mtimeMs === stats.mtimeMs &&
    entree.taille === stats.taille &&
    Date.now() - entree.majLe < FRAICHEUR_MAX_MS
  ) {
    return cloner(entree.valeur as T);
  }

  let brut: string;
  try {
    brut = fs.readFileSync(/*turbopackIgnore: true*/ chemin, "utf8");
  } catch {
    return defaut;
  }

  brut = brut.replace(/^\uFEFF/, "").trim();
  if (!brut) return defaut;

  let valeur: T;
  try {
    valeur = JSON.parse(brut) as T;
  } catch (e) {
    // Ne PAS renvoyer silencieusement la valeur par défaut : l'appelant
    // croirait le fichier vide et l'écraserait à la prochaine écriture.
    isolerFichierCorrompu(chemin, e instanceof Error ? e.message : "JSON invalide");
    return defaut;
  }

  if (cache.size >= TAILLE_CACHE_MAX) {
    const plusAncien = cache.keys().next().value;
    if (plusAncien !== undefined) cache.delete(plusAncien);
  }
  cache.delete(nom);
  cache.set(nom, { mtimeMs: stats.mtimeMs, taille: stats.taille, valeur, majLe: Date.now() });

  return cloner(valeur);
}

/** Vide le cache pour un fichier (ou tout le cache). Interne + tests. */
export function invaliderCache(nom?: string): void {
  if (nom) cache.delete(nom);
  else cache.clear();
}

/**
 * Écriture ATOMIQUE : fichier temporaire puis renommage.
 * Si le processus meurt pendant l'écriture, l'ancien fichier reste intact.
 */
export function ecrireJson(nom: string, valeur: unknown): void {
  assurerData();
  const chemin = path.join(DATA_DIR, nom);
  const temporaire = `${chemin}.${process.pid}.${Math.random().toString(36).slice(2, 8)}.tmp`;
  try {
    fs.writeFileSync(temporaire, JSON.stringify(valeur, null, 2), "utf8");
    fs.renameSync(temporaire, chemin);
  } catch (e) {
    // Ne pas laisser traîner le fichier temporaire.
    try {
      if (fs.existsSync(temporaire)) fs.unlinkSync(temporaire);
    } catch {
      /* rien de plus à tenter */
    }
    throw e;
  }
  cache.delete(nom);
}

/**
 * Fichiers en cours de modification — garde anti-réentrance.
 *
 * Node est monothread : comme toutes les opérations fichier utilisées ici
 * sont synchrones (readFileSync / writeFileSync / renameSync), un cycle
 * complet « lire → transformer → écrire » qui ne contient aucun `await`
 * est déjà atomique vis-à-vis des autres requêtes. Ce garde-fou détecte
 * donc surtout les erreurs de programmation (imbrication involontaire)
 * plutôt qu'une concurrence réelle, et rend l'intention explicite.
 */
const fichiersVerrouilles = new Set<string>();

/**
 * Cycle complet « lire → modifier → écrire » en une seule opération.
 *
 * À utiliser POUR TOUTE mutation d'un fichier de données. Garantit :
 *  • une lecture FRAÎCHE (jamais une valeur périmée venant d'un appelant) ;
 *  • une écriture ATOMIQUE (fichier temporaire + renommage) ;
 *  • l'invalidation du cache.
 *
 * `transformer` reçoit une copie fraîche et renvoie la nouvelle valeur.
 */
export function modifierJson<T>(nom: string, defaut: T, transformer: (actuel: T) => T): T {
  if (fichiersVerrouilles.has(nom)) {
    throw new Error(
      `[store] Modification imbriquée de « ${nom} » : regrouper les changements en une seule opération.`,
    );
  }
  fichiersVerrouilles.add(nom);
  try {
    const actuel = lireJson<T>(nom, defaut);
    const suivant = transformer(actuel);
    ecrireJson(nom, suivant);
    return suivant;
  } finally {
    fichiersVerrouilles.delete(nom);
  }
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
