// lib/espace.ts — فضای دوره: دسترسی learnerهای ثبت‌نام‌شده (LMS سبک)
//
// Règle d'accès, identique au téléchargement des livres (`/api/books/download`) :
// la session est vérifiée CÔTÉ SERVEUR et l'achat doit exister dans
// purchases.json (statut « paye »). L'espace fonctionne pour tout achat,
// quel que soit le parcours d'achat (bouton Acheter, panier/checkout,
// rappel de paiement).
//
// Contenu des leçons :
//  - `data/cours-lecons.json` (clé = slug du cours) contient les leçons
//    rédigées module par module — contenu LMS complet, sources citées.
//  - Quand ce fichier ne couvre pas encore un cours, ses leçons sont
//    composées automatiquement à partir des sections éditoriales de la fiche
//    (`data/cours-contenu.json` : un paragraphe par module du programme).
//    Résultat : les 31 cours du catalogue ont TOUS un espace séquencé,
//    sans page vide, et l'enrichissement module par module peut continuer.
//
// Progression : PostgreSQL (جدول progres) — email → slug du cours → leçons faites.
import { cookies } from "next/headers";
import { verifierJeton, verifierJetonAdmin } from "./auth";
import { possede } from "./purchase";
import { lireJson } from "./store";
import { query, avecTransaction } from "./db";
import { sectionsCours } from "./cours-contenu";
import type { Cours } from "./catalog";

/* ------------------------------- Types ------------------------------- */

export type Bloc =
  | { t: "p"; x: string }
  | { t: "h"; x: string }
  | { t: "liste"; x: string[] }
  | { t: "note"; x: string }
  | { t: "video"; x: string };

export type Question = { q: string; a: string };

export type Lecon = {
  /** Numéro global dans le cours (1..n). */
  id: number;
  module: string;
  titre: string;
  objectif?: string;
  corps: Bloc[];
  aRetenir?: string[];
  questions?: Question[];
};

export type Acces = {
  /** Email de l'élève ("" pour un aperçu administrateur). */
  email: string;
  admin: boolean;
  /** Élève inscrit : peut suivre et marquer les leçons. */
  eleve: boolean;
};

/* ------------------------------- Accès ------------------------------- */

/** Email de la session courante ("" sinon). */
export async function sessionActuelle(): Promise<string | null> {
  const jar = await cookies();
  return verifierJeton(jar.get("auth_token")?.value);
}

/**
 * Garde de l'espace de cours. Renvoie null si personne ne doit voir la page
 * (anonyme, ou connecté sans achat de ce cours) — l'appelant redirige.
 * L'administrateur obtient un aperçu lecture seule (peutNoter = false).
 */
export async function accesEspace(slug: string): Promise<Acces | null> {
  const jar = await cookies();
  const email = verifierJeton(jar.get("auth_token")?.value);
  const admin = Boolean(verifierJetonAdmin(jar.get("adm_session")?.value));
  if (admin) return { email: email ?? "", admin: true, eleve: false };
  if (!email) return null;
  if (!(await possede(email, "course", slug))) return null;
  return { email, admin: false, eleve: true };
}

/* ------------------------------ Leçons ------------------------------- */

type LeconBrute = {
  titre: string;
  objectif?: string;
  /** Shorthand pour un contenu mono-paragraphe. */
  texte?: string;
  corps?: Bloc[];
  aRetenir?: string[];
  questions?: Question[];
};

type ModuleBrut = {
  /** Défaut : intitulé officiel du module dans courses.json. */
  titre?: string;
  lecons: LeconBrute[];
};

type ContenuEtendu = { sources?: string[]; modules: ModuleBrut[] };

function extension(slug: string): ContenuEtendu | null {
  // `cours-lecons.local.json` (donnée locale, gitignorée) écrase le slug du
  // fichier du dépôt : l'éditeur peut ajouter/détailler des leçons (ex. un
  // cours de ۶–۷ h éclaté en ۱۲ leçons vidéo de ~۳۰ min) sans toucher Git.
  const brut = lireJson<Record<string, ContenuEtendu>>("cours-lecons.json", {});
  const local = lireJson<Record<string, ContenuEtendu>>("cours-lecons.local.json", {});
  const e = local?.[slug] ?? brut?.[slug];
  return e && Array.isArray(e.modules) && e.modules.length > 0 ? e : null;
}

/**
 * Leçons complètes d'un cours : contenu rédigé de `cours-lecons.json` quand
 * il existe, sinon composition depuis les sections de la fiche ; dans les
 * deux cas une leçon de synthèse (travail pratique, équipements, ciblage des
 * erreurs, objectifs, FAQ) est ajoutée en dernière position.
 */
export function leconsDuCours(cours: Cours): { lecons: Lecon[]; sources: string[] } {
  const secs = sectionsCours(cours);
  const lecons: Lecon[] = [];
  const pousser = (module: string, b: LeconBrute) => {
    const corps: Bloc[] =
      b.corps && b.corps.length ? b.corps : b.texte ? [{ t: "p", x: b.texte }] : [];
    lecons.push({
      id: lecons.length + 1,
      module,
      titre: b.titre,
      objectif: b.objectif,
      corps,
      aRetenir: b.aRetenir?.length ? b.aRetenir : undefined,
      questions: b.questions?.length ? b.questions : undefined,
    });
  };

  const ext = extension(cours.slug);
  if (ext) {
    const programmes = [...new Set(cours.programme)];
    ext.modules.forEach((mod, i) => {
      const nom = (mod.titre || "").trim() || programmes[i] || `بخش ${i + 1}`;
      (mod.lecons || []).forEach((l) => pousser(nom, l));
    });
  } else {
    // Repli : une leçon par module du programme, texte du paragraphe
    // éditorial correspondant de la fiche.
    const chap = secs.find((s) => s.sousSections && s.sousSections.length);
    if (chap?.sousSections?.length) {
      for (const s of chap.sousSections) pousser(s.titre, { titre: s.titre, texte: s.texte || "" });
    } else {
      // Sans contenu éditorial : trame minimale à partir du programme.
      pousser(cours.sousTitre || cours.titre, {
        titre: "خوش‌آمدگویی و نقشهٔ راه",
        texte: cours.description || cours.resume,
        aRetenir: [...new Set(cours.programme)],
      });
    }
  }

  // Leçon de synthèse, identique pour tous les cours (contenu de la fiche).
  const pratique = secs.find((s) => s.liste || s.listeTitre);
  const equip = secs.find((s) => s.titre.includes("تجهیزات"));
  const erreurs = secs.find((s) => s.titre.includes("عیب"));
  const bilan = secs.find((s) => s.titre.includes("چه کاری"));
  const faqSec = secs.find((s) => s.faq?.length);
  const synthese: Bloc[] = [];
  if (pratique?.paragraphes?.length) synthese.push({ t: "h", x: "کار عملی این دوره" }, { t: "p", x: pratique.paragraphes.join(" ") });
  if (pratique?.liste?.length) synthese.push({ t: "h", x: pratique.listeTitre || "مواد شاخص" }, { t: "liste", x: pratique.liste });
  if (equip?.paragraphes?.length) synthese.push({ t: "h", x: "تجهیزات آزمایشگاهی" }, { t: "p", x: equip.paragraphes.join(" ") });
  if (erreurs?.paragraphes?.length) synthese.push({ t: "h", x: "عیب‌یابی و خطاهای رایج" }, { t: "note", x: erreurs.paragraphes.join(" ") });
  pousser("جمع‌بندی و خودآزمون", {
    titre: "جمع‌بندی دوره، خودآزمون و پرسش‌های متداول",
    objectif: bilan?.intro || "پیش از پایان دوره، خودتان را با پرسش‌ها محک بزنید.",
    corps: synthese,
    aRetenir: bilan?.liste?.length ? bilan.liste : undefined,
    questions: faqSec?.faq,
  });

  return { lecons, sources: ext?.sources ?? [] };
}

/* ---------------------------- Progression ---------------------------- */

// مهاجرت 2026-11 : data/progress.json → جدول progres.
// کلید ردیف = ایمیل؛ doc = { [slug du cours]: [numéros de leçons faites] }.
type Progression = Record<string, number[]>;

function propre(v: unknown): number[] {
  return Array.isArray(v) ? v.filter((n): n is number => Number.isInteger(n) && (n as number) > 0) : [];
}

export async function progressionDe(email: string, slug: string): Promise<number[]> {
  if (!email) return [];
  const lignes = await query<{ doc: Progression }>("SELECT doc FROM progres WHERE cle = $1", [
    email,
  ]);
  if (!lignes.length) return [];
  return propre(lignes[0].doc?.[slug]);
}

export async function marquerLecon(
  email: string,
  slug: string,
  id: number,
  fait: boolean,
): Promise<number[]> {
  return avecTransaction(async (client) => {
    // Créer la ligne si absente, puis la verrouiller : deux clics simultanés
    // sur deux leçons différentes ne s'écrasent plus mutuellement.
    await client.query(
      "INSERT INTO progres (cle, doc) VALUES ($1, '{}'::jsonb) ON CONFLICT (cle) DO NOTHING",
      [email],
    );
    const r = await client.query("SELECT doc FROM progres WHERE cle = $1 FOR UPDATE", [email]);
    const p: Progression = (r.rows[0]?.doc as Progression) || {};
    const set = new Set(propre(p[slug]));
    if (fait) set.add(id);
    else set.delete(id);
    p[slug] = [...set].sort((a, b) => a - b);
    await client.query("UPDATE progres SET doc = $2 WHERE cle = $1", [email, p]);
    return p[slug];
  });
}
