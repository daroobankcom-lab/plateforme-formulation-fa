/**
 * Rotation éditoriale de la page d'accueil.
 *
 * Objectif : la page d'accueil ne montre jamais exactement la même sélection
 * vidéo / en ligne / présentiel / livres / articles d'une visite à l'autre,
 * sans personnalisation et sans cookie.
 *
 * Comment la graine est construite — deux sources indépendantes du visiteur :
 *  1. un créneau temporel de quatre minutes. Si personne ne navigue, la page
 *     tourne quand même : l'ensemble du catalogue finit par être présenté ;
 *  2. un compteur de rendus incrémenté à chaque requête serveur. Deux visites
 *     consécutives — humaines ou automatisées — ne voient donc pas la même
 *     sélection, même à l'intérieur du même créneau.
 *
 * Conséquences assumées :
 *  - le rendu est **déterministe pour une graine donnée** : la page est
 *    calculée côté serveur, entièrement, sans JavaScript et sans hydratation.
 *    Un robot d'indexation reçoit donc une page complète et cohérente ;
 *  - aucune donnée personnelle n'entre dans le calcul : ni cookie, ni adresse
 *    IP, ni identifiant de session. Deux visiteurs différents peuvent tomber
 *    sur la même sélection, ce n'est que du hasard partagé ;
 *  - comme `app/page.tsx` est en `force-dynamic`, chaque requête reçoit sa
 *    propre graine : aucun cache ne fige une sélection pour tout le monde.
 *
 * Le mélange est un Fisher–Yates alimenté par un générateur mulberry32 : même
 * graine, même ordre, sur toutes les machines et toutes les versions de Node.
 */

/** Période de renouvellement automatique, en millisecondes. */
const CRENEAU_MS = 4 * 60 * 1000;

/** Compteur de rendus, incrémenté à chaque appel de `graineRequete`. */
let compteurRendus = 0;

/**
 * Graine de la requête courante.
 *
 * Renvoie un entier 32 bits non signé. Le compteur est borné pour rester dans
 * une plage sûre : après un million de rendus il repart de zéro, sans perdre
 * la rotation puisqu'il est combiné au créneau temporel.
 */
export function graineRequete(): number {
  compteurRendus = (compteurRendus + 1) % 1_000_003;
  const creneau = Math.floor(Date.now() / CRENEAU_MS) % 1_000_003;
  // Deux multiplications premières entre elles : la combinaison ne produit pas
  // de motif répétitif visible sur les premières centaines de rendus.
  return (creneau * 1013904223 + compteurRendus * 1664525) >>> 0;
}

/** Générateur pseudo-aléatoire mulberry32 — rapide, sans dépendance. */
function generateur(graine: number): () => number {
  let a = (graine || 1) >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** Copie mélangée d'une liste, sans mutation de l'entrée. */
export function melanger<T>(liste: readonly T[], graine: number): T[] {
  const sortie = [...liste];
  const rnd = generateur(graine);
  for (let i = sortie.length - 1; i > 0; i -= 1) {
    const j = Math.floor(rnd() * (i + 1));
    const tampon = sortie[i];
    sortie[i] = sortie[j];
    sortie[j] = tampon;
  }
  return sortie;
}

/**
 * Sélection de `nombre` éléments, mélangée.
 *
 * Si `cle` est fournie, la sélection privilégie la variété : un seul élément
 * par valeur de clé tant que c'est possible (par exemple un seul cours par
 * pôle éducatif), puis complète avec les autres. Une liste plus courte que
 * `nombre` est renvoyée entière, mélangée.
 */
export function selection<T>(
  liste: readonly T[],
  nombre: number,
  graine: number,
  cle?: (item: T) => string
): T[] {
  if (nombre <= 0 || liste.length === 0) return [];
  const melangee = melanger(liste, graine);
  if (liste.length <= nombre) return melangee;
  if (!cle) return melangee.slice(0, nombre);

  const vus = new Set<string>();
  const distincts: T[] = [];
  const restants: T[] = [];
  for (const item of melangee) {
    const marque = cle(item);
    if (vus.has(marque)) restants.push(item);
    else {
      vus.add(marque);
      distincts.push(item);
    }
  }
  return [...distincts, ...restants].slice(0, nombre);
}
