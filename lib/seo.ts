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
 *   • <title>            : 65  → tronqué par Google vers 60 ;
 *   • meta description   : 160 → tronquée par Google vers 155–160.
 */
export const TITRE_MAX = 65;
export const DESCRIPTION_MAX = 160;

/**
 * Coupe un texte à `max` caractères en évitant de tronquer un mot au milieu.
 * Les espaces multiples et les retours à la ligne sont normalisés au passage :
 * une description saisie dans un éditeur contient souvent des sauts de ligne
 * qui gonflent artificiellement la longueur et s'affichent mal chez Google.
 *
 * Si le dernier mot est trop long (URL, mot composé), on coupe tout de même
 * plutôt que de renvoyer un texte vide.
 */
export function tronquer(
  texte: string | null | undefined,
  max: number,
): string {
  const propre = (texte ?? "").replace(/\s+/g, " ").trim();
  if (propre.length <= max) return propre;

  const coupe = propre.slice(0, max - 1);
  const dernierEspace = coupe.lastIndexOf(" ");
  // On ne recule que si le mot restant garde une longueur raisonnable.
  const base =
    dernierEspace > max * 0.6 ? coupe.slice(0, dernierEspace) : coupe;

  return base.trimEnd() + "…";
}

/** Titre de page (<title>) ramené à une longueur exploitable par Google. */
export function titreSeo(titre: string | null | undefined): string {
  return tronquer(titre, TITRE_MAX);
}

/**
 * Titre complet « contenu — marque » : le suffixe n'est ajouté que s'il tient
 * dans la limite, sinon c'est le contenu qui prime (on ne coupe jamais la
 * marque au milieu).
 */
export function titreSeoMarque(
  titre: string | null | undefined,
  marque: string,
): string {
  const t = tronquer(titre, TITRE_MAX);
  if (!t) return marque;
  const complet = `${t} — ${marque}`;
  return complet.length <= TITRE_MAX ? complet : t;
}

/** Meta description ramenée à une longueur exploitable par Google. */
export function descriptionSeo(texte: string | null | undefined): string {
  return tronquer(texte, DESCRIPTION_MAX);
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
