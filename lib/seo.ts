/**
 * Helpers SEO partagés.
 */

/** Ajoute la balise canonical relative à l'URL du site (metadataBase du layout). */
export function alternates(path: string) {
  return { alternates: { canonical: path } } as const;
}

export const SITE_URL =
  process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";

/* -------------------------------------------------------------------------- */
/* Longueurs des balises                                                       */
/* -------------------------------------------------------------------------- */

/**
 * Longueurs retenues (le script `seo-audit.mjs` signale un titre au-delà de
 * 70 caractères et une description au-delà de 170) :
 *   • <title>            : 60  → au-delà, Google coupe l'affichage ;
 *   • meta description   : 160 → tronquée par Google vers 155–160.
 *
 * Règle de coupe : on ne fabrique **jamais** de « … ». Une balise coupée par
 * l'outil puis tronquée par Google affiche deux points de suspension et perd
 * le mot-clé final ; on préfère donc couper à une frontière naturelle
 * (fin de phrase, ponctuation persane « ، » « ؛ », puis mot entier) et
 * terminer proprement.
 */
export const TITRE_MAX = 60;
export const DESCRIPTION_MAX = 160;

/** Mots-outils qui ne doivent jamais terminer un titre coupé. */
const MOTS_VIDES_FINAUX = new Set([
  "و", "از", "به", "با", "در", "تا", "که", "برای", "یا", "بر", "را",
  "این", "آن", "یک", "روی", "بین", "پس", "طی", "نزد", "هر", "هم",
  "اگر", "چون", "ولی", "اما", "سپس", "نیز", "از", "بی",
]);

/** Nettoie un texte : espaces multiples, sauts de ligne, ellipse finale. */
function nettoyer(texte: string | null | undefined): string {
  return (texte ?? "")
    .replace(/\s+/g, " ")
    .replace(/\s*…\s*$/, "")
    .trim();
}

/** Retire la ponctuation finale et les mots-outils orphelins. */
function nettoyerFin(texte: string): string {
  const mots = texte
    .trim()
    .replace(/[،؛:.,\s—–-]+$/, "")
    .split(" ")
    .filter(Boolean);
  while (mots.length > 1 && MOTS_VIDES_FINAUX.has(mots[mots.length - 1])) mots.pop();
  return mots.join(" ").replace(/[،؛:.,\s—–-]+$/, "");
}

/** Coupe un titre à une frontière naturelle, sans ellipse et sans mot-outil final. */
function couperTitre(texte: string | null | undefined, max: number): string {
  const t = nettoyer(texte);
  if (t.length <= max) return t;

  // 1. frontière forte de proposition : « ؛ », « ، », « : », tiret
  for (const sep of ["؛", "،", ":", "—", "–"]) {
    const i = t.lastIndexOf(sep, max - 1);
    if (i >= max * 0.55) return nettoyerFin(t.slice(0, i));
  }
  // 2. dernier espace avant la limite
  const coupe = t.slice(0, max + 1);
  const i = coupe.lastIndexOf(" ");
  return nettoyerFin(i > max * 0.5 ? coupe.slice(0, i) : coupe);
}

/**
 * Coupe un texte à `max` caractères à une frontière naturelle.
 * Conserve la compatibilité des appels historiques ; ne produit plus de « … ».
 */
export function tronquer(texte: string | null | undefined, max: number): string {
  return couperTitre(texte, max);
}

/** Titre de page (<title>) ramené à une longueur exploitable par Google. */
export function titreSeo(titre: string | null | undefined): string {
  return couperTitre(titre, TITRE_MAX);
}

/**
 * Titre complet « contenu — marque » : le suffixe n'est ajouté que s'il tient
 * dans la limite, sinon c'est le contenu qui prime — et il est conservé
 * **entier** (jamais coupé au milieu d'un groupe nominal pour caser la marque).
 */
export function titreSeoMarque(
  titre: string | null | undefined,
  marque: string,
): string {
  const t = couperTitre(titre, TITRE_MAX);
  if (!t) return marque;
  const complet = `${t} — ${marque}`;
  return complet.length <= TITRE_MAX ? complet : t;
}

/**
 * Meta description ramenée à une longueur exploitable par Google.
 * Coupe à la dernière phrase complète, sinon à la dernière proposition
 * (fermée par un point), sinon au dernier mot entier. Aucune ellipse.
 */
export function descriptionSeo(texte: string | null | undefined): string {
  const t = nettoyer(texte);
  if (t.length <= DESCRIPTION_MAX) return t;

  // 1. dernière fin de phrase dans la limite
  for (const sep of [".", "!", "?", "؟", "۔"]) {
    const i = t.lastIndexOf(sep, DESCRIPTION_MAX - 1);
    if (i >= DESCRIPTION_MAX * 0.5) return t.slice(0, i + 1).trim();
  }
  // 2. dernière fin de proposition → on ferme par un point
  for (const sep of ["؛", "،", ":", ";", "—"]) {
    const i = t.lastIndexOf(sep, DESCRIPTION_MAX - 2);
    if (i >= DESCRIPTION_MAX * 0.5) return nettoyerFin(t.slice(0, i)) + ".";
  }
  // 3. dernier mot entier
  const coupe = t.slice(0, DESCRIPTION_MAX - 1);
  const i = coupe.lastIndexOf(" ");
  return nettoyerFin(i > DESCRIPTION_MAX * 0.5 ? coupe.slice(0, i) : coupe) + ".";
}

/**
 * Résumé affichable : certains résumés du catalogue se terminent par « … »
 * parce qu'ils ont été coupés à la génération. On leur substitue alors la
 * première phrase de la description éditoriale, qui est complète.
 */
export function resumeComplet(
  resume: string | null | undefined,
  description: string | null | undefined,
): string {
  const r = (resume ?? "").trim();
  if (!/…$/.test(r)) return nettoyer(r);
  const d = nettoyer(description);
  const fin = d.search(/[.؟!]/);
  return fin >= 20 ? d.slice(0, fin + 1) : d;
}

/* -------------------------------------------------------------------------- */
/* Données structurées : prix                                                  */
/* -------------------------------------------------------------------------- */

/**
 * Offre schema.org à partir d'un prix **en tomans**.
 *
 * Les tarifs du catalogue (`data/books.json`, `data/courses.json`) et
 * l'affichage (`toman()`) sont exprimés en tomans, alors que schema.org exige
 * la devise ISO : 1 toman = 10 rials. Émettre `price: 190000` avec
 * `priceCurrency: "IRR"` annonçait donc un produit dix fois moins cher que
 * le prix affiché et facturé — d'où la conversion explicite ci-dessous.
 */
export function offreCatalogue(prixToman: number, url: string) {
  return {
    "@type": "Offer" as const,
    price: Math.round((Number(prixToman) || 0) * 10), // tomans → rials
    priceCurrency: "IRR",
    url,
    availability: "https://schema.org/InStock",
  };
}

/* -------------------------------------------------------------------------- */
/* Sérialisation sûre pour JSON-LD                                             */
/* -------------------------------------------------------------------------- */

/**
 * Sérialise un objet en JSON **sûr pour être injecté dans un <script>**.
 *
 * Contexte (skill « dompurify » : ne jamais injecter du HTML non nettoyé) :
 * `components/JsonLd.tsx` insère ce texte tel quel dans un élément <script>.
 * Or les titres et résumés proviennent de fichiers JSON éditables depuis
 * l'administration. Si l'un d'eux contenait « </script> », le navigateur
 * fermerait la balise prématurément et exécuterait la suite comme du
 * JavaScript : une XSS persistante touchant tous les visiteurs de la page.
 *
 * Les échappements \u003c / \u003e / \u0026 sont valides en JSON : le moteur
 * de recherche les décode et retrouve le caractère d'origine, mais la réponse
 * HTTP ne contient plus aucun « < » littéral.
 */
export function jsonSur(json: unknown): string {
  return JSON.stringify(json)
    .replace(/</g, "\\u003c")
    .replace(/>/g, "\\u003e")
    .replace(/&/g, "\\u0026")
    // Séparateurs de ligne : valides en JSON, illégaux dans un <script>.
    .replace(/\u2028/g, "\\u2028")
    .replace(/\u2029/g, "\\u2029");
}
