/**
 * Modèle de contenu des formations en ligne (100 % à distance).
 *
 * Toutes les pages de formation partagent **exactement** la même structure :
 * les mêmes champs, les mêmes sections, le même ordre de lecture. Cela garantit
 * une expérience homogène pour le visiteur et une maintenance simple : ajouter
 * une formation = ajouter un objet respectant ce type.
 */

export type NiveauFormation = "مبتدی" | "متوسط" | "پیشرفته";

export type MatierePremiere = {
  /** Nom technique affiché (français/persan translittéré, ex. « گلیسیرین »). */
  nom: string;
  /** Rôle concret dans la formule. */
  role: string;
};

export type Difficulté = {
  probleme: string;
  solution: string;
};

export type FormationEnLigne = {
  /** Identifiant d'URL, en anglais, stable. */
  slug: string;
  titre: string;
  sousTitre: string;
  /** Famille thématique affichée en badge (ex. « امولسیون و کرم »). */
  famille: string;
  niveau: NiveauFormation;
  dureeHeures: number;
  seances: number;
  /** Tarif de la formation en tomans (prix affiché = prix ajouté au panier). */
  prix: number;
  /** Une phrase : ce que le visiteur comprend immédiatement (carte). */
  resume: string;
  /** 4 axes principaux affichés sur la carte. */
  axes: string[];
  /** 2 paragraphes de présentation générale. */
  presentation: string[];
  objectifs: string[];
  fondamentaux: string[];
  matieres: MatierePremiere[];
  /** 2 paragraphes : principes scientifiques et galéniques. */
  principes: string[];
  etapes: { titre: string; texte: string }[];
  parametres: string[];
  difficultes: Difficulté[];
  qualite: string[];
  competences: string[];
  /** Slugs d'articles réellement publiés (`data/articles.json`). */
  articles: string[];
  /** Slugs internes de livres réellement publiés (`data/books.json`). */
  livres: string[];
};
