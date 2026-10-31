import type { FormationEnLigne } from "./types";
import { FORMATIONS_1_5 } from "./data-1";
import { FORMATIONS_6_10 } from "./data-2";
import { FORMATIONS_11_15 } from "./data-3";
import { FORMATIONS_16_20 } from "./data-4";

export type { FormationEnLigne, NiveauFormation, MatierePremiere, Difficulté } from "./types";

/** Les 20 formations en ligne, dans l'ordre d'affichage de la page programme. */
export const FORMATIONS_EN_LIGNE: FormationEnLigne[] = [
  ...FORMATIONS_1_5,
  ...FORMATIONS_6_10,
  ...FORMATIONS_11_15,
  ...FORMATIONS_16_20,
];

/** Base d'URL de la section « formations en ligne ». */
export const BASE_FORMATIONS_EN_LIGNE = "/online-cosmetic-formulation-courses";

export function cheminFormation(slug: string): string {
  return `${BASE_FORMATIONS_EN_LIGNE}/${slug}`;
}

export function trouverFormation(slug: string): FormationEnLigne | undefined {
  return FORMATIONS_EN_LIGNE.find((formation) => formation.slug === slug);
}

/** Familles thématiques, dans l'ordre de première apparition. */
export function famillesDeFormation(): string[] {
  const vues: string[] = [];
  for (const formation of FORMATIONS_EN_LIGNE) {
    if (!vues.includes(formation.famille)) vues.push(formation.famille);
  }
  return vues;
}

export function compterParFamille(): { famille: string; nombre: number }[] {
  return famillesDeFormation().map((famille) => ({
    famille,
    nombre: FORMATIONS_EN_LIGNE.filter((formation) => formation.famille === famille).length,
  }));
}

/** Volume horaire total du programme, arrondi à l'heure. */
export function totalHeures(): number {
  return FORMATIONS_EN_LIGNE.reduce((total, formation) => total + formation.dureeHeures, 0);
}

/** Formations voisines (même famille d'abord, puis les autres) pour le maillage interne. */
export function formationsSimilaires(slug: string, limite = 3): FormationEnLigne[] {
  const courante = trouverFormation(slug);
  if (!courante) return [];
  const autres = FORMATIONS_EN_LIGNE.filter((formation) => formation.slug !== slug);
  const memeFamille = autres.filter((formation) => formation.famille === courante.famille);
  const reste = autres.filter((formation) => formation.famille !== courante.famille);
  return [...memeFamille, ...reste].slice(0, limite);
}
